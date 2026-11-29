/* orbitwin: iterate Collatz's 1932 permutation T (dir=+1) or its inverse (dir=-1)
   from a seed for N steps.  Writes N+1 uint64 hashes (value mod 2^61-1) to <out>.bin
   and every value below 2^40 as "time value" lines to <out>.small.
   T(3q)=2q, T(3q+1)=4q+1, T(3q+2)=4q+3;  T^-1(2q)=3q, T^-1(4q+1)=3q+1, T^-1(4q+3)=3q+2. */
#include <gmp.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  if(argc<5){fprintf(stderr,"usage: seed N dir out\n");return 2;}
  mpz_t x,q; mpz_init_set_str(x,argv[1],10); mpz_init(q);
  long N=atol(argv[2]); int dir=atoi(argv[3]);
  char fn[512]; snprintf(fn,512,"%s.bin",argv[4]); FILE*fb=fopen(fn,"wb");
  snprintf(fn,512,"%s.small",argv[4]); FILE*fs=fopen(fn,"w");
  const unsigned long P=(1UL<<61)-1;
  for(long j=0;j<=N;j++){
    uint64_t h=mpz_fdiv_ui(x,P); fwrite(&h,8,1,fb);
    if(mpz_sizeinbase(x,2)<=40) fprintf(fs,"%ld %lu\n",j*dir,mpz_get_ui(x));
    if(j==N)break;
    if(dir>0){ unsigned long r=mpz_fdiv_q_ui(q,x,3);
      if(r==0) mpz_mul_2exp(x,q,1);
      else { mpz_mul_2exp(x,q,2); mpz_add_ui(x,x,r==1?1:3);} }
    else { if(mpz_even_p(x)){ mpz_fdiv_q_2exp(q,x,1); mpz_mul_ui(x,q,3);} 
      else { unsigned long r=mpz_fdiv_ui(x,4); mpz_fdiv_q_2exp(q,x,2); mpz_mul_ui(x,q,3); mpz_add_ui(x,x,r==1?1:2);} }
  }
  fprintf(stderr,"%s dir %d final bits %zu\n",argv[1],dir,mpz_sizeinbase(x,2));
  fclose(fb);fclose(fs);return 0;}
