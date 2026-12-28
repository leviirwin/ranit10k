// Boarding: 20 rows of 3+3, one aisle. 1 tick = walk one row.
#include <stdio.h>
#include <stdlib.h>
#define R 20
#define P 120
typedef unsigned long long u;static u s;static u rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s*2685821657736338717ULL;}static int ri(int n){return (rnd()>>33)%n;}
// mode 0 back-to-front in 4 groups, 1 random, 2 window-middle-aisle
int run(int mode,u seed,int trace){s=seed*0x9E3779B97F4A7C15ULL+1;for(int i=0;i<5;i++)rnd();
 int row[P],col[P],key[P],stow[P],o[P];for(int i=0;i<P;i++){row[i]=i/6;col[i]=i%6;stow[i]=5+ri(11);o[i]=i;int d=col[i]<3?col[i]:5-col[i];key[i]=mode==0?3-row[i]/5:mode==1?0:d;}
 for(int i=P-1;i>0;i--){int j=ri(i+1),t=o[i];o[i]=o[j];o[j]=t;}
 int q[P],n=0;for(int k=0;k<4;k++)for(int i=0;i<P;i++)if(key[o[i]]==k)q[n++]=o[i];
 int a[R],rem[R];char seat[R][6]={{0}};for(int i=0;i<R;i++)a[i]=-1,rem[i]=0;int nx=0,done=0,t=0;
 while(done<P){t++;for(int c=R-1;c>=0;c--)if(a[c]>=0){int p=a[c];if(rem[c]>0){if(--rem[c]==0){seat[c][col[p]]=1;a[c]=-1;done++;if(trace)printf("S %d %d %d\n",t,c,col[p]);}}
   else if(row[p]==c){int b=0;if(col[p]<3){for(int k=col[p]+1;k<3;k++)b+=seat[c][k];}else for(int k=3;k<col[p];k++)b+=seat[c][k];rem[c]=stow[p]+8*b;}
   else if(a[c+1]<0){a[c+1]=p;rem[c+1]=0;a[c]=-1;}}
  if(nx<P&&a[0]<0){a[0]=q[nx++];rem[0]=0;}
  if(trace){printf("A %d",t);for(int i=0;i<R;i++)printf(" %d",a[i]>=0?(rem[i]>0?2:1):0);printf("\n");}}
 return t;}
int main(int c,char**v){if(c>2){run(atoi(v[1]),atoi(v[2]),1);return 0;}
 for(int m=0;m<3;m++){double t=0;for(int i=1;i<=10000;i++){int x=run(m,i,0);t+=x;if(i<=300)printf("%d ",x);}printf("\nMEAN %.3f\n",t/10000);}}
