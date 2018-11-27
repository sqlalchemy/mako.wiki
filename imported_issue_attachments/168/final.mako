<%inherit file="middle.mako" />
<%def name="foo()">
${parent.foo()}
</%def>