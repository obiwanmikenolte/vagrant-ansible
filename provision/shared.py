#!/usr/bin/env python3

import logging
import os
import subprocess
import datetime

admin_user = 'ansible-admin'
admin_home_dir = f'/home/{admin_user}'
provision_dir = '/vagrant/provision'

def InstallPackage(package):
    install = subprocess.run(f'dpkg -l {package}', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    if install.returncode == 1:
        logging.info(f'Installing {package}')
        subprocess.run(f'apt-get install -y {package}', shell=True, check=True)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

apt_update_file = '/var/lib/apt/periodic/update-success-stamp'
today = datetime.datetime.today()
try:
    modified_date = datetime.datetime.fromtimestamp(os.path.getmtime(apt_update_file))
except:
    modified_date = datetime.datetime(1970,1,1,0,0)

apt_update_file_age = today - modified_date

if apt_update_file_age.days > 1:
    logging.info(f"{apt_update_file} is {apt_update_file_age.days} days old. Running apt-get update")
    subprocess.run('apt-get update', shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    subprocess.run(f'touch {apt_update_file}', shell=True, check=True)

admin_user_check = subprocess.run(f'id -u {admin_user}', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
if admin_user_check.returncode == 1:
    subprocess.run(f'useradd -d {admin_home_dir} -m {admin_user} -G sudo -s /bin/bash', shell=True)
