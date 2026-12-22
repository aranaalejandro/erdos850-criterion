#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Erdos #850 -- reproducible exact segmented scan of R(n) = rad(n(n+1)(n+2)).

The C source below is compiled at runtime (clang/gcc, no external libraries).
It computes exact rad(n) by a segmented prime-power sieve in uint64, uses
128-bit products for all comparisons, checks the classes of Theorem 2 and
Observation B of research/results/850.md, verifies the corrected exact criterion
(radT/G)*(n+1)*(n+2) >= delta*T^2 with g_i = gcd(s_i,t_i), G = g0*g1*g2, and
audits rad against trial division.  The simpler inequality
radT*(n+1)*(n+2) >= delta*T^2 (no G) is only counted, not used as exact.

SHA-256 of embedded C source: 1ad6b4554b06a580350242efe6edcf03472df7cc41984ac1102fec4024588aac

Exit codes: 0 = all invariants hold; 10 = VIOLATION (also the planted drill);
            1 = compilation / usage failure.

Usage:
  python3 850_scan.py --self-test
  python3 850_scan.py --limit 200000 --block 100000 --threads 4
  python3 850_scan.py --limit 10000000000 --block 4194304 --threads 8
"""
import argparse
import hashlib
import os
import subprocess
import sys
import tempfile

EXIT_VIOLATION = 10
C_SOURCE = r"""
// Erdos #850 -- exact segmented scan of R(n)=rad(n(n+1)(n+2)) and of the corrected exact criterion
// (Theorem 1: (radT/G)*(n+1)*(n+2) >= delta*T^2, G = g0*g1*g2, g_i = gcd(s_i,t_i)).
// Every quantity is computed exactly in 64/128-bit integer arithmetic.  No floating point is used
// for any decision; doubles appear only in diagnostic ratio printouts.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <math.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 L, B; static int NT;
static uint32_t *primes; static int nprimes;
static pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
static u64 g_cbn=0,g_cb2=0,g_cb3=0,g_cb4=0,g_cb5=0,g_cb6=0,g_cpre=0,g_sf=0,g_eq3=0,g_eq154=0;
static u64 g_c0=0,g_c0fail=0,g_c1=0,g_c1fail=0,g_mm=0,g_audit=0,g_auditfail=0,g_hash=0,g_blocks=0;
static u64 small5[1000]; static int nsmall5=0;
static double g_minratio=1e300,g_min_c0=1e300,g_min_c1=1e300,g_max_sf=0;
static u64 g_minratio_n=0,g_min_c0_n=0,g_min_c1_n=0,g_max_sf_n=0;

typedef struct { u64 lo, hi; uint64_t *rad; uint32_t *T, *rt; uint8_t *ca; } Job;

static inline u64 isqrt_u64(u64 x){ u64 r=(u64)sqrt((double)x); while((r+1)<=x/(r+1)) r++; while(r>x/r) r--; return r; }
static inline u64 gcd64(u64 a,u64 b){ while(b){ u64 t=a%b; a=b; b=t; } return a; }

// independent radical of m by trial division with the prime table (audit only)
static u64 trial_rad(u64 m, u64 lim){ if(m<1) return 0; u64 r=1; for(int i=0;i<nprimes;i++){ u64 p=primes[i]; if(p>lim||p*p>m) break; if(m%p==0){ r*=p; while(m%p==0) m/=p; } } if(m>1) r*=m; return r; }

