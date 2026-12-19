"""Integration smoke test for the optional ACE observer."""
import argparse
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from lexical_coverage import measure
from localize import chart


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("ace")
    p.add_argument("observer")
    p.add_argument("image")
    args=p.parse_args()
    args.timeout,args.memory,args.workers=14,900,1
    jobs=list(enumerate(["Der Hund schläft.", "Der Hund schlafen.",
                         "Die Kinder spielen im Garten.", "Der Hund schläft."]))
    base=list(measure(args,jobs))
    args.ace=args.observer
    traces={}
    def capture(key, messages):
        traces[key]=[line[3:] for line in messages if line.startswith("@G\t")]
    result=list(measure(args,jobs,capture))
    assert base==result,(base,result)
    assert base[0]["status"]=="ok" and base[1]["status"]=="zero"
    assert traces[0]==traces[3]
    spans,failures,path,dropped=chart(traces[0],jobs[0][1])
    assert (0,8) in spans and (9,16) in spans and len(path)==1
    assert not dropped and any(h[3] for group in failures.values() for h in group)
    print("Observer smoke passed")


if __name__=="__main__":
    main()
