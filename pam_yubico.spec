%define _disable_ld_no_undefined 1

Summary:	Provides support for One Time Passwords (OTP) authentication
Name:		pam_yubico
Version:	2.4
Release:	14
License:	GPLv2
Group:		System/Libraries
Url:		https://www.yubico.com/support/terms-conditions/yubico-end-of-life-policy/eol-products/?project=yubico-pam
Source0:	http://yubico-pam.googlecode.com/files/%{name}-%{version}.tar.gz
# ldap_get_values_len returns bervals. ldap_value_free takes char **.
Patch0:		pam_yubico-2.4-ldap-value-free-len.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	pkgconfig(ldap)
BuildRequires:	pam-devel
BuildRequires:	ykclient-devel >= 2.3

%description
The Yubico authentication device Yubikey generates one-time passwords that can
be used for authentication. This module allows you to use the Yubikey device to
authenticate to the PAM system.

The Yubico PAM module provides an easy way to integrate the Yubikey into your
existing user authentication infrastructure.

%prep
%autosetup -p1

%build
%serverbuild
# OpenLDAP hides ldap_init and ldap_simple_bind_s unless this is set.
# Preset CFLAGS, or the configure macro replaces them with optflags alone.
export CFLAGS="%{optflags} -DLDAP_DEPRECATED=1"
%configure2_5x \
	--disable-static \
	--libdir=/%{_lib} \
	--with-pam-dir=/%{_lib}/security

%make

%install
%makeinstall_std

%files
%doc COPYING ChangeLog NEWS README
/%{_lib}/security/pam_yubico.so

