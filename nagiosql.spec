# TODO:
# - install dir - subpackage? how about doc? sql? ENABLE_INSTALLER?
#
%define		gitdate	2023-06-18
Summary:	Web based administration tool for Nagios
Name:		nagiosql
Version:	3.5.0
Release:	1
License:	BSD
Group:		Networking/Utilities
Source0:	https://downloads.sourceforge.net/nagiosql/NagiosQL%%20%{version}/%{name}-%{version}-git%{gitdate}.tar.bz2
# Source0-md5:	179e52b9750d63a55615e053234bb2ab
Source1:	%{name}-apache.conf
Source2:	%{name}.cfg
Source3:	%{name}-httpd.conf
Patch0:		%{name}-paths.patch
URL:		https://www.nagiosql.org/
Requires:	php(ftp)
Requires:	php(gettext)
Requires:	php(mbstring)
Requires:	php(mysqli)
Requires:	php(session)
Requires:	php(xml)
Requires:	webapps
Requires:	webserver(php) >= 7.2
Conflicts:	apache-base < 2.4.0-1
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

# libraries/pear is bundled and loaded by absolute path; the rest are in-tree includes
%define		_noautoreq_pear		HTML/Template/.* PEAR.* System.php functions/.* translator.php

%define		_appdir		%{_datadir}/%{name}
%define		_webapps	/etc/webapps
%define		_webapp		%{name}
%define		_webconfdir	%{_webapps}/%{_webapp}

%description
NagiosQL is a web based administration tool for Nagios 2 and Nagios 3.
It helps you to easily build a complex configuration with all options,
manage and use them. NagiosQL is based on a webserver with PHP, MySQL
and local file or remote access to the Nagios configuration files.

%prep
%setup -q
%patch -P0 -p1

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_appdir},%{_sysconfdir}/nagios,%{_sysconfdir}/%{name}/{,backup/}{hosts,services},%{_webconfdir}}

cp -a admin functions images install libraries scripts templates *.php *.ico $RPM_BUILD_ROOT%{_appdir}
cp -a config $RPM_BUILD_ROOT%{_webconfdir}
ln -sf %{_webconfdir}/config $RPM_BUILD_ROOT%{_appdir}

install %{SOURCE1} $RPM_BUILD_ROOT%{_webconfdir}/apache.conf
install %{SOURCE3} $RPM_BUILD_ROOT%{_webconfdir}/httpd.conf
install %{SOURCE2} $RPM_BUILD_ROOT%{_sysconfdir}/nagios

%triggerin -- apache1 < 1.3.37-3, apache1-base
%webapp_register apache %{_webapp}

%triggerun -- apache1 < 1.3.37-3, apache1-base
%webapp_unregister apache %{_webapp}

%triggerin -- apache-base
%webapp_register httpd %{_webapp}

%triggerun -- apache-base
%webapp_unregister httpd %{_webapp}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc doc/*
%{_sysconfdir}/nagios/*
%attr(2770,root,nagcmd) %{_sysconfdir}/%{name}
%dir %attr(750,root,http) %{_webconfdir}
# g+w required for install-time database configuration only
%dir %attr(1770,root,http) %config(noreplace) %verify(not md5 mtime size) %{_webconfdir}/config
%dir %{_webconfdir}/config/locale
%lang(da) %{_webconfdir}/config/locale/da_DK
%lang(de) %{_webconfdir}/config/locale/de_DE
%lang(en) %{_webconfdir}/config/locale/en_GB
%lang(es_AR) %{_webconfdir}/config/locale/es_AR
%lang(es) %{_webconfdir}/config/locale/es_ES
%lang(fr) %{_webconfdir}/config/locale/fr_FR
%lang(it) %{_webconfdir}/config/locale/it_IT
%lang(ja) %{_webconfdir}/config/locale/ja_JP
%lang(nl) %{_webconfdir}/config/locale/nl_NL
%lang(pl) %{_webconfdir}/config/locale/pl_PL
%lang(pt_BR) %{_webconfdir}/config/locale/pt_BR
%lang(ru) %{_webconfdir}/config/locale/ru_RU
%lang(zh) %{_webconfdir}/config/locale/zh_CN
%{_webconfdir}/config/*.css
%{_webconfdir}/config/*.php
%attr(640,root,root) %config(noreplace) %verify(not md5 mtime size) %{_webconfdir}/apache.conf
%attr(640,root,root) %config(noreplace) %verify(not md5 mtime size) %{_webconfdir}/httpd.conf
%{_appdir}
