import sys,numpy as np
a=np.loadtxt(sys.argv[1],delimiter=',',usecols=range(5)); a.astype('<f8').tofile(sys.argv[2]); print(int(a[0,0]),int(a[-1,0])+60000)
