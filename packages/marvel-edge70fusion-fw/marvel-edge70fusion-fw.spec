# DRAFT, UNTESTED. Ships no firmware of its own.
Name:           marvel-edge70fusion-fw
Version:        0
Release:        0.1%{?dist}
Summary:        Firmware support for the Motorola Edge 70 Fusion (marvel)
License:        GPL-3.0-or-later
URL:            https://github.com/SmechMobile-Coalition/smechmobile-rpm-recipes
Source0:        README.marvel-firmware
Source1:        90-marvel-edge70fusion.preset

BuildArch:      noarch
BuildRequires:  systemd-rpm-macros

# Firmware that stays on the phone is loaded from its partitions.
Requires:       msm-firmware-loader
# Qualcomm services. Which of them marvel needs is UNKNOWN until tested.
Requires:       pd-mapper
Requires:       qrtr
Requires:       rmtfs
Requires:       tqftpserv
# Redistributable firmware from linux-firmware: none listed yet (UNKNOWN).

%description
Pulls in what the Motorola Edge 70 Fusion needs to load its firmware. It
contains no firmware files.

%prep
cp %{SOURCE0} .

%install
install -Dpm644 %{SOURCE1} %{buildroot}%{_presetdir}/90-marvel-edge70fusion.preset

%files
%doc README.marvel-firmware
%{_presetdir}/90-marvel-edge70fusion.preset

%changelog
* Mon Dec 28 2026 Smech <smech@smech.xyz> - 0-0.1
- Draft recipe
