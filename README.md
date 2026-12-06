# Netron
An open source cyber security tool that ....


## Building

```bash
./Packaging/buildexe.sh        # -> dist/Netron (single-file executable)
./Packaging/buildappimage.sh   # -> dist/Netron-x86_64.AppImage
```

`Packaging/buildexe.sh` needs Python with a working `tkinter` (the GUI uses it) and
creates its own `.venv-build/`. `Packaging/buildappimage.sh` runs `Packaging/buildexe.sh` first if
the executable is missing, and downloads `appimagetool` into
`~/.cache/netron-appimage-tool/` on first use. Release artifacts live outside
the repo, in `~/Netron-Build-V1/`.

A real Windows `.exe` cannot be cross-compiled: run `buildexe.sh` on Windows
(or a `windows-latest` GitHub Actions job) to get `dist\Netron.exe`.
