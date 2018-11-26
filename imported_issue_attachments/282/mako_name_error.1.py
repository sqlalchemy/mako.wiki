from mako.template import Template
tmpl = """
%if includes['bct']:
${bct(crumbs)}
%endif
<%def name="bct(crumbs)">
<% assert False %>
${crumbs}
</%def>
"""

print('test case #1')
mytemplate = Template(tmpl, strict_undefined=False)
print(mytemplate.render(includes={'bct': False}))

print('test case #2')
try:
    mytemplate = Template(tmpl, strict_undefined=False)
    print(mytemplate.render(includes={'bct': True}))
except AssertionError:
    print ('assertion error thrown')

print('test case #3')
mytemplate = Template(tmpl, strict_undefined=True)
print(mytemplate.render(includes={'bct': False}, crumbs=[]))

print('test case #4')
mytemplate = Template(tmpl, strict_undefined=True)
print(mytemplate.render(includes={'bct': False}))
