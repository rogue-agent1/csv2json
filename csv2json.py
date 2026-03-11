#!/usr/bin/env python3
"""csv2json - Convert CSV to JSON. Zero deps."""
import sys,csv,json
def main():
    src=open(sys.argv[1]) if len(sys.argv)>1 and not sys.argv[1].startswith("-") else sys.stdin
    rows=list(csv.DictReader(src))
    print(json.dumps(rows,indent=2 if "--pretty" in sys.argv else None))
    sys.stderr.write(f"{len(rows)} rows\n")
if __name__=="__main__":main()
