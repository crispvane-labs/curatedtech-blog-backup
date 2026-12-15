---
title: "SpoolVane: Zero-Disk Cloud-to-Cloud Video Relay from Google Photos to YouTube Studio"
published: "2026-12-14T13:32:21.118+11:00"
updated: "2026-12-14T13:32:21.118+11:00"
url: "https://www.curatedtech.au/2026/12/spoolvane-zero-disk-cloud-to-cloud.html"
labels: ["AI Workflows", "Developer Tools", "Google Ecosystem", "Software Engineering", "Video Creation", "YouTube"]
---
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color: #1f2937;">
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">Transferring videos from Google Photos into YouTube Studio normally requires downloading every clip to your computer and re-uploading it through a browser. SpoolVane removes that local storage bottleneck by streaming user-selected videos directly from Google Photos to YouTube Studio as private drafts.</p>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">SpoolVane is an open-source Antigravity plugin, Model Context Protocol (MCP) server, and stateless Google Cloud Run streaming relay. The full source code, documentation, container configuration, and offline test suite are publicly available on GitHub at <a href="https://github.com/crispvane-labs/spoolvane" target="_blank" rel="noopener noreferrer" style="color: #0284c7; text-decoration: underline;">https://github.com/crispvane-labs/spoolvane</a>.</p>

<hr style="border: 0; width: 100%; height: 2px; background-color: #94a3b8; margin: 28px 0;">

<h2 style="font-size: clamp(19px, 1.05rem + 0.45vw, 22px); line-height: 1.38; font-weight: 700; color: #0f172a; margin: 24px 0 12px 0;">Cloud-to-Cloud Zero-Disk Architecture</h2>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">Instead of requesting broad read access to an entire photo library, SpoolVane uses the official Google Photos Picker API v1. You open a short-lived picker link, check only the specific videos you want to move, and confirm your selection.</p>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">Once selected items report a READY processing status, the local MCP server sends a compact JSON control request to your private Google Cloud Run service. Cloud Run streams each video in bounded 4 MiB chunks directly from Google Photos into YouTube Data API v3 resumable uploads inside Google's cloud network, wiping every RAM buffer immediately after transmission.</p>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">If you prefer not to deploy a Cloud Run container, SpoolVane also includes a local_ram mode. That fallback runs the exact same 4 MiB chunked streaming pipe directly through local memory without saving any video file to disk.</p>

<hr style="border: 0; width: 100%; height: 2px; background-color: #94a3b8; margin: 28px 0;">

<h2 style="font-size: clamp(19px, 1.05rem + 0.45vw, 22px); line-height: 1.38; font-weight: 700; color: #0f172a; margin: 24px 0 12px 0;">Eight Built-In MCP Tools and Interactive CLI</h2>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">The local stdio MCP server runs on the Python 3.9+ standard library with zero third-party runtime dependencies. Every workflow capability is exposed both as a structured MCP tool for AI agents and as a subcommand in spoolvane-cli:</p>
<ul style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 22px; padding: 0;">
  <li style="margin-bottom: 10px;">doctor_check: Verifies Python runtime readiness, gcloud CLI availability, 0700/0600 credential permissions, OAuth scopes, and relay configuration without exposing secrets.</li>
  <li style="margin-bottom: 10px;">create_picker_session: Generates a 30-minute Google Photos Picker session URL (with an optional /autoclose variant) for selective video picking.</li>
  <li style="margin-bottom: 10px;">list_picked_videos: Inspects picked VIDEO metadata, resolution, and READY processing status while skipping non-video photos and keeping raw download URLs out of chat logs.</li>
  <li style="margin-bottom: 10px;">delete_picker_session: Cleanly invalidates and deletes a finished Picker session on Google servers.</li>
  <li style="margin-bottom: 10px;">preview_youtube_metadata: Validates titles (up to 100 characters), descriptions (up to 5,000 UTF-8 bytes), 0:00 video chapters, numeric category IDs, tags, and private visibility offline.</li>
  <li style="margin-bottom: 10px;">transfer_videos_to_youtube: Streams 1 to 50 picked videos (one video per YouTube upload) as private drafts, supports dry-run pre-flight checks, and returns each YouTube Studio edit URL.</li>
  <li style="margin-bottom: 10px;">preview_thumbnail_png: Renders a 1280x720 24-bit RGB zero-EXIF PNG thumbnail in memory and reports exact dimensions, wrapped headline lines, and byte size without writing to disk.</li>
  <li style="margin-bottom: 10px;">set_youtube_thumbnail: Uploads a cloud-rendered 1280x720 PNG or strips EXIF and text metadata chunks from a custom PNG or JPEG (under 2 MiB) before calling YouTube thumbnails.set.</li>
