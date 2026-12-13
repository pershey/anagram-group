import gc;gc.disable()
import os,codecs,_struct
from _collections import defaultdict
from itertools import repeat
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(I)[0]
b=open(I+'/'+f,'rb').read()

def net(n):
    # Batcher odd-even merge sort comparators for n inputs
    C=[];p=1
    while p<n:
        k=p
        while k:
            j=k%p
            while j+k<n:
                for i in range(min(k,n-j-k)):
                    if (i+j)//(p+p)==(i+j+k)//(p+p):C.append((i+j,i+j+k))
                j+=k+k
            k//=2
        p+=p
    return C

def keys(L,low=0):
    # L: words as bytes, every byte in 1..126 and never a whitespace byte.
    # Pads each word to m bytes with NUL, then sorts all words at once: byte i of
    # every word is one big int, and each comparator is a SWAR min/max on two of
    # them (bit 7 of each byte lane catches the borrow). Returns the sorted words.
    n=len(L);m=max(map(len,L))
    if m>24:
        if low:L=list(map(bytes.lower,L))
        T=b' '.join(L)
        if len(T)>400*n:
            # long words: the counts of each byte the text uses
            A=[x for x in map(bytes,zip(range(1,127))) if x in T]
            return [tuple(map(w.count,A)) for w in L]
        return map(bytes,map(sorted,L))
    B=_struct.pack(f'{m}s'*n,*L)
    if low:B=B.lower()
    c=[int.from_bytes(B[i::m],'little') for i in range(m)]
    H=int.from_bytes(b'\x80'*n,'little')
    for i,j in net(m):
        x=c[i];y=c[j]
        d=(x^y)&(((((x|H)-y)&H)>>7)*127)
        c[i]=x^d;c[j]=y^d
    o=bytearray(b'\n')*((m+1)*n)
    for i in range(m):o[i::m+1]=c[i].to_bytes(n,'little')
    K=bytes(o).split(b'\n');K.pop()
    return K

W=b.split()
if b.isascii():
    K=keys(W,1) if W else ()
else:
    # casefold, then give every distinct character a one-byte code (whitespace keeps
    # its ASCII byte) with a charmap codec; characters the sample missed are found
    # by an error handler and the text is encoded again.
    F=b.decode().casefold()
    S=' \t\n\r\x0b\x0c'
    C=list(set(F[::16]).difference(S))
    M=[]
    codecs.register_error('m',lambda x:(M.append(x.object[x.start:x.end]),(b'\x7f',x.end))[1])
    Z=[i for i in range(1,127) if chr(i) not in S]
    while 1:
        d=['\ufffe']*256;d[0]='\x00'
        for c in S:d[ord(c)]=c
        for c,i in zip(C,Z):d[i]=c
        e=codecs.charmap_encode(F,'m',codecs.charmap_build(''.join(d)))[0]
        if not M:break
        C+=set(''.join(M)).difference(C);M.clear()
        if len(C)>len(Z):break
    K=keys(e.split()) if len(C)<=len(Z) else map(''.join,map(sorted,F.split()))
K=list(K);Z=K[::50]
if len(set(Z))*10>len(Z)*9:D={};any(map(list.append,map(D.setdefault,K,iter(list,None)),W))
else:D=defaultdict(list);any(map(list.append,map(D.__getitem__,K),W))
with open(E('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','wb') as o:
    if D:o.write(b'\n'.join(map(b' '.join,D.values()))+b'\n')
os._exit(0)
