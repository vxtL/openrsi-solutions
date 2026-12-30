// Independent exact verification of an untrusted list of permutation ranks.
// Run with assertions active. No headers or group tables from the search.
#ifdef NDEBUG
#error Assertions are needed.
#endif
#include <array>
#include <algorithm>
#include <cassert>
#include <map>
#include <set>
#include <vector>
#include <iostream>
#include <limits>
using namespace std;
static_assert(numeric_limits<int>::digits>=31);
using Perm=array<int,5>;
using Word=array<int,6>;
struct Motion{Word to, out;};
vector<Motion> motions;
map<Perm,int> id;
Perm labels[120];
int compose[120][120], back[120], conjugators[120][120];
int mod(int x){return (x%5+5)%5;}
int line(int d,int x,int y){return d? mod(y-2*(d-1)*x):mod(x);}

void affine(){
 Perm p={0,1,2,3,4};
 int k=0;
 do {labels[k]=p;id[p]=k++;}while(next_permutation(p.begin(),p.end()));
 for(int i=0;i<120;i++)for(int j=0;j<120;j++){
  Perm t;
  for(int a=0;a<5;a++)t[a]=labels[i][labels[j][a]];
  compose[i][j]=id.at(t);
  if(!compose[i][j])back[i]=j;
 }
 for(int i=0;i<120;i++)for(int j=0;j<120;j++)
 for(int s=0;s<120;s++) conjugators[i][j]+=(compose[i][s]==compose[s][j]);
 set<pair<Word,Word>> found;
 for(int a=0;a<5;a++)for(int b=0;b<5;b++)
 for(int c=0;c<5;c++)for(int d=0;d<5;d++){
  int det=mod(a*d-b*c);
  if(det!=1&&det!=4)continue;
  for(int u=0;u<5;u++)for(int v=0;v<5;v++){
   Motion g{};
   for(int s=0;s<6;s++){
    int matches=0;
    for(int t=0;t<6;t++){
     Perm perm={-1,-1,-1,-1,-1};
     bool ok=true;
     for(int x=0;x<5&&ok;x++)for(int y=0;y<5;y++){
      int h=line(s,x,y), w=line(t,a*x+b*y+u,c*x+d*y+v);
      if(perm[h]!=-1&&perm[h]!=w){ok=false;break;}
      perm[h]=w;
     }
     if(ok){g.to[s]=t;g.out[s]=id.at(perm);matches++;}
    }
    assert(matches==1);
   }
   assert(set<int>(g.to.begin(),g.to.end()).size()==6);
   assert(found.emplace(g.to,g.out).second);
   motions.push_back(g);
  }
 }
 assert(motions.size()==6000);
}

// Sum fixed-point counts for each affine map and simultaneous relabeling.
long long burnside(){
 long long sum=0;
 for(auto &g:motions){
  vector<pair<int,int>> cycles;
  bool seen[6]={};
  for(int i=0;i<6;i++)if(!seen[i]){
   int w=0,l=0;
   for(int j=i;!seen[j];j=g.to[j]){
    w=compose[g.out[j]][w];l++;seen[j]=true;
   }
   cycles.emplace_back(w,l);
  }
  for(int h=0;h<120;h++){
   long long fixed=1;
   for(auto [w,l]:cycles){
    int t=0;for(int j=0;j<l;j++)t=compose[h][t];
    fixed*=conjugators[w][t];
   }
   sum+=fixed;
  }
 }
 cout<<"sum fixed "<<sum<<" orbit count "<<sum/720000<<endl;
 assert(sum%720000==0);
 return sum/720000;
}

// Precompute minima by inserting actual assignments at both source bases.
struct Cell{int least=120;vector<unsigned short> ids;};
Cell cells[6][6][120][120];
void cache(){
 for(unsigned short k=0;k<motions.size();k++){
  const auto &g=motions[k];int i=-1,j=-1;
  for(int d=0;d<6;d++){if(g.to[d]==0)i=d;if(g.to[d]==1)j=d;}
  assert(i>=0&&j>=0&&i!=j);
  for(int x=0;x<120;x++)for(int y=0;y<120;y++){
   auto &z=cells[i][j][x][y];
   int r=compose[compose[g.out[j]][y]][back[compose[g.out[i]][x]]];
   if(r<z.least){z.least=r;z.ids.clear();}
   if(r==z.least)z.ids.push_back(k);
  }
 }
}
void canonical(const Word &q){
 for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(i!=j){
  const auto &z=cells[i][j][q[i]][q[j]];
  assert(!z.ids.empty()&&z.least>=q[1]);
  if(z.least==q[1])for(int k:z.ids){
   const auto &g=motions[k];
   Word image{};
   for(int d=0;d<6;d++)image[g.to[d]]=compose[g.out[d]][q[d]];
   int r=back[image[0]];
   for(auto &v:image)v=compose[v][r];
   assert(image>=q);
  }
 }
}

// Evaluate minors, without expanding any quadratic forms, at 15 inputs.
int rays[6][5][25];
void initialize_rays(){
 auto wave=[](int m,int j,int x){return 1<<mod((m*x+j)*x);};
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int h=0;h<5;h++){
  rays[0][h][5*i+j]=5*((i==h&&j==h)-(i==j));
  for(int m=0;m<5;m++) rays[m+1][h][5*i+j]=wave(m,h,i)*wave(-m,-h,j)%31;
 }
}
void rank_test(const Word &q){
 int values[25][15];
 for(int t=0;t<25;t++){
  int r[5];
  for(int h=0;h<5;h++){
   int s=31;
   for(int d=0;d<6;d++)s+=rays[d][labels[q[d]][h]][t];
   values[t][h]=r[h]=s%31;
  }
  int k=5;
  for(int h=0;h<5;h++)for(int l=h+1;l<5;l++)values[t][k++]=(r[h]+r[l])%31;
 }
 int piv[15][15]={};int rank=0;
 for(int i=0;i<25;i+=5)for(int j=i+5;j<25;j+=5)
 for(int a=0;a<5;a++)for(int b=0;b<a;b++){
  int v[15];
  for(int h=0;h<15;h++)
   v[h]=(961+values[i+a][h]*values[j+b][h]-values[i+b][h]*values[j+a][h])%31;
  for(int k=14;k>=0;k--)if(v[k]){
   if(piv[k][k]==0){
    copy(v,v+k+1,piv[k]);if(++rank==15)return;
    break;
   }
   for(int h=0;h<k;h++)v[h]=(961+piv[k][k]*v[h]-v[k]*piv[k][h])%31;
  }
 }
 cerr<<"rank "<<rank<<" at ";for(int t:q)cerr<<t<<" ";cerr<<endl;
 assert(false);
}
// Each normalized input word has five ranks. The leading identity is implicit.
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 affine();
 long long count=burnside();
 cache();
 initialize_rays();
 Word prev={-1},q={};
 for(long long n=0;n<count;n++){
  for(int j=1;j<6;j++){
   cin>>q[j];assert(cin&&q[j]>=0&&q[j]<120);
  }
  assert(prev<q);prev=q;
  canonical(q);
  rank_test(q);
 }
 string tail;assert(!(cin>>tail)&&cin.eof()&&!cin.bad());
 cout<<"verified "<<count<<" distinct minima at rank 15 mod 31"<<endl;
}
