#!/usr/bin/env python3

import os
import subprocess
import sys
sys.path.append('/vagrant/provision')

import shared 
provision_dir = shared.provision_dir
admin_user = shared.admin_user 
admin_home_dir = shared.admin_home_dir

shared.InstallPackage('ansible-core')

if not os.path.exists(f'{admin_home_dir}/.ssh'):
    subprocess.run(f'mkdir {admin_home_dir}/.ssh', shell=True)

if not os.path.exists(f'{provision_dir}/id_ed25519.pub'):
    if os.path.exists(f'/home/{admin_user}/.ssh/id_ed25519'):
        os.remove(f'{admin_home_dir}/.ssh/id_ed25519')
    subprocess.run(f'ssh-keygen -t ed25519 -f {admin_home_dir}/.ssh/id_ed25519 -N "" \
            -C "{admin_user}@ansible-controller"', shell=True)
    subprocess.run(f'cp {admin_home_dir}/.ssh/id_ed25519.pub {provision_dir}', shell=True)
else:
    remote_ssh_key_age = os.stat(f'{provision_dir}/id_ed25519.pub').st_mtime
    local_ssh_key_age = os.stat(f'{admin_home_dir}/.ssh/id_ed25519.pub').st_mtime
    if remote_ssh_key_age < local_ssh_key_age:
        print(f"Remote SSH key age of {remote_ssh_key_age} is older than local key's age of {local_ssh_key_age}.")
        print('Overwriting remote')
        subprocess.run(f'cp {admin_home_dir}/.ssh/id_ed25519.pub {provision_dir}/id_ed25519.pub', shell=True)

if not os.path.exists(f'{admin_home_dir}/.ssh/authorized_keys'):
    subprocess.run(f'cp {provision_dir}/id_ed25519.pub {admin_home_dir}/.ssh/authorized_keys', shell=True)
if not os.path.exists(f'{admin_home_dir}/.ssh/config'):
    subprocess.run(f'cp {provision_dir}/ssh_config {admin_home_dir}/.ssh/config', shell=True)

subprocess.run(f'chown -R {admin_user}:{admin_user} {admin_home_dir}', shell=True)
