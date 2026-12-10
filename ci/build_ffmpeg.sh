#!/usr/bin/env bash
set -euo pipefail
# LGPL-only standalone FFmpeg, built from authenticated upstream source.
V=7.1.6
ROOT="$PWD"
NDK="${ANDROID_HOME:?}/ndk/28.2.13676358"
sdkmanager 'ndk;28.2.13676358'
BIN="$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cd "$T"; export GNUPGHOME="$T/gpg"; mkdir -m 700 "$GNUPGHOME"
for f in "ffmpeg-$V.tar.xz" "ffmpeg-$V.tar.xz.asc"; do curl --fail --silent --show-error --location --retry 2 "https://ffmpeg.org/releases/$f" -o "$f"; done
curl --fail --silent --show-error --location https://ffmpeg.org/ffmpeg-devel.asc -o key.asc
gpg --batch --import key.asc
gpg --batch --status-fd 1 --verify "ffmpeg-$V.tar.xz.asc" "ffmpeg-$V.tar.xz" > sig.txt
grep -q '^\[GNUPG:\] VALIDSIG FCF986EA15E6E293A5644F10B4322F04D67658D8 ' sig.txt
tar xf "ffmpeg-$V.tar.xz"
mkdir -p "$ROOT/app/src/main/assets/third-party"
cp "ffmpeg-$V/COPYING.LGPLv2.1" "$ROOT/app/src/main/assets/third-party/FFmpeg-LGPL-2.1.txt"
printf 'FFmpeg %s, LGPL-2.1-or-later, upstream source https://ffmpeg.org/releases/ffmpeg-%s.tar.xz\nBuild recipe: ci/build_ffmpeg.sh in TECHWADH source; no GPL/nonfree/external codecs.\n' "$V" "$V" > "$ROOT/app/src/main/assets/third-party/FFmpeg-NOTICE.txt"
for abi in arm64-v8a x86_64; do
  case "$abi" in arm64-v8a) arch=aarch64; target=aarch64-linux-android;; x86_64) arch=x86_64; target=x86_64-linux-android;; esac
  mkdir "build-$abi"; cd "build-$abi"
  "../ffmpeg-$V/configure" --target-os=android --arch="$arch" --enable-cross-compile --cc="$BIN/${target}24-clang" --cxx="$BIN/${target}24-clang++" --ar="$BIN/llvm-ar" --nm="$BIN/llvm-nm" --ranlib="$BIN/llvm-ranlib" --strip="$BIN/llvm-strip" --disable-autodetect --disable-network --disable-gpl --disable-nonfree --disable-doc --disable-debug --disable-ffplay --disable-ffprobe --disable-avdevice --disable-postproc --disable-asm --disable-shared --enable-static --enable-pic --extra-cflags=-fPIE --extra-ldflags='-pie -Wl,-z,max-page-size=16384' --disable-everything --enable-ffmpeg --enable-protocol=file,pipe --enable-demuxer=mov,matroska --enable-decoder=h264,hevc,mpeg4,vp8,vp9,av1,aac,opus,vorbis,mp3,pcm_s16le --enable-parser=h264,hevc,mpeg4video,vp8,vp9,av1,aac,mpegaudio,opus --enable-encoder=mpeg4,aac,mjpeg --enable-muxer=mp4,ipod,image2 --enable-filter=scale,format,aformat,aresample,trim,atrim,setpts,asetpts,anull,null,buffer,buffersink,abuffer,abuffersink
  make -j"$(nproc)" ffmpeg
  mkdir -p "$ROOT/app/src/main/jniLibs/$abi"
  install -m 755 ffmpeg "$ROOT/app/src/main/jniLibs/$abi/libtwffmpeg.so"
  "$BIN/llvm-readelf" -h "$ROOT/app/src/main/jniLibs/$abi/libtwffmpeg.so" | grep -E 'Type:.*DYN'
  cd "$T"
done
