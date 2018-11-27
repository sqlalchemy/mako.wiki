#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Testcase for Mako ticket #174
(Relative include from a parent template breaks with module_directory)

...though, in retrospect, that should say "parent directory".

This has been tested to successfully trigger the bug in a virtualenv built with
`pip install -E venv mako`
"""
# Tested against a virtualenv built with `pip install -E venv mako`
# (For those who've forgotten, pip's default behaviour is to exclude the system
#  site-packages folder unless explicitly asked otherwise)

import os, shutil, subprocess, tempfile
from mako.lookup import TemplateLookup

def ensure(path):
    if not os.path.exists(path):
        os.makedirs(path)
    return path

def run_testcase(root):
    cache = ensure(os.path.join(root, 'cache'))

    # We want this to fail no matter how deep your test dir is.
    min_test_depth = len(os.path.normpath(cache).split(os.sep))
    tmpl_root = ensure(os.path.join(root, 'templates'))
    tmpl_deep = ensure(os.path.join(tmpl_root, *(['foo'] * min_test_depth)))

    lookup = TemplateLookup(directories=[tmpl_deep],
        default_filters=['unicode', 'h'],
        module_directory=cache)

    with open(os.path.join(tmpl_root, 'common.incl'), 'w') as fh:
        fh.write("Bug not triggered. Huh.")

    with open(os.path.join(tmpl_deep, 'test.html'), 'w') as fh:
        fh.write('<%%include file="%scommon.incl" />' % ('../' * min_test_depth))

    tmpl_obj = lookup.get_template('test.html')

    print "Test templates set up. Calling render()"
    print "The next thing you should see is a permission denied error."
    print
    print tmpl_obj.render()

if __name__ == '__main__':
    from optparse import OptionParser
    parser = OptionParser()
    parser.add_option('--stage2', action="store_true", dest="stage2", default=False,
            help="Used to re-call as a subprocess in a generated environment.")
    parser.add_option('--testdir', action="store", dest="testdir", default=None,
            help="Used to re-call as a subprocess in a generated environment.")

    opts, args  = parser.parse_args()

    # Make this as effortless as possible. Automatically build a virtualenv.
    if opts.stage2:
        run_testcase(os.getcwd())
    else:
        if opts.testdir:
            print "Reusing test directory: %s" % opts.testdir
            testdir = os.path.abspath(opts.testdir)
        else:
            testdir = tempfile.mkdtemp(prefix='testcase-', dir=os.getcwd())

        src_script = os.path.abspath(__file__)
        dest_script = os.path.join(testdir, 'testcase.py')
        os.chdir(testdir)

        if not opts.testdir:
            print "Creating test environment in %s" % testdir
            shutil.copy(src_script, dest_script)
            subprocess.check_call(['pip', 'install', '-E', 'venv', 'mako'])

        print "Spawning %s" % dest_script
        try:
            subprocess.check_call(['venv/bin/python', dest_script, '--stage2'])
        except subprocess.CalledProcessError, err:
            print
            print "Note how the path it's trying to write is in the filesystem root."
            print "You can re-run this test in the existing setup with --testdir"
