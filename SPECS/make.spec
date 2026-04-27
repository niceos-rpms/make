Name:           make
Version:        4.4.1
Release:        1%{?dist}
Summary:        GNU Make build utility
Summary(ru):    Сборочная утилита GNU Make
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/make/
Source0:        https://ftp.gnu.org/gnu/make/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
GNU Make is a build automation tool that controls compilation and linking of
programs and can run other commands to build projects. It uses Makefiles to
define build rules and dependencies and can perform incremental and parallel
builds to speed up development workflows.

%description -l ru
GNU Make — это утилита для автоматизации процесса сборки программ. Она
управляет компиляцией и линковкой исходного кода и выполняет другие задачи,
связанные со сборкой. Make использует файлы Makefile для определения правил и
зависимостей и поддерживает инкрементальную и параллельную сборку.

%prep
%setup -q

%build
%configure \
    --disable-silent-rules
make %{?_smp_mflags}

%install
make DESTDIR=%{buildroot} install
rm -rf %{buildroot}%{_infodir}

%find_lang %{name}

%check
make %{?_smp_mflags} check

%files -f %{name}.lang
%defattr(-,root,root)
%{_bindir}/*
%{_includedir}/gnumake.h
%{_mandir}/*/*

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 4.4.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
