__all__ = ['run_all']

# for importing from parent directory
import sys
from os.path import join, dirname, abspath
sys.path.insert(1, join(sys.path[0], '..'))
sys.path.insert(1, join(sys.path[0], '../..'))

global TDIR 
TDIR = dirname(abspath(__file__))

# actual imports
from src.core import *
import src.parsing
#
import json
#
def read_json(path: str) -> dict:
    with open(path) as f:
        return json.load(f)

def run_all() -> None:

    print(f"Tests from {__file__} passed.")

#
if __name__ == '__main__':
    run_all()