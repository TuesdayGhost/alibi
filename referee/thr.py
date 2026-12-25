import sys;sys.argv=["x","none"]
src=open("eig2.py").read().split('if sys.argv[1]=="E"')[0];exec(src)
for v in (.155,.158,.16,.162,.165):
    a,q=formula(v);x,z,W=setup(160,q,.018,.3);A=piece(x,z,W,q,v);B=piece(x,z,W,q,1-v)
    print(v,"formula %.6f excess@Y=160 %.6f"%(a,solve(lambda a:v**a*A+(1-v)**a*B,a,a+.003)-a),flush=True)
