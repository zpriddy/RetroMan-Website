---
title: "Redesign Time"
date: 2022-02-04 12:00:00 -0800
description: "FadeCandy is gone, so RetroMan gets a new controller, 12 V pixels and redundant data lines."
tags: [Build, RetroMan]
image: /assets/images/posts/redesign-time/screen-shot-2022-03-29-at-11-14-34-am.jpg
image_alt: ""
redirect_from:
  - /blog/qai04owi6wdv0j39fzni2pyw896amf
---

A lot has changed since the last post, so we took a step back and decided it was time for a bit of a redesign.

- **New controller:** the creator of the FadeCandy has stopped supporting it, and the boards can't be ordered anymore. We are moving to Teensy boards with the OctoWS2811 library. That also removes the need to build 60-LED segments, which should speed the build up a lot.
- **12 V pixels:** we switched from 5 V to 12 V NeoPixels, so solar charging and battery packs are an option later.
- **Redundant data:** we moved to an upgraded NeoPixel strip with a backup data line, so a single failure doesn't mean a repair on playa. It just needs to keep running until we get home.

All of this means some research and development time before the build picks back up.
