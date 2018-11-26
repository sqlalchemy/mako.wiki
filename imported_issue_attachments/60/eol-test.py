#!/usr/local/bin/python
from mako.template import Template
data = {'message':'Hello, World!'}
for eol in ["\n", "\r\n", "\r"]:
    t = "${message}" + eol
    open('tmp.mako','wb').write(t)
    out = Template(filename='tmp.mako').render(**data)
    expected = "Hello, World!" + eol
    print "eol:", repr(eol), "\t output:",
    if out == expected:
        print "ok"
    else:
        print "bad - got:", repr(out)
