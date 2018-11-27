test_1 = """\
<%def name="foo()">
    <%call expr="bar(3)" args="num">
        <foo>${caller.body(num)}</foo>
    </%call>
</%def>
<%def name="bar(count)">
    %for num in range(count):
        <bar>${caller.body(num)}</bar>    %endfor
</%def>
<%call expr="foo()" args="num">
        In call: ${num}
</%call>
"""

test_2 = """
<%namespace file="./buggy.mako" import="*" />
<%call expr="foo()" args="num">
        In call: ${num}
</%call>
"""
# Note: buggy.mako contains exactly the same two defs as test_1, but 
# test_1 works while buggy.mako won't even compile.

from mako.lookup import TemplateLookup
from mako.template import Template

print '### Test 1 ###'
print Template(test_1).render()

print '### Test 2 ###'
import os
here = os.path.abspath('.')
lookup = TemplateLookup(directories=[here], module_directory=here)
print Template(test_2, lookup=lookup).render()















