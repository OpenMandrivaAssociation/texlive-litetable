%global tl_name litetable
%global tl_revision 77682

Name:		texlive-%{tl_name}
Epoch:		1
Version:	3.9A
Release:	%{tl_revision}.1
Summary:	Class schedules with colorful course blocks
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/litetable
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/litetable.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/litetable.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/litetable.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a colorful timetable design, developed using
expl3, and based on TikZ.

