import os, bisect
source, = os.listdir('/input')
out = open('/output/' + source[:-2]+ 'out','w')
for line in list(open('/input/' + source))[2::2]:
    n = []
    for value in map(int, line.split()):
        i = bisect.bisect(n, value)
        n[i: i + 1] = value + 1,
    print(len(n), file = out)