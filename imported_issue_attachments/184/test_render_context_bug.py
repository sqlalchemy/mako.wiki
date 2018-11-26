from unittest import TestCase
from mako.template import Template

class TestRenderContextBug(TestCase):
    def test(self):
        subtmpl = Template("", uri="subtempl")
        tmpl = Template(
            '''
            <%
            subtmpl.render_context(context)
            %>
            <%block name="bottom_block"/>
            ''',
            module_filename='mod.tmp')

        # For me, this raises AttributeError with the message:
        #
        #   Namespace 'self:subtempl' has no member 'bottom_block'
        #
        # After the call the .render_context, context['self'] contains
        # (incorrectly, I think) the namespace of subtmpl.
        #
        tmpl.render_unicode(subtmpl=subtmpl)
