Name:           modora
# The date is the version; Release is only the field rpmbuild requires.
Version:        20261210
Release:        1
Summary:        Personal Fedora configuration and package set

License:        MIT
URL:            https://github.com/OctHe/Modora

BuildArch:      noarch

# The package is installed on top of Fedora Workstation; the desktop is
# provided by the base system.
#
# Packages from the former image-builder blueprint.

# GNOME mail client
Requires:       evolution

Requires:       nushell

# Search tool
Requires:       ack

# Editor
Requires:       vim-enhanced

# Terminal
Requires:       screenfetch
Requires:       tmux

# Development suite
Requires:       cmake
Requires:       make
Requires:       ctags
Requires:       cscope
Requires:       python3-pip
Requires:       pylint
Requires:       python3-isort

# Numerical computation
Requires:       octave
Requires:       octave-communications
Requires:       octave-signal

# Highlight info
Requires:       info

# useradd(8) is provided by shadow-utils, which is mandatory in the Fedora
# Workstation core group, so no explicit package dependency is needed.

%description
Modora packages the configuration of the former image-builder blueprint as an
RPM.  It installs the default user environment into /etc/skel, sets the default
login shell for new users to Nushell, and pulls in the packages used by the
Modora Fedora setup.

%prep
# Nothing to unpack; the RPM is built from the working tree.

%build

%check
# There is no test suite; make sure every configuration file is present.
for f in \
    skel/.vim/vimrc \
    skel/.config/tmux/tmux.conf \
    skel/.pylintrc \
    skel/.infokey \
    skel/.local/share/applications/top.desktop \
    skel/.local/share/applications/screenfetch.desktop; do
    test -s "$f"
done

%install
install -d %{buildroot}%{_sysconfdir}/skel
cp -a skel/. %{buildroot}%{_sysconfdir}/skel/

%post
# Match the former blueprint's /etc/default/useradd: SHELL=/usr/bin/nu.
# "useradd -D" only changes the SHELL entry and keeps the other Fedora defaults.
if [ -x /usr/bin/nu ] && command -v useradd >/dev/null 2>&1; then
    useradd -D -s /usr/bin/nu >/dev/null 2>&1 || :
fi

%postun
if [ "$1" -eq 0 ]; then
    # Put the stock shell back if this package is what changed it.
    if [ "$(sed -n 's/^SHELL=//p' %{_sysconfdir}/default/useradd 2>/dev/null)" = /usr/bin/nu ] \
       && command -v useradd >/dev/null 2>&1; then
        useradd -D -s /bin/bash >/dev/null 2>&1 || :
    fi
fi

%files
%defattr(-,root,root,-)
%license LICENSE
%doc README.md

%dir %{_sysconfdir}/skel/.vim
%config(noreplace) %{_sysconfdir}/skel/.vim/vimrc

%dir %{_sysconfdir}/skel/.config
%dir %{_sysconfdir}/skel/.config/tmux
%config(noreplace) %{_sysconfdir}/skel/.config/tmux/tmux.conf

%config(noreplace) %{_sysconfdir}/skel/.pylintrc
%config(noreplace) %{_sysconfdir}/skel/.infokey

%dir %{_sysconfdir}/skel/.local
%dir %{_sysconfdir}/skel/.local/share
%dir %{_sysconfdir}/skel/.local/share/applications
%config(noreplace) %{_sysconfdir}/skel/.local/share/applications/top.desktop
%config(noreplace) %{_sysconfdir}/skel/.local/share/applications/screenfetch.desktop
