# Contributing a port

Welcome. AI-assisted ports are welcome here, as long as the AI help is disclosed
and a human takes responsibility for the work. The full rules are in
[`org-policy`](https://github.com/SmechMobile-Coalition/org-policy); this page
is the short version for submitting.

## How to submit

1. Fork this repository.
2. Create a branch from `submissions`.
3. Add your package under `packages/<name>/` (see "What to include").
4. Open a pull request **against the `submissions` branch**.

New work enters through `submissions`. A port moves to `maintained` when someone
commits to maintaining it.

## Commit rules

```
Assisted-by: <tool and model>          # only if AI helped
Signed-off-by: Your Name <you@example.com>
```

- Use `git commit -s` to add the sign-off. It confirms you have the right to
  submit the work under its license
  ([Developer Certificate of Origin](https://developercertificate.org/)).
- The person who signs off is responsible for the change. An AI tool never
  signs off.
- Use `Co-authored-by:` only for human co-authors.

## What to include

- The device and SoC, and the kernel version the port targets.
- A short status: what works, what doesn't, and what is **untested**. Do not
  claim something works unless you ran it on the device.
- Where the code came from (your own work, or an upstream project and commit),
  and the license of each part. Keep original authors and license headers.
- The result of `rpmlint` on the spec and built packages, and a clean `mock`
  build for Fedora Rawhide.

## What not to include

- Secrets, keys or personal data.
- Proprietary firmware or binary blobs you do not have the right to
  redistribute. Say where users can get them instead.
- Code with no clear license.

## Licensing

New original work is **GPL-3.0-or-later**
(`SPDX-License-Identifier: GPL-3.0-or-later`). Work that derives from upstream
keeps the upstream license: Linux kernel files stay GPL-2.0-only, and spec files
derived from Fedora's keep their license (MIT by default).

## Sending things upstream

Do not send an AI-assisted patch to a project that does not accept AI-assisted
contributions, and do not send someone else's work upstream without their
agreement.
