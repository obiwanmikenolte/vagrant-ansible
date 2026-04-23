#
#-*- mode: ruby -*-
# vi: set ft=ruby :

Vagrant.configure("2") do |config|

  config.vm.define "controller" do |box|
    box.vm.provider "virtualbox" do |vbox|
      vbox.memory = 2048
    end
    box.vm.boot_timeout = 600
    box.vm.box = "cloud-image/ubuntu-26.04"
    box.vm.hostname = "ansible-controller"
    box.vm.network "private_network", ip: "10.42.42.40"
    box.vm.network "forwarded_port", guest: 80, host: 4080
    box.vm.network "forwarded_port", guest: 443, host: 40443
    box.vm.provision "shell", path: "provision/controller.py", run: "always"
    box.vm.synced_folder ".", "/vagrant", disabled: false, type: "virtualbox"
    box.trigger.before :destroy do |trigger|
      trigger.run_remote = {inline: "rm /vagrant/provision/id_ed25519.pub || exit 0"}
    end
  end

  (1..3).each do |node|
    config.vm.define "node#{node}" do |box|
      box.vm.provider "virtualbox" do |vbox|
        vbox.memory = 1024
      end
      box.vm.boot_timeout = 600
      box.vm.box = "cloud-image/ubuntu-26.04"
      box.vm.hostname = "ansible-node#{node}"
      box.vm.network "private_network", ip: "10.42.42.4#{node}"
      box.vm.network "forwarded_port", guest: 80, host: "4#{node}80"
      box.vm.network "forwarded_port", guest: 443, host: "4#{node}443"
      box.vm.provision "shell", path: "provision/node.py", run: "always"
      box.vm.synced_folder ".", "/vagrant", disabled: false, type: "virtualbox"
    end
  end

end
