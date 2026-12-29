// A second implementation of the PC-91290 integer enclosure tests.
// Build with clang++ -std=c++20 -O3 -ftrapv replay.cpp -o /tmp/pc91290-replay
// On overflow, failed division, resource exhaustion or precision loss no claim is made.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <utility>
using Z = __int128_t;
constexpr Z S=1000000000, S2=S*S, S3=S2*S;
constexpr Z half=S/2, split=505000000;
using Pair = std::pair<Z,Z>;
struct Box { Z c,C,r,R,k,K; };
enum Reason { OPEN, POWER, LENGTH, CHORD, COMPRESSION };
Z sq(Z x) {return x*x;}
Z max2(Z a,Z b) {return a>b?a:b;}
Z min2(Z a,Z b) {return a<b?a:b;}
Z mag(Z x) {return x<0?-x:x;}
Z down(Z a,Z b=S) {
    if(b<=0) std::abort();
    return a/b - (a%b<0);
}
Z up(Z a,Z b=S) {return -down(-a,b);}
Z root(Z t) {
    if(t<0) std::abort();
    Z n=S*t;
    // Float is only a starting guess. Both integer inequalities are checked.
    Z x=static_cast<Z>(std::sqrt(static_cast<long double>(n)));
    while(sq(x)>n) --x;
    while(sq(x+1)<=n) ++x;
    return x;
}
Z entropy(Z p) {
    if(3*p<=S) return up(5*S-9*p,54);
    if(p>=S) return 0;
    Z h=root((3*p-S)/2);
    return up((S+2*h)*sq(S-h),27*S2);
}
bool excludes(Pair left, Pair right) {
    auto [a,b]=left;
    auto [c,d]=right;
    if(max2(a,c)<0||max2(b,d)<0) return true;
    return (a<0&&d<0&&a*d>b*c)||(b<0&&c<0&&b*c>a*d);
}
Reason test(const Box& box, Z p, Z gap) {
    auto [c,C,r,R,k,K]=box;
    const Z q2=down(p*p),d=c-gap,D=C-gap,dl=down(d*d),dh=up(D*D);
    const Z cl=down(c*c),ch=up(C*C),rl=down(r*r),rh=up(R*R);
    const Z j=down(root(down(r*rl))*cl), y=down(j*j);
    if(4*y*S2>D*sq(S+D)) return POWER;
    const Z u=root(S-down(k*k))+1;
    const Z z=down(down(R*(S-R),R-q2)*(S+down(k*root(max2(0,S-up(q2*S,rl))))),u);
    const Z M=down(z*z);
    if(q2*M>rh*(S-cl)) return LENGTH;
    const Z L=down((S-q2)*M),B=down((S+q2)*M);
    const Z penalty=down(cl*min2(root(down(r*rl))-up(r*r),root(down(R*down(R*R)))-rh));
    auto bounded=[&](Z w,Z W,Z low) -> Pair {
        const Z t=up(S-rl+up((rh-q2)*W)-low,4);
        const Z P=down(rl*cl)+down(S-rh+down((rl+q2)*w)+B,4);
        const Z U=max2(dh-j,t-penalty);
        const Z F=up(2*U*(U<0?dl:dh)+up(8*D*K*entropy(P))-sq(max2(0,j-dh)));
        auto cubic=[&](Z T,Z Y) {
            Z V=max2(dh,up(rh*T)+t);
            Z a=(D+root(6*V-2*dl)+3)/3;
            return up(D*(2*a-D)*a*a,S3)-Y;
        };
        return {F,max2(cubic(ch,y),cubic(up(S+ch,2),down(r*rl*cl,S2)))};
    };
    auto ruled=[&](Z w,Z W,Z low) {
        Pair a=bounded(0,0,low),b=bounded(w,W,low);
        if(excludes(a,b)) return true;
        if(min2(a.first,a.second)>=0||min2(b.first,b.second)>=0) return false;
        Pair m=bounded(down(w,2),up(W,2),low);
        return excludes(a,m)&&excludes(m,b);
    };
    if(ruled(S-ch,S-cl,L)) return CHORD;
    if(p>half||c<610000000||K>285000000||R<570000000||r>700000000) return OPEN;
    const Z ul=root(S-up(K*K)), q=down(r*S,split);
    if(ul==0||q*ul<=S2) return OPEN;
    const Z l=down((k+down(ul*root(down(q*q)-S)))*S,S+up(2*R*u));
    const Z h=up((K+up(u*(root(up(4*R*R)-S)+1)))*S,S+down(q*ul));
    const Z a1=max2(0,r-up((S-down(l*k))*split,ul));
    const Z a2=l<K?0:max2(0,down(l*r)+down((l-K)*S,2*u));
    const Z A=root(down(a1*a1+a2*a2));
    if(A<=0) return OPEN;
    const Z b1=up(max2(mag(l*half+down((l-K)*S2,l<K?ul:u)),
                        mag(h*split+up((h-k)*S2,h>=k?ul:u))));
    const Z b2=up((S-down(l*k))*S,ul)-half;
    const Z b=root(up(sq(b1)+sq(b2)))+1;
    const Z Zhi=up(up(r*(S-r),r-q2)*(S+up(K*(root(S-down(q2*S,rh))+1))),ul);
    for(Z jump : {3500000,4500000}) {
        const Z X=down((S-down(split*split))*sq(z+jump),S2);
        if(!ruled(S-ch,S-cl,X)) continue;
        const Z zz=Zhi+jump;
        const Z pos=2*(zz-down((S-R)*(S+k),u));
        const Z neg=up(2*max2(0,(S-ul/2)*zz-(S-R)*ul)*S,q*ul-S2);
        const Z bound=max2(pos,neg);
        const Z rad=up(4*R*(S-down(l*l))*(2*R-half)*jump,S3);
        const Z alpha=up((root(rad)+1)*S+b*(root(up(zz*zz)-M)+1),A);
        const Z limit=up(sq(bound)+sq(alpha));
        if(limit<S-cl&&ruled(min2(limit,S-ch),limit,L)) return COMPRESSION;
    }
    return OPEN;
}
using Counts=std::array<long long,5>;
void visit(Box a,Z p,Z gap,Counts& counts) {
    auto why=test(a,p,gap);
    if(why!=OPEN) {++counts[why];return;}
    Box b=a;
    Z dc=3*(a.C-a.c),dr=5*(a.R-a.r),dk=a.K-a.k;
    if(dc>=dr&&dc>=dk) a.C=b.c=(a.c+a.C)/2;
    else if(dr>=dk) a.R=b.r=(a.r+a.R)/2;
    else a.K=b.k=(a.k+a.K)/2;
    if(a.c>=a.C||a.r>=a.R||a.k>=a.K) {
        std::fprintf(stderr,"unresolved c=%lld r=%lld k=%lld\n",(long long)a.c,(long long)a.r,(long long)a.k);
        std::exit(2);
    }
    visit(a,p,gap,counts);visit(b,p,gap,counts);
}
int main() {
    constexpr Z gap=344000000;
    for(Z p : {split,half}) {
        Counts c{};
        visit({gap,S,p,S,0,S},p,gap,c);
        std::printf("p0=%lld power=%lld length=%lld chord=%lld compression=%lld\n",
                    (long long)p,c[1],c[2],c[3],c[4]);
        std::fflush(stdout);
    }
    std::puts("PASS complete cover for G=344000000");
}
