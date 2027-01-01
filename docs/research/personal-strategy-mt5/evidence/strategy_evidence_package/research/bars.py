import sys
def B(k,n=15):
    L=[[float(x) for x in l.split(',')] for l in open(f'sc/{k}.15_1.csv')]; R=[[round((x-1.1)*1e4,2) for x in l[1:]] for l in L]
    return [[R[i][0],max(r[1] for r in R[i:i+n]),min(r[2] for r in R[i:i+n]),R[min(i+n,len(R))-1][3]] for i in range(0,len(R),n)]
if __name__=='__main__':
    for k in sys.argv[1:]:
        b=B(k); print('##',k,len(b)); print(' '.join(f'{i}:{o:g}/{h:g}/{l:g}/{c:g}' for i,(o,h,l,c) in enumerate(b) if 358<=i<425))
