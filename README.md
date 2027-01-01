# dvd2chd

Convert a disc to an unencrypted [CHD](https://docs.mamedev.org/tools/chdman.html)
image with one command. It works with DVD-Video movies, Nuon games, Nuon-enhanced
movies, audio CDs and folders of music files.

For DVDs, `dvd2chd` copies the disc sector for sector, decrypting CSS-encrypted video with
`libdvdcss` on the way. It checks that no scrambled video remains, then creates
the CHD with MAME's `chdman` and verifies it. Menus, extra content and the
original disc layout are kept, and nothing is re-encoded.

Audio CDs are read with `cdrdao`, including the gaps between tracks, and become
CD-type CHDs. The disc type is detected automatically.

## Status

This is beta software. So far it has been tested with:

- a commercial encrypted movie DVD in a physical drive: it was ripped and
  converted, the decrypted ISO plays in VLC, and the CHD plays on an FPGA core
- a real audio CD in a physical drive: the CHD plays on an FPGA core
- a real Nuon game, from an ISO image: the CHD was byte-for-byte identical to
  one made with `chdman` alone
- a synthetic CSS-encrypted disc image with two title keys: the decrypted copy
  was identical to the unencrypted original
- synthetic audio CD images: the audio and track positions were preserved
- real albums in FLAC, WAV, Ogg and MP3 format: the audio in the CHDs matches the
  files, and the CHD of the FLAC album plays on the MiSTer Nuon core

The `--fast` option has **not** yet been tested with a physical drive. Reports are
welcome, but please don't attach disc images.

## Install on Fedora

`libdvdcss` is not in Fedora's repositories. It is in RPM Fusion's "tainted"
repository:

```bash
sudo dnf install https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm
sudo dnf install rpmfusion-free-release-tainted
```

Then download the `noarch.rpm` file from the
[releases page](https://github.com/dowdle/dvd2chd/releases) and install it:

```bash
sudo dnf install ./dvd2chd-*.noarch.rpm
```

Or build the package yourself:

```bash
sudo dnf install rpm-build
./build.sh
sudo dnf install ./rpms/dvd2chd-*.noarch.rpm
```

## Run without installing

`./dvd2chd` also works from the source directory. It needs Bash, Python 3,
util-linux, `libdvdcss`, `genisoimage`, `isoinfo`, `cdrdao`, and a `chdman` that has the
`createdvd` command.

## Use

```bash
dvd2chd -o ~/chd                             # the disc in /dev/sr0
dvd2chd -i /dev/sr1 -o ~/chd -w /scratch -k  # another drive; keep the ISO too
dvd2chd -i game.iso -n My_Game -o ~/chd      # an existing ISO image
dvd2chd -n My_Album -o ~/chd                 # an audio CD in /dev/sr0
dvd2chd -i album.cue -o ~/chd                # an audio CD image (.cue and .bin)
dvd2chd -i ~/Music -o ~/chd --dry-run        # list the CHDs music files would make
dvd2chd -i ~/Music -o ~/chd                  # one CHD for each album folder
```

| Option | Meaning |
|---|---|
| `-i`, `--input=PATH` | Disc drive, ISO image, CD image (`.cue` or `.toc`), directory containing `VIDEO_TS`, or directory of music files (default: `/dev/sr0`) |
| `-o`, `--output=DIR` | Directory for the finished files (default: current directory) |
| `-w`, `--workdir=DIR` | Directory for temporary files (default: output directory) |
| `-n`, `--name=NAME` | Base name of the output (default: disc label) |
| `-k`, `--keep-iso` | Also keep the decrypted ISO image (`.cue` and `.bin` for an audio CD) |
| `-e`, `--errors=MODE` | On DVD read errors: `abort`, `skip-block` or `skip-blocks` (default: `abort`) |
| `-d`, `--dry-run` | Only list the CHDs that music files would make |
| `-F`, `--fast` | Read audio CDs faster, with less error checking |
| `-s`, `--hunk-size=BYTES` | CHD hunk size |
| `-c`, `--compression=LIST` | CHD compression codecs |
| `-f`, `--force` | Overwrite existing output files |

See `man dvd2chd` for details and troubleshooting.

## Music files

Each folder with music in it (MP3, FLAC, Ogg, M4A, WAV and so on) becomes an audio
CD image, so `Artist/Album` becomes `Artist - Album.chd`. This needs `ffmpeg`.

- Tracks follow their track number tags, or else their file names.
- No gaps are added, so live and continuous albums still play without pauses.
- An album in one file is divided into tracks if it has a `.cue` sheet.
- Albums over 80 minutes or 99 tracks become several discs.
- Albums that are already converted are skipped, so you can run it again after
  adding music.

## Memory use

`chdman`'s FLAC codec doesn't free its memory, and would need over 20 GB for many
movies. `dvd2chd` checks the available memory and uses FLAC for DVDs only if it
fits. It also limits `chdman`'s memory, and keeps the decrypted ISO if a later
step fails. Avoid `/tmp` for output, as it is often kept in memory.

## Legal

This project contains no decryption code or keys; decryption is done by
`libdvdcss`, which is installed separately. Laws on circumventing DVD encryption
vary by country, and may apply even to discs you own. Please respect copyright.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
