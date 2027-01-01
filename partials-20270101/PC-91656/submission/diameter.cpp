// Exact labelled path diameter for n <= 4. Only the C++17 standard library.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <string>
#include <stdexcept>
#include <unordered_set>
#include <unordered_map>

#include <vector>
#include <cstdint>
using namespace std;
using Key = uint64_t;
using Plane = unsigned;
struct SiteMap { unsigned char m[256]; };
vector<SiteMap> group;
struct Fiber { Plane first=65536; vector<int> choices; };
Fiber fiber[65536];
int n;
void need(bool cond){ if(!cond) throw logic_error("consistency check failed"); }
Plane plane(unsigned x, unsigned y){
  unsigned z=x^y;
  return (min({x,y,z})<<8) | (max({x,y,z})^min({x,y,z}));
}
unsigned get(Plane p,int k){
  unsigned a=p>>8,b=p&255;
  return k==0?a:k==1?b:a^b;
}
Plane act(const SiteMap& g,Plane p){return plane(g.m[p>>8],g.m[p&255]);}
Plane at(Key x,int j){return (x>>(16*(n-1-j)))&65535;}
void setup(){
  const int limit=1<<(2*n);
  vector<array<int,4>> perms;
  array<int,4> p={0,1,2,3};
  do {perms.push_back(p);}while(next_permutation(p.begin()+1,p.end()));
  int size=1;
  for(int i=0;i<n;i++)size*=6;
  for(int code=0;code<size;code++){
    SiteMap g{};
    for(int x=0;x<limit;x++){
      int c=code;
      for(int i=0;i<n;i++){
        g.m[x]|=perms[c%6][(x>>(2*i))&3]<<(2*i);
        c/=6;
      }
    }
    group.push_back(g);
  }
}
Key canonical(Key x,unsigned* multiplicity=nullptr){
  Plane p=at(x,0);
  auto &f=fiber[p];
  if(f.choices.empty()){
    for(int j=0;j<(int)group.size();j++){
      Plane b=act(group[j],p);
      if(b<f.first){f.first=b;f.choices.clear();}
      if(b==f.first) f.choices.push_back(j);
    }
  }
  Key best=~Key(0);unsigned count=0;
  for(int r:f.choices){
    const auto &g=group[r];
    Key y=f.first;
    for(int i=1;i<n;i++) y=(y<<16)|act(g,at(x,i));
    if(y<best){best=y;count=1;}else if(y==best)count++;
  }
  if(multiplicity){need(count>0 && group.size()%count==0);*multiplicity=group.size()/count;}
  return best;
}
unordered_set<Key> seen;
vector<Key> layer;
unordered_map<Key,int> distances;
void forward(Key x, int j,Key prefix,bool changed){
  if(j==n){
    if(changed){
      auto y=canonical(prefix);
      if(seen.insert(y).second)layer.push_back(y);
    }
    return;
  }
  auto p=at(x,j);
  forward(x,j+1,(prefix<<16)|p,changed);
  if(j+1>=n) return;
  auto q=at(x,j+1);
  for(int i=0;i<3;i++)for(int r=0;r<3;r++){
    auto a=get(p,i),b=get(q,r);
    auto u=plane(a,get(p,(i+1)%3)^b), v=plane(b,get(q,(r+1)%3)^a);
    forward(x,j+2,(prefix<<32)|(Key(u)<<16)|v,true);
  }
}
int main(int argc,char **argv){
  if(argc!=2 || string(argv[1]).size()!=1 || argv[1][0]<'1' || argv[1][0]>'4')return 2;
  n=argv[1][0]-'0'; setup();
  Key id=0,reverse=0;
  for(int i=0;i<n;i++){
    id=(id<<16)|plane(1u<<(2*i),2u<<(2*i));
    reverse=(reverse<<16)|plane(1u<<(2*(n-i-1)),2u<<(2*(n-i-1)));
  }
  id=canonical(id);reverse=canonical(reverse);
  layer.push_back(id);seen.insert(id);
  int depth=0,rev=-1;
  Key last=0;
  uint64_t total=0;
  cout<<"depth double_orbits ordered_planes"<<endl;
  while(!layer.empty()){
    vector<Key> old;
    old.swap(layer); uint64_t mass=0;
    last=old.front();
    for(Key x:old){
      distances[x]=depth;
      unsigned w;
      need(canonical(x,&w)==x);
      if(x==reverse)rev=depth;
      mass+=w;
      forward(x,0,0,false);
    }
    cout<<depth++<<" "<<old.size()<<" "<<mass<<endl;
    total+=mass;
  }
  uint64_t expected=1;
  for(int j=1;j<=n;j++)expected*=((1u<<(2*j))-1)*(1u<<(2*j-1))/6;
  need(total==expected && rev>=0);
  cout<<"n="<<n<<" depth="<<depth-1<<" reversal="<<rev<<" orbit_count="<<seen.size()<<" ordered_planes="<<total<<endl;
  cout<<"extremal";
  for(int i=0;i<n;i++)for(int j=0;j<2;j++){
    unsigned x=get(at(last,i),j);
    cout<<" +";
    for(int q=0;q<n;q++)cout<<"IXZY"[(x>>(2*q))&3];
  }
  cout<<endl;
  if(getenv("PC_EXPORT")) {
    for(auto& v:distances) cout<<"key "<<v.first<<" "<<v.second<<"\n";
  }
}
