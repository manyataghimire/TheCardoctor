#!/usr/bin/env python
import os
import subprocess
import sys

os.chdir(r'c:\Users\Dell\Downloads\vehicleservicemanagement-master\vehicleservicemanagement-master')
sys.argv = ['manage.py', 'runserver']

from django.core.management import execute_from_command_line
execute_from_command_line(sys.argv)
