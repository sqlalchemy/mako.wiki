# -*- coding: iso-8859-1 -*-
from mako import exceptions


try:
    foo = u'àèìòù'
    raise RuntimeError('test')
except:
    template = exceptions.html_error_template()
    body = template.render()
    print body
