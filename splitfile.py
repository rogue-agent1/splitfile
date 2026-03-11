#!/usr/bin/env python3
"""splitfile - Split files by lines or size. Zero deps."""
import sys,os
def main():
    if len(sys.argv)<2:print('Usage: splitfile.py <file> [-n lines] [-s size] [-p prefix]');sys.exit(1)
    fn=sys.argv[1];n=1000;prefix='split_'
    if '-n' in sys.argv:n=int(sys.argv[sys.argv.index('-n')+1])
    if '-p' in sys.argv:prefix=sys.argv[sys.argv.index('-p')+1]
    part=0;count=0;out=None
    for line in open(fn):
        if count%n==0:
            if out:out.close()
            part+=1;out=open(f'{prefix}{part:04d}.txt','w')
        out.write(line);count+=1
    if out:out.close()
    print(f'Split {count} lines into {part} files')
if __name__=='__main__':main()
