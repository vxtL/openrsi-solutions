// Second rank engine. Uses ordinary integers and the reduction zeta -> 10 mod 41.
int ranks[16];
void test(){
 constexpr int p=41;
 constexpr int powers[5]={1,10,18,16,37};
 static int neginv[p]={};
 if(!neginv[1]){
    for(int r=1;r<p;r++)for(int b=1;b<p;b++)
       if(r*b%p==p-1)neginv[r]=b;
 }
 int T[5][5][5];
 for(int a=0;a<5;a++)for(int i=0;i<5;i++)for(int j=0;j<5;j++){
   int v=0;
   if(i==j)v=i==a?5:0;
   else for(int m=0;m<5;m++){
     int x=m*i*i+pp[q[1+m]][a]*i;
     int y=m*j*j+pp[q[1+m]][a]*j;
     v+=powers[(100+x-y)%5];
   }
   T[a][i][j]=v%p;
 }
 int piv[15][15]={}, rank=0;
 for(int i=4;i>0;i--)for(int j=i-1;j>=0;j--)
 for(int k=4;k>0;k--)for(int l=k-1;l>=0;l--){
   int v[15]={};
   for(int a=0;a<5;a++)for(int b=0;b<5;b++){
     // Combine both ordered products in the same mixed-monomial column.
     int hi=max(a,b),lo=min(a,b);
     v[hi*(hi+1)/2+lo]+=T[a][i][k]*T[b][j][l]-T[a][j][k]*T[b][i][l];
   }
   for(int h=0;h<15;h++){
     int x=(v[h]+2*p*p)%p;
     if(!x)continue;
     if(!piv[h][h]){
       for(int u=h;u<15;u++)piv[h][u]=(v[u]+2*p*p)%p;
       if(++rank==15){ranks[15]++;return;}
       break;
     }
     int z=neginv[piv[h][h]]*x%p;
     for(int u=h+1;u<15;u++)v[u]+=z*piv[h][u];
   }
 }
 ranks[rank]++;bad++;
 if(bad<=10){cerr<<"defect "<<rank<<" ";for(int i:q)cerr<<i<<" ";cerr<<endl;}
}
