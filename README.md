sa-memcached
============

[![Build Status](https://github.com/softasap/sa-memcached/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-memcached/actions?query=workflow%3ACI)

Installs [memcached](https://memcached.org/) — the distributed,
high-performance, in-memory caching system primarily used to speed up sites
that make heavy use of databases — from the distro repositories, and applies
your tuning patches to the family config file.

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9 (memcached from AppStream), Alpine 3.19+ (community repo).

memcached_properties: list of regexes in form (regexp, line) to adjust the
family config file with necessary changes. The config path is
`/etc/memcached.conf` on Debian/Ubuntu, `/etc/sysconfig/memcached` on EL9
and `/etc/conf.d/memcached` on Alpine.

Example of usage (all parameters are optional)

Simple

  roles:
    - {
        role: "sa-memcached"
      }


Advanced:

  roles:
    - {
        role: "sa-memcached",
        memcached_properties:
          - {regexp: "^-p .*", line: "-p 1337"}
          - {regexp: "^-m .*", line: "-m 4096"}
          - {regexp: "^-c .*", line: "-c 2000"}
      }


Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `memcached_properties` | `[]` | lineinfile patches for the family config file (Debian `-p`-style options; EL/Alpine `KEY="value"` env style) |

see box-example folder of the repo for standalone deployment

Molecule testing
----------------

Default scenario (libvirt/KVM, local): `make molecule-libvirt`
(= `MOLECULE_TEST_ROLE=sa-memcached poetry run molecule test -s default`)
across ubuntu2404, debian13, rocky9 (official `rockylinux/9` box) and
alpine319. Acceptance proves the daemon WORKS: service running+enabled,
11211/tcp listener bound, and a REAL set/get key round-trip through the
ASCII protocol. Docker scenario (CI): `make molecule-docker` — geerlingguy
ubuntu2404/ubuntu2604 containers with the safe cgroup-v2 recipe; memcached
is pure userspace, so the docker verify runs the same gold set/get
acceptance in-container.

Copyright and license
---------------------

Copyright - Vyacheslav Voronenko

Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)
