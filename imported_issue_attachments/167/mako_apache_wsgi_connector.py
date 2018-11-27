#!/usr/bin/python
#
# This small script enables any .mako file in the web root to be run as a Mako template.  Much to
# the horror of Python purists, it provides PHP-style web pages, but written in Python! :)  See my
# philosophy below the instructions.
# 
# To install:
# 
#   1. Ensure Apache, Python, and Mako are working on your machine.
#      For Mako, "easy_install mako" works nicely.
#      
#   2. Ensure the "modwsgi" module is enabled in Apache.  On many platforms, "a2enmod wsgi"
#      works.
#      
#   3. Place this script somewhere on your machine (but not on your web root).  I'll assume
#      you placed it in "/usr/local/mako_apache_wsgi_connector.py".
#
#   4. Try running the file to ensure your Python/Mako setup is correct.  On Linux, for example,
#      run "/usr/local/mako_apache_wsgi_connector.py" at the command line.  It should run silently
#      without errors.
#      
#   5. Add the following line to your Apache configuration file (httpd.conf or similar):
#   
#        WSGIScriptAliasMatch ^.*\.mako$ /usr/local/mako_apache_wsgi_connector.py
#        
#      This line tells Apache to send any *.mako files to the script for Mako processing.
#      
#   6. Code HTML files (i.e. Mako templates) anywhere in your web root, and be sure to name them
#      with a .mako extension.
#      
#   If you encounter errors, be sure to check Apache's error log file for hints.
# 
# My philosophy is there are times when full application stacks like Django fit the bill.  There are
# other times when a person just needs a simple web page with a little code in it.  Sometimes it's
# overkill to do MVC design and object-relational mappings (other times it's the right thing to do).
# This method of Python-based web pages adds one more tool to the developer's belt.
# 
# This script is forked from a similar script in the Mako examples/ directory that uses the built-
# in web server.  
# 
# Happy Python Coding, 
# 
# Conan Albrecht <conan$warp,byu,edu>


import cgi, re, os, os.path
from mako.lookup import TemplateLookup
from mako import exceptions

error_style = 'html' # select 'text' for plaintext error reporting
module_directory = '/tmp/mako_template_cache/'  # where to place compiled templates (speeds things up considerably), or None to disable the cache


def application(environ, start_response):
    """Serves requests using the WSGI callable interface."""
    # convert the GET/POST submissions to a dictionary
    fieldstorage = cgi.FieldStorage(
            fp = environ['wsgi.input'],
            environ = environ,
            keep_blank_values = True
    )
    d = dict([(k, getfield(fieldstorage[k])) for k in fieldstorage])

    # create a TemplateLookup based on the URI
    request_uri = environ['SCRIPT_NAME']
    if request_uri.startswith('/'):
      request_uri = request_uri[1: ]
    filepath = os.path.join(environ['DOCUMENT_ROOT'], request_uri)
    filedir, filename = os.path.split(filepath)
    lookup = TemplateLookup(directories=[ filedir ], filesystem_checks=True, output_encoding='utf-8', module_directory=module_directory)

    # render the template
    try:
        template = lookup.get_template(filename)
        start_response("200 OK", [('Content-type','text/html'), ('charset', 'utf-8')])
        return [template.render_unicode(**d).encode('utf-8')]
        
    except exceptions.TopLevelLookupException:
        start_response("404 Not Found", [])
        return ["The Mako wsgi conncetor cannot find the file %s relative to the web server root." % environ['SCRIPT_NAME']]
        
    except:
        if error_style == 'text':
            start_response("200 OK", [('Content-type','text/plain'), ('charset', 'utf-8')])
            return [exceptions.text_error_template().render_unicode().encode('utf-8')]
        else:
            start_response("200 OK", [('Content-type','text/html'), ('charset', 'utf-8')])
            return [exceptions.html_error_template().render_unicode().encode('utf-8')]
 
def getfield(f):
    """convert values from cgi.Field objects to plain values."""
    if isinstance(f, list):
        return [getfield(x) for x in f]
    else:
        return f.value

 


