# This file is an  interface for the rest of the program, for use as a command-line tool if porting is inconvenient or unnecessary.
# Very much not done.
from core import *
from linclust import *
from dijkstra import *
from floydwarshall import *
from communitydetection import *
from parsing import *

import argparse
parser = argparse.ArgumentParser(description='DESCRIPTION.')
parser.add_argument('operation')
parser.add_argument('--read-from-text', '-t', nargs=1, action='store_false') # Whether to interpret the 'graph' argument as a literal representation of a graph rather than a filepath to it.
parser.add_argument('--graph', '-g', nargs=1, required=True) 
parser.add_argument('--write-to-file', '-w', nargs=1, required=False) # if provided, writes to the file instead of printing to console.
args = parser.parse_args()
print(-1)
op = args.operation


if op in ['greedy','gic']:
    print(1)
elif op in ['dijkstra', 'dij']:
    print(2)
elif op in ['floydwarshall', 'fw']:
    print(3)
elif op in ['louvain']:
    print(4)
elif op in ['leiden', 'lei']:
    print(5)
elif op:
    print("uhoh")
else:
    print(f"Operation \"{op}\" not recognized, or not implemented.")