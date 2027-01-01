import numpy as np,glob
a=np.concatenate([np.load(f) for f in sorted(glob.glob('gold/*.npy'))]); a=a[np.argsort(a[:,0])]; a=a[np.r_[True,np.diff(a[:,0])>0]]
np.save('m1/XAUUSD_q.npy',a); m=np.c_[a[:,0],(a[:,1:5]+a[:,5:9])/2]; m[:,2]=m[:,1:5].max(1); m[:,3]=m[:,1:5].min(1); m.astype('<f8').tofile('m1/XAUUSD.bin'); g=np.diff(a[:,0])/864e5; print(len(a),(a[:,8]<a[:,4]).sum(),'gaps>4d',(g>4).sum(),np.percentile(a[:,8]-a[:,4],[50,95,99]).round(3))
