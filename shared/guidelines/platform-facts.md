# TikTok platform facts

The mechanics a skill may rely on, separated from the folklore it may not.
Platform interfaces change; when a fact here and the app disagree, the app
wins and this file gets fixed.

## Video

- The feed is full-screen vertical. Shoot and design for a phone held in
  one hand, sound possibly off, thumb already moving.
- The first frame is visible before any word is heard. It is part of the
  hook, not a loading screen.
- Interface elements cover the lower part of the frame (caption, handle,
  music line) and the right edge (like, comment, share buttons). Keep
  faces, products and hook text out of those zones.
- Videos can be grouped into playlists/series where the account has that
  feature, and a small number of videos can be pinned to the profile.
  Availability varies by account and region; check in the app.

## Captions and search

- The caption (description) is text a viewer can read and search can
  index. Words a viewer would type belong in the caption as plain
  language, not only inside hashtags.
- Hashtags are labels, not a strategy. A few specific ones describe the
  video; a wall of generic ones describes nothing.
- Spoken words, on-screen text and the caption are three separate texts.
  A skill writes each one on purpose; none is a copy of another.

## Sound

- A sound or song can be attached to a video, and viewers can tap through
  to other videos using it. Whether a sound is available, and whether it
  may be used commercially, depends on the account and the library it
  came from. Check before building a series on one sound.
- Original audio (your voice, your demonstration) is always available and
  never expires. Trend audio is borrowed reach with a decay date.

## Comments, duets and stitches

- Comments are part of the content surface: a pinned comment, a reply
  video, and the questions viewers ask all feed the next script.
- Duet and stitch let another account build on your video, and you on
  theirs, where the original creator has allowed it. Respect the setting;
  a disabled stitch is an answer, not an obstacle to route around.

## LIVE and Shop

- LIVE and TikTok Shop availability, eligibility and rules vary by
  region and account standing. This pack plans content for them; it does
  not state thresholds, because thresholds change and a wrong one in a
  skill becomes a wrong promise in a script.
- Anything sold must match `shared/brand-memory/products.md` exactly:
  price, stock, shipping, guarantee. If the fact is not written there,
  the script does not state it.

## What is not a fact

- Any claim about how the recommendation system weighs watch time,
  shares, saves, comments or follows. Nobody outside the platform knows
  the weights, and a skill that states them is inventing authority.
- Any "best time to post" table. Your own analytics, read by
  `tools/analytics.py`, outrank a stranger's table.
- Any benchmark engagement rate for your niche. There is no published
  one. Your rows compared to each other is the honest version.

## When a fact here is wrong

Fix this file, not the skill that quoted it. This file is the canonical
copy; a skill that disagrees with it is wrong.
