<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Packaging

Nobody packages this repository: it is a website, and its readers use a browser. So there is no recipe for a distribution, and none is missing.

| What | Where it is offered |
| :--- | :--- |
| The site | typography.beonux.com, once it is online |
| The site as one archive | In each release, to put on a server of your own |
| The fonts for a computer | On the Download page, as single files and as one ZIP |
| The fonts as a package of a system | From [beonux-fonts](https://github.com/beonux/beonux-fonts), which makes them |

## Your own copy

The archive has only files. Any web server can hand them out: unpack it and name the folder. Links begin at the root, so the site needs an address of its own and not a folder below another site. Pictures and films stay on cloudcdn.pro.

Servers other than Cloudflare do not read `_headers`. Set the headers in it yourself.

## Try a release without making one

```sh
scripts/release.sh beonux-typography source
scripts/release.sh beonux-typography site
scripts/release.sh beonux-typography sums
```

The files are then in `dist/`. Nothing is sent anywhere. The same commit gives the same archives.
