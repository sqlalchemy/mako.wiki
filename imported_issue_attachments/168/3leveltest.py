#!python

from mako.template import Template
from mako.lookup import TemplateLookup

mylookup = TemplateLookup(directories=['.'], module_directory='.')

if __name__ == '__main__':
    mytemplate = mylookup.get_template('final.mako')
    print mytemplate.render(**{'c': 'foo'})