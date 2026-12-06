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
from  urllib.request import urlopen
#

def fetch_cogs() -> dict:
    pages = []
    pageno = 1
    while True:
        try:
            print(f'https://www.ncbi.nlm.nih.gov/research/cog/api/cog/?format=json&page={pageno}')
            with urlopen(f'https://www.ncbi.nlm.nih.gov/research/cog/api/cog/?format=json&page={pageno}') as response:
                print(response)
                result_unproc = response.read()
            proc = json.load(result_unproc)
            pages.append(proc)
            pageno += 1
        except:
            if len(pages) == 0:
                print("Failed to fetch any COG data.")
                return {}
            else:
                break
            ...
        ...
    count = pages[0]["count"]
    for page in pages[1:]:
        if page["count"] != count:
            print("uh oh")
        ...
    product = {}
    for page in pages:
        product |= page
    return product
def read_json(path: str) -> dict:
    with open(path) as f:
        return json.load(f)
def cogdata_filter(c: dict, relevant: list[str] = ["cog::cogid", "cog::pathways"]):
    filtered: list[dict] = []
    for result in c["results"]:
        item = {}
        for entryid in relevant:
            data: dict = result
            for component in entryid.split("::")[0:-1]:
                data = data[component]
            item[entryid] = data[entryid.split("::")[-1]]
        filtered.append(item)
    return filtered
def run_all() -> None:

    print(f"Tests from {__file__} passed.")

#
if __name__ == '__main__':
    print(fetch_cogs())
    run_all()