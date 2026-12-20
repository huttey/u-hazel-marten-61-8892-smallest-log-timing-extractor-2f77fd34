import glob,re
f,=glob.glob('/input/*')
open('/output/'+f[7:-2]+'out','w').write(f'{sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(f,'rb').read())))}')