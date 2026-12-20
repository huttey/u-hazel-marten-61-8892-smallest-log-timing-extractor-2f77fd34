import re,glob
p=glob.glob('/input/*')[0]
open('/output/'+p[7:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read())))))
