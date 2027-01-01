Name:           dvd2chd
Version:        1.5.0
Release:        1%{?dist}
Summary:        Convert DVDs, Nuon games, audio CDs and music to CHD images

License:        GPL-3.0-or-later
Source0:        dvd2chd
Source1:        dvd2chd.1
Source2:        dvd2chd.bash-completion
Source3:        LICENSE
Source4:        dvd-image
BuildArch:      noarch

Requires:       bash
Requires:       coreutils
Requires:       gawk
Requires:       grep
Requires:       sed
Requires:       util-linux
Requires:       python3
Requires:       genisoimage
Requires:       cdrdao
Requires:       mame-tools
# Loaded at run time by dvd-image. Not in Fedora: see RPM Fusion free-tainted.
Requires:       libdvdcss
# For music files only
Recommends:     /usr/bin/ffmpeg
Recommends:     bash-completion

%description
dvd2chd copies a DVD sector for sector, decrypting any CSS-encrypted video,
checks that no scrambled video remains, then converts the image to MAME's CHD
format and verifies the result. It handles movies, Nuon games and Nuon-enhanced
movies, and also accepts ISO images and VIDEO_TS directories. Audio CDs, and CD
images with a cue sheet, become CD-type CHD images with their tracks and gaps.
Folders of music files become one audio CD image per album.

%prep
%setup -q -c -T
cp -p %{SOURCE3} .

%build

%install
install -Dpm 0755 %{SOURCE0} %{buildroot}%{_bindir}/dvd2chd
install -Dpm 0755 %{SOURCE4} %{buildroot}%{_libexecdir}/dvd2chd/dvd-image
install -Dpm 0644 %{SOURCE1} %{buildroot}%{_mandir}/man1/dvd2chd.1
install -Dpm 0644 %{SOURCE2} %{buildroot}%{bash_completions_dir}/dvd2chd

%check
bash -n %{SOURCE0}
bash -n %{SOURCE2}

%files
%license LICENSE
%{_bindir}/dvd2chd
%{_libexecdir}/dvd2chd/
%{_mandir}/man1/dvd2chd.1*
%{bash_completions_dir}/dvd2chd
