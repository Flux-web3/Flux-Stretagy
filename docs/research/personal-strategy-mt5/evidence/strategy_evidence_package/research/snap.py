"""snap.py NAME files... : read-only copy with hashes and the hash of the run manifest. Refuses to overwrite a snapshot."""
import sys,os,shutil,hashlib,json,time
n=sys.argv[1]; d='snap/'+n
if os.path.exists(d): sys.exit('snapshot exists: '+n)
os.makedirs(d); H={}
for f in sys.argv[2:]:
    if os.path.isfile(f): g=os.path.join(d,os.path.basename(f)); shutil.copy2(f,g); os.chmod(g,0o444); H[os.path.basename(f)]=hashlib.sha256(open(g,'rb').read()).hexdigest()
m='out/manifest_817.csv'; json.dump(dict(name=n,taken=time.strftime('%F %T UTC',time.gmtime()),run_manifest_sha256=hashlib.sha256(open(m,'rb').read()).hexdigest() if os.path.exists(m) else None,files=H),open(d+'/SNAPSHOT.json','w'),indent=1); os.chmod(d+'/SNAPSHOT.json',0o444); print(n,len(H),'files')
