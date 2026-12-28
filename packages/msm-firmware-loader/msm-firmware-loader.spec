# DRAFT: not yet built.
Name:           msm-firmware-loader
Version:        1.9.0
Release:        0.1%{?dist}
Summary:        Load firmware from the partitions of Qualcomm devices
License:        MIT
URL:            https://gitlab.postmarketos.org/postmarketOS/msm-firmware-loader
Source0:        %{url}/-/archive/%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  systemd-rpm-macros

%description
Mounts the firmware partitions of a Qualcomm device read-only and makes their
files visible to the kernel, so the firmware does not have to be redistributed.
From postmarketOS.

%prep
%autosetup

%build
sed -i 's|/usr/sbin/|%{_bindir}/|' *.service

%install
install -Dpm755 msm-firmware-loader.sh %{buildroot}%{_bindir}/msm-firmware-loader.sh
install -Dpm755 msm-firmware-loader-unpack.sh %{buildroot}%{_bindir}/msm-firmware-loader-unpack.sh
install -Dpm644 msm-firmware-loader.service %{buildroot}%{_unitdir}/msm-firmware-loader.service
install -Dpm644 msm-firmware-loader-unpack.service %{buildroot}%{_unitdir}/msm-firmware-loader-unpack.service

%post
%systemd_post msm-firmware-loader.service msm-firmware-loader-unpack.service

%preun
%systemd_preun msm-firmware-loader.service msm-firmware-loader-unpack.service

%postun
%systemd_postun msm-firmware-loader.service msm-firmware-loader-unpack.service

%files
%license LICENSE
%doc README.md
%{_bindir}/msm-firmware-loader.sh
%{_bindir}/msm-firmware-loader-unpack.sh
%{_unitdir}/msm-firmware-loader.service
%{_unitdir}/msm-firmware-loader-unpack.service

%changelog
* Mon Dec 28 2026 Smech <smech@smech.xyz> - 1.9.0-0.1
- Draft recipe
