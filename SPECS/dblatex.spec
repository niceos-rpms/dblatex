Name:           dblatex
Version:        0.3.12
Release:        1%{?dist}
Summary:        DocBook to LaTeX/ConTeXt Publishing
Summary(ru):    Публикация DocBook в LaTeX/ConTeXt

License:        GPL-2.0-or-later AND GPL-2.0-only AND LPPL-1.3a AND LicenseRef-DMIT AND LicenseRef-Fedora-Public-Domain
URL:            https://dblatex.sourceforge.net/
Source0:        https://downloads.sourceforge.net/%{name}/%{name}3-%{version}.tar.bz2
# RU: Source1 из docbook-xsl, текст лицензии.
# EN: Source1 from docbook-xsl, license text.
Source1:        COPYING-docbook-xsl

Patch0:         https://src.fedoraproject.org/rpms/dblatex/raw/rawhide/f/dblatex-0.3.11-disable-debian.patch
Patch1:         https://src.fedoraproject.org/rpms/dblatex/raw/rawhide/f/dblatex-0.3.11-which-shutil.patch
Patch2:         https://src.fedoraproject.org/rpms/dblatex/raw/rawhide/f/dblatex-0.3.11-replace-inkscape-by-rsvg.patch
# RU: Patch3 отправлен в апстрим: https://sourceforge.net/p/dblatex/patches/12/
# EN: Patch3 submitted upstream: https://sourceforge.net/p/dblatex/patches/12/
Patch3:         https://src.fedoraproject.org/rpms/dblatex/raw/rawhide/f/dblatex-0.3.12-replace-imp-by-importlib.patch
# RU: Patch4 отправлен в апстрим: https://sourceforge.net/p/dblatex/patches/13/
# EN: Patch4 submitted upstream: https://sourceforge.net/p/dblatex/patches/13/
Patch4:         https://src.fedoraproject.org/rpms/dblatex/raw/rawhide/f/dblatex-0.3.12-adjust-submodule-imports.patch
# RU: Апстримабельно: убираем shebang у неисполняемых файлов.
# EN: Upstreamable: remove shebangs from non-executable files.
Patch5:         https://src.fedoraproject.org/rpms/dblatex/raw/rawhide/f/dblatex-0.3.12-remove-shebangs-from-non-scripts.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  libxslt
BuildRequires:  python3-devel
BuildRequires:  texlive-openvas-pdfdeps

Requires:       docbook-dtds
Requires:       libxslt
Requires:       python3
Requires:       texlive-openvas-pdfdeps
Requires:       libxslt docbook-dtds

# Requires:      texlive-base
# Requires:      texlive-collection-latex
# Requires:      texlive-collection-xetex
# Requires:      texlive-collection-fontsrecommended
# Requires:      texlive-xmltex texlive-xmltex-bin
# Requires:      texlive-anysize
# Requires:      texlive-appendix
# Requires:      texlive-bibtopic
# Requires:      texlive-changebar
# Requires:      texlive-ec
# Requires:      texlive-fancybox
# Requires:      texlive-jknapltx
# Requires:      texlive-multirow
# Requires:      texlive-overpic
# Requires:      texlive-passivetex
# Requires:      texlive-pdfpages
# Requires:      texlive-subfigure
# Requires:      texlive-stmaryrd
# Requires:      texlive-wasysym
# Requires:      texlive-xmltex-bin

%description
dblatex is a tool that transforms SGML/XML DocBook documents into DVI, PostScript
or PDF by translating them into LaTeX (and related TeX workflows).

%description -l ru
dblatex — программа для преобразования SGML/XML DocBook-документов в DVI,
PostScript или PDF через промежуточную генерацию LaTeX (и связанных TeX-процессов).

%prep
%autosetup -n %{name}3-%{version} -p1

# RU: build_scripts использует аргументы install; фиксируем пути установки.
# EN: build_scripts uses install args; fix installation paths.
sed -i -e "/if not(install.install_data)/i \        install.install_data = '%{_prefix}'" setup.py
sed -i -e "s|self._install_lib = .*|self._install_lib = '%{python3_sitelib}'|" setup.py

# RU: Не поставляем contrib-части.
# EN: Do not ship contrib parts.
rm -rf lib/contrib

%build
%pyproject_wheel

%install
%pyproject_install
%py3_shebang_fix %{buildroot}%{_bindir}/dblatex

# RU: Эти файлы уже поставляются TeX Live, не дублируем.
# EN: These files are already shipped by TeX Live, do not duplicate.
for file in bibtopic.sty enumitem.sty ragged2e.sty passivetex/ xelatex/; do
  rm -rf %{buildroot}%{_datadir}/dblatex/latex/misc/$file
done

# RU: Складываем стили dblatex в дерево texmf-dist, чтобы их видел LaTeX.
# EN: Move dblatex styles into texmf-dist so LaTeX can find them.
install -d %{buildroot}%{_datadir}/texlive/texmf-dist/tex/latex/dblatex
while IFS= read -r -d '' f; do
  mv "$f" %{buildroot}%{_datadir}/texlive/texmf-dist/tex/latex/dblatex/$(basename "$f")
done < <(find %{buildroot}%{_datadir}/dblatex/latex/ -type f -name '*.sty' -print0)

while IFS= read -r -d '' f; do
  mv "$f" %{buildroot}%{_datadir}/texlive/texmf-dist/tex/latex/dblatex/$(basename "$f")
done < <(find %{buildroot}%{_datadir}/dblatex/latex/ -type f -name '*.xetex' -print0)

rmdir %{buildroot}%{_datadir}/dblatex/latex/misc 2>/dev/null || :
rmdir %{buildroot}%{_datadir}/dblatex/latex/contrib/example 2>/dev/null || :
rmdir %{buildroot}%{_datadir}/dblatex/latex/contrib 2>/dev/null || :
rmdir %{buildroot}%{_datadir}/dblatex/latex/style 2>/dev/null || :

install -d %{buildroot}%{_sysconfdir}/dblatex

# RU: В пакете docs идут из исходников, каталог /usr/share/doc не нужен.
# EN: Docs are shipped from sources; /usr/share/doc staging dir is not needed.
rm -rf %{buildroot}%{_datadir}/doc

# RU: Док-файл из апстрима с CR.
# EN: Upstream doc file contains CRLF.
sed -e 's/\r$//' xsl/mathml2/README > README-xsltml
touch -r xsl/mathml2/README README-xsltml

# RU: Лицензионный файл для docbook-xsl.
# EN: License file for docbook-xsl.
cp -p %{SOURCE1} COPYING-docbook-xsl

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} %{buildroot}/*

%post
%{_bindir}/texhash >/dev/null 2>&1 || :

%postun
%{_bindir}/texhash >/dev/null 2>&1 || :

%files
%doc COPYRIGHT docs/manual.pdf COPYING-docbook-xsl README-xsltml
%{_mandir}/man1/dblatex.1*
%{_bindir}/dblatex
%{python3_sitelib}/dbtexmf/
%{python3_sitelib}/dblatex-*.dist-info/
%{_datadir}/dblatex/
%{_datadir}/texlive/texmf-dist/tex/latex/dblatex/
%dir %{_sysconfdir}/dblatex

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.3.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
