<%def name="foo()">
    <%call expr="bar(3)" args="num">
        <foo>${caller.body(num)}</foo>
    </%call>
</%def>
<%def name="bar(count)">
    %for num in range(count):
        <bar>${caller.body(num)}</bar>    %endfor
</%def>
