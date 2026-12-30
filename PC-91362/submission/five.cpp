// PC-91362, dimension 5. C++17. See PROOF.md for the ray action and rank test.
// Permutations are numbered lexicographically. prod[i][j] means i after j.
#include <string>
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
#include <set>
#include <cassert>
#include <limits>
#ifdef NDEBUG
#error "Compile with assertions enabled."
#endif
static_assert(std::numeric_limits<int>::digits>=31);
using namespace std;
using P=array<int,5>;
using T=array<int,6>;
using G=array<int,30>;
bool stream_words=false;
P pp[120]; int invp[120],prod[120][120],q[6], mp[6][6][120];
// Indexed by destination, with the source basis and its outcome permutation.
struct Action {T src, aff;};
vector<Action> group;
vector<int> ties[6][6][120];
int rankP(P p){int n=0;for(int i=0;i<5;i++){n*=5-i;for(int j=i+1;j<5;j++)n+=p[j]<p[i];}return n;}
void init(){
 P p={0,1,2,3,4};int n=0;
 do{assert(rankP(p)==n);pp[n++]=p;}while(next_permutation(p.begin(),p.end()));
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
   P v;for(int k=0;k<5;k++)v[k]=pp[i][pp[j][k]];
   int a=prod[i][j]=rankP(v);if(!a)invp[j]=i;
 }
 // Close five generators under composition as permutations of the 30 rays.
 G e,shift,phase,chirp,ft,conj;int iv[]={0,1,3,2,4};
 for(int d=0;d<6;d++)for(int j=0;j<5;j++){
    int t=5*d+j,m=d-1;e[t]=t;
    shift[t]=5*d+(j+(d?10-2*m:1))%5;
    phase[t]=5*d+(j+(d?1:0))%5;
    chirp[t]=5*(d?(m+1)%5+1:0)+j;
    ft[t]=d==0?5+(5-j)%5:(d==1?j:5*(iv[m]+1)+(j*3*iv[m])%5);
    conj[t]=d?5*((5-m)%5+1)+(5-j)%5:j;
 }
 set<G> seen={e};vector<G> queue={e};
 for(size_t i=0;i<queue.size();i++)for(G h:{shift,phase,chirp,ft,conj}){
   G u;for(int j=0;j<30;j++)u[j]=h[queue[i][j]];
   if(seen.insert(u).second)queue.push_back(u);
 }
 assert(queue.size()==6000);
 for(auto g:queue){
   assert(set<int>(g.begin(),g.end()).size()==30);
   Action a;
   for(int d=0;d<6;d++){
    P u;int k=g[5*d]/5;
    for(int j=0;j<5;j++){assert(g[5*d+j]/5==k);u[j]=g[5*d+j]%5;}
    a.src[k]=d;a.aff[k]=rankP(u);
   }
   group.push_back(a);
 }
 // Minimum image in position 1 for fixed sources i, j and relative rank t.
 for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(i!=j)
 for(int t=0;t<120;t++){
  int &x=mp[i][j][t];x=121;auto &v=ties[i][j][t];
  for(int k=0;k<(int)group.size();k++){
    auto &a=group[k];if(a.src[0]!=i||a.src[1]!=j)continue;
    int w=prod[prod[a.aff[1]][t]][invp[a.aff[0]]];
    if(w<x){x=w;v.clear();}if(w==x)v.push_back(k);
  }
  assert(!v.empty());
 }
}
long long covered=0, counts[7],bad=0;
// Return the stabilizer size for a lexicographic minimum, zero otherwise.
int stabilizer(){
 int st=0;
 for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(i!=j){
   int t=prod[q[j]][invp[q[i]]];assert(mp[i][j][t]>=q[1]);if(mp[i][j][t]>q[1])continue;
   for(auto k:ties[i][j][t]){
     auto &a=group[k];int right=invp[prod[a.aff[0]][q[i]]];
     int h=2;
     for(;h<6;h++){
      int r=prod[prod[a.aff[h]][q[a.src[h]]]][right];
      if(r<q[h])return 0;
      if(r>q[h])break;
     }
     if(h==6)st++;
   }
 }
 assert(st&&6000%st==0);return st;
}
void test(); extern int ranks[16];
void rec(int d){
 if(d==6){
  int st=stabilizer();if(!st)return;
  covered+=6000/st;
  counts[d]++;
  test();
  if(stream_words)for(int i=1;i<=5;i++)cout<<q[i]<<(i==5?'\n':' ');
  return;
 }
 for(int v=0;v<120;v++){
   q[d]=v;bool ok=true;
   for(int i=0;i<d;i++){
    if(mp[i][d][prod[v][invp[q[i]]]]<q[1] || mp[d][i][prod[q[i]][invp[v]]]<q[1]){ok=false;break;}
   }
   if(!ok)continue;
   if(d<5){
    for(int i=0;i<=d&&ok;i++)for(int j=0;j<=d&&ok;j++)if(i!=j){
     int t=prod[q[j]][invp[q[i]]];assert(mp[i][j][t]>=q[1]);if(mp[i][j][t]>q[1])continue;
     for(auto k:ties[i][j][t]){
      auto &a=group[k];int right=invp[prod[a.aff[0]][q[i]]];
      // Stop at the first unavailable source or first unequal coordinate.
      for(int h=2;h<=d&&a.src[h]<=d;h++){
        int w=prod[prod[a.aff[h]][q[a.src[h]]]][right];
        if(w<q[h]){ok=false;break;}if(w>q[h])break;
      }
      if(!ok)break;
     }
    }
   }
   if(ok){counts[d]++;rec(d+1);}
 }
}
int main(int argc,char** argv){
 assert(argc==1 || (argc==2 && string(argv[1])=="--stream"));
 stream_words=(argc==2);
 ios::sync_with_stdio(false);
 init();
 rec(1);
 cout.flush();
 assert(cout);
 ostream& summary=stream_words ? cerr : cout;
 for(int j=0;j<=15;j++)if(ranks[j])summary<<"rank "<<j<<" count "<<ranks[j]<<endl;
 summary<<"prefix counts";
 for(int i=1;i<=6;i++)summary<<" "<<counts[i];
 summary<<endl;
 summary<<"covered "<<covered<<" bad "<<bad<<endl;
 assert(covered==24883200000LL);
 assert(counts[6]==4147602 && ranks[15]==counts[6] && !bad);
}
#ifdef STANDARD41
#include "rank41.inc"
#else
#include "rank.inc"
#endif
