# Development

How to build Tasteprint, test it and make a release. [architecture.md](architecture.md) explains how the parts fit together.

## Build

You need [Blood](https://github.com/anomalyco/blood) 0.0.22 in `~/.blood/bin`.

```sh
./build.sh
cp -R build/Tasteprint.app /Applications/
```

If Tasteprint is already installed, quit it and remove the old copy before you copy the new one:

```sh
rm -rf /Applications/Tasteprint.app
```

Your library is kept elsewhere, so this does not touch your saves.

## Test

```sh
blood test library && blood test capture && blood test reader && blood test mac && blood test tasteprint
```

### Pictures of every screen

```sh
TASTEPRINT_GALLERY=<folder for the pictures> TASTEPRINT_HOME=<copy of a library> \
  blood test tasteprint --release -k render
```

The library needs at least three saves. Use a copy, not your own library.

The tests that draw made-up saves also need pictures in `design/`. Those are not in the repository, because they are other people's
work.

## Release

1. Raise `CFBundleShortVersionString` and `CFBundleVersion` in `app/Info.plist`.
2. Raise the version in `tasteprint/server.blood`.
3. Say what is new in `release/notes.md`.
4. Make the files, which go in `build/release`:

   ```sh
   OWNER=diip3sh ./release.sh
   ```

5. Check them, then put them online:

   ```sh
   OWNER=diip3sh ./release.sh publish
   ```

The Homebrew cask and the page people see there are in `release/`.
