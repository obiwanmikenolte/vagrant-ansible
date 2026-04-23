#!/usr/bin/env python3

import os
import subprocess
import sys
sys.path.append('/vagrant/provision')

import shared
admin_user = shared.admin_user
admin_home_dir = shared.admin_home_dir
provision_dir = shared.provision_dir

if not os.path.exists(f'{admin_home_dir}/.ssh'):
    subprocess.run(f'mkdir {admin_home_dir}/.ssh', shell=True)

if not os.path.exists(f'{provision_dir}/id_ed25519.pub'):
    print(f"ERROR: {provision_dir}/id_ed25519.pub is missing. Provision the controller first.")
    sys.exit(1)
elif not os.path.exists(f'{admin_home_dir}/.ssh/authorized_keys') or \
        os.stat(f'{provision_dir}/id_ed25519.pub').st_mtime > \
        os.stat(f'{admin_home_dir}/.ssh/authorized_keys').st_mtime:
            print(f"{provision_dir}/id_ed25519.pub has been updated. Overwriting {admin_home_dir}/.ssh/authorized_keys.")
            subprocess.run(f'cp {provision_dir}/id_ed25519.pub {admin_home_dir}/.ssh/authorized_keys', shell=True)

subprocess.run(f'chown -R {admin_user}:{admin_user} {admin_home_dir}', shell=True)
