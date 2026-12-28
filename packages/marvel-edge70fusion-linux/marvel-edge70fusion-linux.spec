# DRAFT, UNTESTED: never built, never booted. Do not flash.
%global debug_package %{nil}
%global kver %{version}-%{release}.%{_arch}

Name:           marvel-edge70fusion-linux
Version:        7.4
Release:        0.1%{?dist}
Summary:        Linux kernel for the Motorola Edge 70 Fusion (marvel)
License:        GPL-2.0-only
URL:            https://www.kernel.org/
Source0:        https://cdn.kernel.org/pub/linux/kernel/v7.x/linux-%{version}.tar.xz
Source1:        milos-motorola-marvel.dts
Source2:        marvel.config

ExclusiveArch:  aarch64

BuildRequires:  bc
BuildRequires:  bison
BuildRequires:  elfutils-libelf-devel
BuildRequires:  findutils
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  kmod
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  perl-interpreter
BuildRequires:  python3

%description
Mainline Linux with an early device tree for the Motorola Edge 70 Fusion
(Qualcomm SM7635). Draft: it has not been booted on the phone.

%prep
%autosetup -n linux-%{version}
cp %{SOURCE1} arch/arm64/boot/dts/qcom/
echo 'dtb-$(CONFIG_ARCH_QCOM) += milos-motorola-marvel.dtb' >> arch/arm64/boot/dts/qcom/Makefile

%build
make ARCH=arm64 defconfig
scripts/kconfig/merge_config.sh -m .config %{SOURCE2}
make ARCH=arm64 olddefconfig
make ARCH=arm64 %{?_smp_mflags} LOCALVERSION=-%{release}.%{_arch} Image.gz modules dtbs

%install
make ARCH=arm64 LOCALVERSION=-%{release}.%{_arch} INSTALL_MOD_PATH=%{buildroot}%{_prefix} modules_install
rm -f %{buildroot}%{_prefix}/lib/modules/%{kver}/build %{buildroot}%{_prefix}/lib/modules/%{kver}/source
install -Dpm644 arch/arm64/boot/Image.gz %{buildroot}%{_prefix}/lib/modules/%{kver}/vmlinuz
install -Dpm644 arch/arm64/boot/dts/qcom/milos-motorola-marvel.dtb \
    %{buildroot}%{_prefix}/lib/modules/%{kver}/dtb/qcom/milos-motorola-marvel.dtb
install -Dpm644 .config %{buildroot}%{_prefix}/lib/modules/%{kver}/config

%check
# Fail if a required driver was dropped by olddefconfig.
for sym in PINCTRL_MILOS SM_GCC_MILOS INTERCONNECT_QCOM_MILOS; do
    grep -qE "^CONFIG_${sym}=[ym]$" .config
done

%files
%license COPYING
%{_prefix}/lib/modules/%{kver}/

%changelog
* Mon Dec 28 2026 Smech <smech@smech.xyz> - 7.4-0.1
- Draft recipe
