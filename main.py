import glob as g
f,=g.glob('/input/*')
print(sum(map(int,g.re.findall(r'took=(\d+)ms',open(f).read()))),file=open('/output'+f[6:-2]+'out','w'))