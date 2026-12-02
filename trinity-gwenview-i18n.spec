%bcond clang 1

# TDE variables
%define tde_pkg gwenview-i18n
%define tde_prefix /opt/trinity


%undefine __brp_remove_la_files
%define dont_remove_libtool_files 1
%define _disable_rebuild_configure 1

# fixes error: Empty %files file …/debugsourcefiles.list
%undefine _debugsource_template

%define tarball_name %{tde_pkg}-trinity


Name:			trinity-%{tde_pkg}
Version:		14.1.6
Release:		2
Summary:		Internationalization support for Gwenview [Trinity]
Group:			Applications/Utilities
URL:			https://www.trinitydesktop.org/

License:	GPLv2+


BuildArch:	noarch

Source0:		https://mirror.ppa.trinitydesktop.org/trinity/releases/R%{version}/main/applications/graphics/%{tarball_name}-%{version}.tar.xz

BuildSystem:    cmake

BuildOption:    -DCMAKE_BUILD_TYPE="RelWithDebInfo"
BuildOption:    -DCMAKE_INSTALL_PREFIX=%{tde_prefix}
BuildOption:    -DINCLUDE_INSTALL_DIR=%{tde_prefix}/include/tde
BuildOption:    -DPKGCONFIG_INSTALL_DIR=%{tde_prefix}/%{_lib}/pkgconfig
BuildOption:    -DSHARE_INSTALL_PREFIX=%{tde_prefix}/share
BuildOption:    -DBUILD_ALL=ON -DBUILD_DOC=ON -DBUILD_TRANSLATIONS=ON

BuildRequires:	trinity-tdelibs-devel >= %{version}
BuildRequires:	trinity-tdebase-devel >= %{version}
BuildRequires:	trinity-tde-cmake >= %{version}

BuildRequires:	desktop-file-utils

BuildRequires:	gettext

%{!?with_clang:BuildRequires:	gcc-c++}

BuildRequires:	pkgconfig


%description
Gwenview is a fast and easy to use image viewer/browser for TDE.
All common image formats are supported, such as PNG(including transparency),
JPEG(including EXIF tags and lossless transformations), GIF, XCF (Gimp
image format), BMP, XPM and others. Standard features include slideshow,
fullscreen view, image thumbnails, drag'n'drop, image zoom, full network
transparency using the KIO framework, including basic file operations and
browsing in compressed archives, non-blocking GUI with adjustable views.
Gwenview also provides image and directory KParts components for use e.g. in
Konqueror. Additional features, such as image renaming, comparing,
converting, and batch processing, HTML gallery and others are provided by the
KIPI image framework.


%conf -p
unset QTDIR QTINC QTLIB
export PATH="%{tde_prefix}/bin:${PATH}"


%install -a
## File lists
%find_lang gwenview


%files -f gwenview.lang
%defattr(-,root,root,-)
%doc AUTHORS COPYING
%lang(da) %{tde_prefix}/share/doc/tde/HTML/da/gwenview/
%lang(de) %{tde_prefix}/share/doc/tde/HTML/de/gwenview/
%lang(et) %{tde_prefix}/share/doc/tde/HTML/et/gwenview/
%lang(fr) %{tde_prefix}/share/doc/tde/HTML/fr/gwenview/
%lang(it) %{tde_prefix}/share/doc/tde/HTML/it/gwenview/
%lang(nl) %{tde_prefix}/share/doc/tde/HTML/nl/gwenview/
%lang(pl) %{tde_prefix}/share/doc/tde/HTML/pl/gwenview/
%lang(pt) %{tde_prefix}/share/doc/tde/HTML/pt/gwenview/
%lang(pt_BR) %{tde_prefix}/share/doc/tde/HTML/pt_BR/gwenview/
%lang(ru) %{tde_prefix}/share/doc/tde/HTML/ru/gwenview/
%lang(sv) %{tde_prefix}/share/doc/tde/HTML/sv/gwenview/

