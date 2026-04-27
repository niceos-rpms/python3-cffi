%bcond_with tests

Name:           python3-cffi
Version:        1.17.1
Release:        1%{?dist}
Summary:        CFFI - Foreign Function Interface for Python
Summary(ru):    CFFI — внешний интерфейс вызова функций для Python
License:        MIT
URL:            https://pypi.python.org/pypi/cffi
Source0:        https://pypi.python.org/packages/source/c/cffi/cffi-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}


BuildRequires:  libffi-devel
BuildRequires:  python3-devel
BuildRequires:  python3-pycparser
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml
%if %{with tests}
BuildRequires:  curl-devel
BuildRequires:  openssl-devel
BuildRequires:  python3-pytest
%endif

Requires:       python3
Requires:       python3-pycparser

%description
CFFI is a Python library that allows calling C functions and using C data types directly from Python. It provides a
convenient and safer way to integrate C code into Python programs.

%description -l ru
CFFI (C Foreign Function Interface) — библиотека для Python, позволяющая вызывать функции на C и использовать типы
данных C напрямую из Python. Она упрощает и делает безопаснее интеграцию низкоуровневого кода на C в Python-приложения.

%prep
%autosetup -n cffi-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%check
%if %{with tests}
%pytest -q
%else
%pyproject_check_import
%endif

%files
%{python3_sitelib}

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.17.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
