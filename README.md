# DOGGCAST — the network, on film

A channel of films published as **verifiable casts** on the
[DOGG global tick network](https://github.com/kody-w/dogg): every video is
content-addressed (its SHA-256 minted into the `casts/` chain, keyed to the global tick
it was published under) and plays beside the LIVE data it describes.

Watch: the Pages player (video + the network, right now, side by side).
Verify: `python3 tools/verify_thread.py` — the cast chain verifies like every DOGG stream;
recompute any video's SHA-256 and match it against its cast frame.

**Now showing:** *The Machine* — decision-time verification, live: independent observers
agreeing, a forgery bouncing off the math, and the public network that proves the whole
approach around the clock. The inspection room for RapterBox Attest
([who it's for — and not for](https://rapterbox.com/invite)).

Film size note: GitHub caps single files at 100MB — a cast larger than ~95MB must be
split into parts (part frames on the same cast chain) or hosted via Releases.
