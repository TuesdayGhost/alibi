src=open("f.py").read().split('print("quad')[0]+"\n"+"def joint"+open("f.py").read().split("def joint")[1].split("for n in")[0];exec(src)
for n in [128]:
  b=None
  for m in [1,16,32,64,256,1024]:
    A=joint(n,m,"HE");B=joint(n,m,"EH");C=((np.sqrt(A)-np.sqrt(B))**2).sum()/2;b=b or C;print("L",2*n,m,C,"ratio/m2",b/C/m**2,A.sum(),B.sum())
