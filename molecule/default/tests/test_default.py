import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")


def test_hosts_file(host):
    f = host.file("/etc/hosts")

    assert f.exists
    assert f.user == "root"
    assert f.group == "root"


def test_memcached_installed(host):
    assert host.package("memcached").is_installed


def test_memcached_config(host):
    # family paths: debian/ubuntu /etc/memcached.conf, EL
    # /etc/sysconfig/memcached, alpine /etc/conf.d/memcached
    dist = host.system_info.os
    if dist in ("ubuntu", "debian"):
        conf = host.file("/etc/memcached.conf")
    elif dist == "alpine":
        conf = host.file("/etc/conf.d/memcached")
    else:
        conf = host.file("/etc/sysconfig/memcached")
    assert conf.exists