static void* worker(void* arg){
  Job *jb=(Job*)arg; u64 lo=jb->lo, hi=jb->hi; size_t len=(size_t)(hi-lo+1);
  uint64_t *rad=jb->rad; uint32_t *T=jb->T,*rt=jb->rt; uint8_t *ca=jb->ca;
  for(size_t i=0;i<len;i++){ u64 j=lo+i; rad[i]=j; T[i]=(j>=1)?1:0; rt[i]=(j>=1)?1:0; ca[i]=0; }
  u64 lim=isqrt_u64(hi);
  for(int pi=0;pi<nprimes;pi++){
    u64 p=primes[pi]; if(p>lim) break;
    u64 q=p*p;
    while(q<=hi){ u64 first=(lo+q-1)/q*q; for(u64 j=first;j<=hi;j+=q) rad[j-lo]/=p; if(q>hi/p) break; q*=p; }
    u64 s=p*p; int k=1;
    while(s<=hi){ u64 first=(lo+s-1)/s*s; for(u64 j=first;j<=hi;j+=s) T[j-lo]*=(uint32_t)p; if(k==1){ for(u64 j=first;j<=hi;j+=s) rt[j-lo]*=(uint32_t)p; } if(s>hi/(p*p)) break; s*=p*p; k++; }
    u128 p4=(u128)p*p*p*p;
    if(p4<=hi){ u64 q4=(u64)p4; u64 first=(lo+q4-1)/q4*q4; for(u64 j=first;j<=hi;j+=q4){ ca[j-lo]++; if(j>=1 && j-1>=lo) ca[j-1-lo]++; if(j>=2 && j-2>=lo) ca[j-2-lo]++; } }
  }
  // trial-division audit at two deterministic indices of this block
  u64 aud=0, audf=0;
  for(int t=0;t<2;t++){
    u64 j = lo + (u64)((t==0)? 1 : (B/2+1)); if(j<1) j=1; if(j>hi) j=hi;
    u64 tr=trial_rad(j,lim); aud++; if(tr!=rad[j-lo]) audf++;
    u64 j2 = (t==0)? hi : lo; if(j2>=1){ u64 tr2=trial_rad(j2,lim); aud++; if(tr2!=rad[j2-lo]) audf++; }
  }
  u64 n0 = lo<1?1:lo; u64 n1=lo+B-1; if(n1>L) n1=L;
  u64 cbn=0,cb2=0,cb3=0,cb4=0,cb5=0,cb6=0,cpre=0,csf=0,ceq3=0,ceq154=0,c0=0,c0f=0,c1=0,c1f=0,cmm=0,hsh=0; u64 loc[64]; int nloc=0;
  double minr=1e300,minc0=1e300,minc1=1e300,maxsf=0; u64 minrn=0,minc0n=0,minc1n=0,maxsfn=0;
  for(u64 n=n0;n<=n1;n++){
    u64 r0=rad[n-lo],r1=rad[n+1-lo],r2=rad[n+2-lo];
    u128 R12=(u128)r0*r1;
    u128 prod=R12*r2; if((n&1)==0) prod>>=1;
    u128 nn=n;
#ifdef PLANT_VIOLATION
    if(n==1000) prod=1;
#endif
    if(prod<nn) cbn++;
    if(prod<2*nn) cb2++;
    if(prod<3*nn) cb3++;
    if(prod<4*nn) cb4++;
    if(prod<5*nn){ cb5++; if(nloc<64) loc[nloc++]=n; }
    if(prod<6*nn) cb6++;
    if(prod==3*nn) ceq3++;
    if(4*prod==15*nn) ceq154++;
    if(R12<nn) cpre++;
    if(n>=3){ double ratio=(double)prod/(double)n; if(ratio<minr){minr=ratio;minrn=n;} }
    hsh = hsh*1000003ULL + (r0*1315423911ULL ^ (r2<<17)) + r1;
    // corrected Theorem 1 (exact): W = delta*G*T^2/radT with g_i = gcd(s_i,t_i), G = g0 g1 g2
    // and R >= n  <=>  (radT/G)*(n+1)*(n+2) >= delta*T^2.
    u128 Tt=(u128)T[n-lo]*T[n+1-lo]*T[n+2-lo];
    u128 radT=(u128)rt[n-lo]*rt[n+1-lo]*rt[n+2-lo];
    if(Tt % radT){ cmm+=1000000; }
    u64 tt0=T[n-lo], tt1=T[n+1-lo], tt2=T[n+2-lo];
    u64 ss0=(u64)n/(tt0*tt0), ss1=(u64)(n+1)/(tt1*tt1), ss2=(u64)(n+2)/(tt2*tt2);
    u64 g0=gcd64(ss0,tt0), g1=gcd64(ss1,tt1), g2=gcd64(ss2,tt2);
    u128 G=(u128)g0*(u128)g1*(u128)g2;
    if(G==0 || radT % G){ cmm+=1000000; }
    u128 Q=(u128)(n+1)*(u128)(n+2);
    u128 delta = (n&1)? 1 : 2;
    int c1ok=(prod>=nn); int c2ok=((radT/G)*Q >= delta*Tt*Tt);
    if(c1ok!=c2ok) cmm++;
    if(radT*Q < delta*Tt*Tt){ csf++; } // simple inequality A>=1 fails (necessary condition only)
    int k=(int)ca[n-lo];
    if(k==0){ c0++; if(!c1ok) c0f++; if(n>=3){ double ratio=(double)prod/(double)n; if(ratio<minc0){minc0=ratio;minc0n=n;} } }
    else if(k==1){ c1++; if(!c1ok) c1f++; if(n>=3){ double ratio=(double)prod/(double)n; if(ratio<minc1){minc1=ratio;minc1n=n;} } }
  }
  pthread_mutex_lock(&mtx);
  g_cbn+=cbn;g_cb2+=cb2;g_cb3+=cb3;g_cb4+=cb4;g_cb5+=cb5;g_cb6+=cb6;g_cpre+=cpre;g_sf+=csf;g_eq3+=ceq3;g_eq154+=ceq154;
  g_c0+=c0;g_c0fail+=c0f;g_c1+=c1;g_c1fail+=c1f;g_mm+=cmm;g_audit+=aud;g_auditfail+=audf;g_hash^=hsh;g_blocks++;
  if(minr<g_minratio){g_minratio=minr;g_minratio_n=minrn;}
  if(minc0<g_min_c0){g_min_c0=minc0;g_min_c0_n=minc0n;}
  if(minc1<g_min_c1){g_min_c1=minc1;g_min_c1_n=minc1n;}
  if(maxsf>g_max_sf){g_max_sf=maxsf;g_max_sf_n=maxsfn;}
  for(int i=0;i<nloc&&nsmall5<1000;i++) small5[nsmall5++]=loc[i];
  pthread_mutex_unlock(&mtx);
  return NULL;
}

