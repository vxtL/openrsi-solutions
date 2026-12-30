// Field sieve over the prime 11. Each quadratic form fits in 15 coordinates.
using Vec = unsigned char __attribute__((vector_size(16)));
struct Pair {Vec u,v;};
Pair basis[6][120][5][5];
void field_init(){
 int w[5]={1,3,9,5,4};
 for(int d=0;d<6;d++)for(int f=0;f<120;f++)
 for(int i=0;i<5;i++)for(int j=0;j<5;j++){
  auto entry=[&](int t){
    if(d==0)return (i==j&&i==t)?5:0;
    if(i==j)return 0;
    return w[((d-1)*(i*i-j*j)+pp[f][t]*(i-j)+500)%5];
  };
  int k=0;
  for(int a=0;a<5;a++)for(int b=a;b<5;b++,k++){
    basis[d][f][i][j].u[k]=entry(a);
    basis[d][f][i][j].v[k]=entry(b);
  }
 }
}
int ranks[16];
void test(){
 static int started=(field_init(),1);
 (void)started;
 int inv[]={0,1,6,4,3,9,2,8,7,5,10};
 Pair a[5][5];
 for(int i=0;i<5;i++)for(int j=0;j<5;j++){
   Pair x=basis[0][0][i][j];
   if(i!=j)for(int d=1;d<6;d++){
     auto &y=basis[d][q[d]][i][j];x.u+=y.u;x.v+=y.v;
   }
   x.u%=11;x.v%=11;a[i][j]=x;
 }
 // Symmetrization scales every square column by 2, preserving rank.
 auto mul=[&](const Pair &u,const Pair &v)->Vec{
   return (u.u*v.v+u.v*v.u)%11;
 };
 Vec piv[15]={};int rank=0;
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)
 for(int k=0;k<5;k++)for(int l=k+1;l<5;l++){
   Vec row= (mul(a[i][k],a[j][l])+11-mul(a[j][k],a[i][l]))%11;
   for(int h=0;h<15;h++)if(row[h]){
    if(!piv[h][h]){
      piv[h]=(row*(unsigned char)inv[row[h]])%11;
      if(++rank==15){ranks[15]++;return;}
      break;
    }
    row=(row+piv[h]*(unsigned char)(11-row[h]))%11;
   }
 }
 ranks[rank]++;bad++;
 if(bad<=10){cerr<<"defect "<<rank<<" ";for(int i:q)cerr<<i<<" ";cerr<<endl;}
}
