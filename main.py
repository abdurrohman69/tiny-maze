from glob import*
a=open(f:=glob('/input/*')[0]).read().split()[1:];h=open('/output/'+f[7:-2]+'out','w')
while a :
 R=int(a[0]);w=len(a[2])+1;g='#'+'#'.join(a[2:R+2])+'#'*w;a=a[R+2:];e=g.index('E');v=q={g.index('S')};d=0
 while q and e not in q:q={x+t for x in q for t in(-1,1,-w,w)if g[x+t]!='#'}-v;v|=q;d+=1
 print(d if e in q else-1,file=h)