int main(int argc,char**argv){
  L=argc>1?strtoull(argv[1],0,10):1000000000ULL;
  B=argc>2?strtoull(argv[2],0,10):(1ULL<<22);
  NT=argc>3?atoi(argv[3]):8;
  if(NT<1||NT>64||B<16){fprintf(stderr,"bad args\n");return 1;}
  u64 maxv=L+2; u64 lim=isqrt_u64(maxv);
  char *comp=calloc(lim+1,1); primes=malloc((lim+1)*sizeof(uint32_t)); nprimes=0;
  for(u64 i=2;i<=lim;i++) if(!comp[i]){ primes[nprimes++]=(uint32_t)i; for(u64 j=i*i;j<=lim;j+=i) comp[j]=1; }
  free(comp);
  size_t len=B+3; Job jobs[64]; pthread_t th[64];
  for(int t=0;t<NT;t++){ jobs[t].rad=malloc(len*8); jobs[t].T=malloc(len*4); jobs[t].rt=malloc(len*4); jobs[t].ca=calloc(len,1); if(!jobs[t].rad||!jobs[t].T||!jobs[t].rt||!jobs[t].ca){fprintf(stderr,"alloc fail\n");return 1;} }
  u64 lo=1;
  while(lo<=L){ int nb=0; u64 cur=lo; for(int t=0;t<NT&&cur<=L;t++){ jobs[t].lo=cur; u64 qh=cur+B+1; if(qh>maxv) qh=maxv; jobs[t].hi=qh; cur+=B; nb++; } for(int t=0;t<nb;t++) pthread_create(&th[t],NULL,worker,&jobs[t]); for(int t=0;t<nb;t++) pthread_join(th[t],NULL); lo=cur; }
  int viol = (g_cbn>0)||(g_mm>0)||(g_sf>0)||(g_c0fail>0)||(g_c1fail>0)||(g_auditfail>0);
  printf("LIMIT=%llu BLOCK=%llu THREADS=%d\n",(unsigned long long)L,(unsigned long long)B,NT);
  printf("count R<n (VIOLATIONS): %llu\n",(unsigned long long)g_cbn);
  printf("count R<2n: %llu\n",(unsigned long long)g_cb2);
  printf("count R<3n: %llu\n",(unsigned long long)g_cb3);
  printf("count R<4n: %llu\n",(unsigned long long)g_cb4);
  printf("count R<5n: %llu\n",(unsigned long long)g_cb5);
  printf("count R<6n: %llu\n",(unsigned long long)g_cb6);
  printf("count R=3n: %llu\n",(unsigned long long)g_eq3);
  printf("count 4R=15n: %llu\n",(unsigned long long)g_eq154);
  printf("list R<5n:"); for(int i=0;i<nsmall5&&i<20;i++) printf(" %llu",(unsigned long long)small5[i]); printf("%s\n", nsmall5>20?" ...":"");
  printf("min R/n for n>=3: %.9f at n=%llu\n",g_minratio,(unsigned long long)g_minratio_n);
  printf("count rad(n)rad(n+1)<n: %llu\n",(unsigned long long)g_cpre);
  printf("class A (all n+i 4th-power-free; Theorem 2): count=%llu fail=%llu minR/n(n>=3)=%.9f at n=%llu\n",(unsigned long long)g_c0,(unsigned long long)g_c0fail,g_min_c0,(unsigned long long)g_min_c0_n);
  printf("class B (<=1 prime p^4|some n+i; observation): count=%llu fail=%llu minR/n(n>=3)=%.9f at n=%llu\n",(unsigned long long)g_c1,(unsigned long long)g_c1fail,g_min_c1,(unsigned long long)g_min_c1_n);
  printf("simple inequality radT*Q>=delta*T^2 failures (necessary only): %llu\n",(unsigned long long)g_sf);
  printf("exact Theorem-1 criterion mismatches/nondiv: %llu\n",(unsigned long long)g_mm);
  printf("trial-division audit: %llu checks, %llu failures\n",(unsigned long long)g_audit,(unsigned long long)g_auditfail);
  printf("checksum=%016llx blocks=%llu\n",(unsigned long long)g_hash,(unsigned long long)g_blocks);
#ifdef PLANT_VIOLATION
  printf("NOTE: PLANT_VIOLATION build (planted corruption at n=1000)\n");
#endif
  if(viol){ printf("VIOLATION: at least one invariant failed\n"); return 10; }
  printf("RESULT OK\n");
  return 0;
}
"""


def run_scan(limit, block, threads, plant=False, cc=None):
    cc = cc or os.environ.get("CC") or "clang"
    with tempfile.TemporaryDirectory(prefix="erdos850_") as d:
        src = os.path.join(d, "scan850.c")
        exe = os.path.join(d, "scan850")
        with open(src, "w", encoding="utf-8") as f:
            f.write(C_SOURCE)
        cmd = [cc, "-O3", "-pthread", "-o", exe, src, "-lm"]
        if plant:
            cmd.append("-DPLANT_VIOLATION")
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if p.returncode != 0:
            sys.stdout.write("COMPILE FAILED: %s\n%s" % (" ".join(cmd), p.stdout))
            raise SystemExit(1)
        r = subprocess.run([exe, str(limit), str(block), str(threads)],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        return r.returncode, r.stdout


def self_test():
    lim, blk, nthr = 200000, 100000, 2
    rc0, out0 = run_scan(lim, blk, nthr, plant=False)
    rc1, out1 = run_scan(lim, blk, nthr, plant=True)
    print("control: exit=%d" % rc0)
    print(out0.strip())
    print("planted violation: exit=%d" % rc1)
    print(out1.strip())
    ok0 = (rc0 == 0 and "RESULT OK" in out0 and "count R<n (VIOLATIONS): 0" in out0)
    ok1 = (rc1 == EXIT_VIOLATION and "VIOLATION:" in out1
           and "count R<n (VIOLATIONS): 1" in out1)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "c850", os.path.join(os.path.dirname(os.path.abspath(__file__)), "850_criterion.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ok2 = not mod.run_checks(20000, verbose=False)
    if not (ok0 and ok1 and ok2):
        print("SELFTEST_FAILED: control=%s planted=%s python_crosscheck=%s"
              % (ok0, ok1, ok2))
        raise SystemExit(1)
    print("SELFTEST_OK: control -> 0, planted violation -> %d, Python cross-check OK"
          % EXIT_VIOLATION)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10000000000)
    ap.add_argument("--block", type=int, default=4194304)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    print("sha256(C_SOURCE)=%s" % hashlib.sha256(C_SOURCE.encode()).hexdigest())
    if args.self_test:
        self_test()
        return
    rc, out = run_scan(args.limit, args.block, args.threads)
    sys.stdout.write(out)
    raise SystemExit(rc)


if __name__ == "__main__":
    main()
