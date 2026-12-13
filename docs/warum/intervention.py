"""Two local diagnostic interventions on a fresh GG archive. No installation."""
from studie import BUILD, ROOT, HERE, OUT, os, subprocess, sys, Path
import difflib
import tempfile
import tarfile
import io

GG = 'b3a7cddcd66a7c6da4e4455e2a08bf52ebe6b521'
# Hypothesis F: loosening the 'unmodified' guard should make attachment
# outside negation available even in a simple embedded final clause.
# Hypothesis E: sharing the modification state across the empty selector
# should remove the only outside attachment in the V2 perfect.
def modify(root, which):
    filename = 'rule-types.tdl' if which=='F' else 'schemata.tdl'
    p=root/filename
    before=p.read_text()
    if which=='F':
        i=before.index('adj-slash-intro-rule-final :=')
        j=before.index('adj-slash-intro-rule-initial :=',i)
        part=before[i:j]
        assert part.count('args <[synsem.loc.adjunction unmodified]>')==1
        after=before[:i]+part.replace('args <[synsem.loc.adjunction unmodified]>',
                                      'args <[synsem.loc.adjunction modifiable]>')+before[j:]
    else:
        mark='eps-vcomp-0 := restr-eps-vc-rule &'
        assert before.count(mark)==1
        after=before.replace(mark,mark+'''
    [ SYNSEM.LOC.ADJUNCTION #adj,
      ARGS.FIRST.SYNSEM.LOC.ADJUNCTION #adj ] &''')
    p.write_text(after)
    (OUT/(which+'.diff')).write_text(''.join(difflib.unified_diff(
        before.splitlines(True),after.splitlines(True),'a/'+filename,'b/'+filename)))

def main():
    versions={'GG1311':'6e0d2e426e3720483bccfb25d72f116634d6e887','GG1314':GG,'F':GG,'E':GG}
    for name in (sys.argv[1:] or versions):
        with tempfile.TemporaryDirectory(prefix='scope-',dir=OUT) as tmp:
            root=Path(tmp)
            data=subprocess.check_output(['git','-C',ROOT,'archive',versions[name]])
            with tarfile.open(fileobj=io.BytesIO(data)) as f:
                for x in f:
                    if not (x.isfile() or x.isdir()) or '..' in Path(x.name).parts or Path(x.name).is_absolute():
                        raise ValueError(x.name)
                    f.extract(x,root)
            if name in ('F','E'):
                modify(root,name)
            image=root/'test.dat'
            with (root/'log').open('w') as log:
                result=subprocess.run([BUILD/'ace','-g',root/'ace/config.parse.tdl','-G',image],
                        env=dict(os.environ,LC_ALL='en_US.UTF-8'),cwd=root,stdout=log,stderr=log)
            if result.returncode: raise RuntimeError((root/'log').read_text()[-800:])
            subprocess.run([sys.executable,HERE/'studie.py',name,image],check=True)
if __name__=='__main__':
    main()
