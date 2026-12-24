# dvd2chd

Convert a DVD to an unencrypted [CHD](https://docs.mamedev.org/tools/chdman.html)
image with one command. It works with DVD-Video movies, Nuon games and
Nuon-enhanced movies.

`dvd2chd` copies the disc sector for sector, decrypting CSS-encrypted video with
`libdvdcss` on the way. It checks that no scrambled video remains, then creates
the CHD with MAME's `chdman` and verifies it. Menus, extra content and the
original disc layout are kept, and nothing is re-encoded.

## Status

This is beta software. So far it has been tested with:

- a real Nuon game, from an ISO image: the CHD was byte-for-byte identical to
  one made with `chdman` alone
- a synthetic CSS-encrypted disc image with two title keys: the decrypted copy
  was identical to the unencrypted original

It has **not** yet been tested with a physical DVD drive or a commercial
encrypted disc. Reports are welcome, but please don't attach disc images.

## Install on Fedora

`libdvdcss` is not in Fedora's repositories. It is in RPM Fusion's "tainted"
repository:

```bash
sudo dnf install https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm
sudo dnf install rpmfusion-free-release-tainted
```

Then build and install the package:

```bash
sudo dnf install rpm-build
./build.sh
sudo dnf install ./rpms/dvd2chd-*.noarch.rpm
```

## Run without installing

`./dvd2chd` also works from the source directory. It needs Bash, Python 3,
util-linux, `libdvdcss`, `genisoimage`, `isoinfo`, and a `chdman` that has the
`createdvd` command.

## Use

```bash
dvd2chd -o ~/chd                             # the disc in /dev/sr0
dvd2chd -i /dev/sr1 -o ~/chd -w /scratch -k  # another drive; keep the ISO too
dvd2chd -i game.iso -n My_Game -o ~/chd      # an existing ISO image
```

| Option | Meaning |
|---|---|
| `-i`, `--input=PATH` | DVD drive, ISO image, or directory containing `VIDEO_TS` (default: `/dev/sr0`) |
| `-o`, `--output=DIR` | Directory for the finished files (default: current directory) |
| `-w`, `--workdir=DIR` | Directory for temporary files (default: output directory) |
| `-n`, `--name=NAME` | Base name of the output (default: disc label) |
| `-k`, `--keep-iso` | Also keep the decrypted ISO image |
| `-e`, `--errors=MODE` | On read errors: `abort`, `skip-block` or `skip-blocks` (default: `abort`) |
| `-s`, `--hunk-size=BYTES` | CHD hunk size |
| `-c`, `--compression=LIST` | CHD compression codecs |
| `-f`, `--force` | Overwrite existing output files |

See `man dvd2chd` for details and troubleshooting.

## Legal

This project contains no decryption code or keys; decryption is done by
`libdvdcss`, which is installed separately. Laws on circumventing DVD encryption
vary by country, and may apply even to discs you own. Please respect copyright.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