</ul>

<hr style="border: 0; width: 100%; height: 2px; background-color: #94a3b8; margin: 28px 0;">

<h2 style="font-size: clamp(19px, 1.05rem + 0.45vw, 22px); line-height: 1.38; font-weight: 700; color: #0f172a; margin: 24px 0 12px 0;">Resumable Streaming, Video Chapters, and Custom Thumbnails</h2>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">Google's YouTube resumable upload protocol requires intermediate chunks to align on 256 KiB boundaries. SpoolVane buffers exact 4 MiB chunks with a one-byte end-of-file lookahead, so streams with unknown upstream Content-Length finalize cleanly even when a video's size lands on an exact chunk boundary.</p>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">Metadata preparation enforces strictly increasing timestamps starting at 0:00 for video chapters and flags whether a clip qualifies for interactive scrub-bar chapters or clickable description jump links. For visuals, the built-in pure-Python renderer creates clean 1280x720 no-alpha PNG thumbnails across four high-contrast themes directly inside Cloud Run RAM.</p>

<hr style="border: 0; width: 100%; height: 2px; background-color: #94a3b8; margin: 28px 0;">

<h2 style="font-size: clamp(19px, 1.05rem + 0.45vw, 22px); line-height: 1.38; font-weight: 700; color: #0f172a; margin: 24px 0 12px 0;">Security Guardrails and Private-Only Publishing</h2>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">SpoolVane is built with strict privacy and least-privilege controls throughout the transfer pipeline. Every YouTube upload is hard-locked to private visibility so a human creator always reviews the video inside YouTube Studio before publishing.</p>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">The Cloud Run container runs rootless under UID 65532 with unauthenticated access disabled. It separates Cloud Run IAM OIDC tokens from Google Photos and YouTube OAuth tokens, enforces HTTPS host and CDN redirect allowlists pinned to googleusercontent.com, and stores local OAuth 2.0 PKCE credentials outside Git with owner-only 0600 permissions.</p>

<hr style="border: 0; width: 100%; height: 2px; background-color: #94a3b8; margin: 28px 0;">

<h2 style="font-size: clamp(19px, 1.05rem + 0.45vw, 22px); line-height: 1.38; font-weight: 700; color: #0f172a; margin: 24px 0 12px 0;">Explore the Open-Source Codebase</h2>
<p style="font-size: clamp(16px, 0.95rem + 0.35vw, 18.5px); line-height: 1.75; font-weight: 400; color: #1f2937; margin: 0 0 18px 0;">SpoolVane is released under the MIT License with a CycloneDX Software Bill of Materials, security policy, privacy documentation, and 24 offline unit and MCP integration tests. Browse the full repository, Dockerfile, and setup guide on GitHub at <a href="https://github.com/crispvane-labs/spoolvane" target="_blank" rel="noopener noreferrer" style="color: #0284c7; text-decoration: underline;">https://github.com/crispvane-labs/spoolvane</a>.</p>
<p style="font-size: clamp(13.5px, 0.8rem + 0.15vw, 15px); line-height: 1.5; font-weight: 400; color: #475569; margin: 18px 0 0 0;">Independent open-source software notice: SpoolVane is an independent project and is not affiliated with, sponsored by, or endorsed by Alphabet Inc., Google LLC, or YouTube.</p>
</div>
