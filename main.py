import glob
f=glob.glob("/input/*")[0]
open("/output/"+f[7:-2]+"out","wb").writelines(sorted(open(f,"rb"),key=lambda x:x[:-1]))