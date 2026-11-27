import sys
import site
import os

site.addsitedir(f'/var/www/jakob/.venv/lib/python3.13/site-packages')

sys.path.insert(0, f'/var/www/jakob')

os.chdir(f'/var/www/jakob')

os.environ['VIRTUAL_ENV'] = f'/var/www/jakob/env'
os.environ['PATH'] = f'/var/www/jakob/env/bin:' + os.environ['PATH']

from app import app as application


