import glob,re
f,=glob.glob('/input/*')
open(f'/out{f[3:-2]}out','w').write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open(f).read())))))