---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
api_count: 0
artifact_total: 0
common:
- group: auth
  href: https://artifacts.apis.io/http-2/well-known/http-2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/http-2-security.txt
- group: agent
  href: https://artifacts.apis.io/http-2/well-known/http-2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/http-2-well-known.yml
- group: other
  href: https://artifacts.apis.io/http-2/hosts/http-2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/http-2-hosts.yml
- group: other
  href: https://artifacts.apis.io/http-2/vendors/http-2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/http-2-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/http2
- group: docs
  title: ''
  type: Reference
  url: https://httpwg.org/specs/rfc7540.html
- group: company
  title: ''
  type: Website
  url: https://http2.github.io/
- group: docs
  title: ''
  type: HPACK Specification
  url: https://httpwg.org/specs/rfc7541.html
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/HTTP/2
coverage:
  checked: '2026-12-19'
  detail: No machine-readable API specification found on httpwg.org despite accessible documentation.
  evidence:
  - status: 200
    url: https://httpwg.org
  reason: no-machine-readable-spec
  state: unreadable
created: '2025'
description: HTTP/2 is the second major version of the Hypertext Transfer Protocol, defined by the IETF in RFC 7540 and standardized in 2015. It optimizes use of network resources and reduces perceived latency by introducing a binary framing layer over a single TCP connection, with full request and response multiplexing across independent bidirectional streams. HTTP/2 uses HPACK header compression to eliminate redundant header data, credit-based flow control via WINDOW_UPDATE frames, stream prioritization through dependencies and weights, and server push via PUSH_PROMISE frames to proactively deliver anticipated resources. Core frame types include DATA, HEADERS, PRIORITY, RST_STREAM, SETTINGS, PUSH_PROMISE, PING, and GOAWAY, with the protocol preserving the existing HTTP semantics of methods, status codes, and headers while transforming how they are transported on the wire.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/http-2.png
layout: provider
modified: '2026-04-28'
name: HTTP/2
nav: Providers
network: true
overview: HTTP/2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Binary Framing, HPACK, HTTP, HTTP/2, and IETF.
random_paper: 23
screenshot: https://apis.io/screenshots/http-2/http-2-2026-06-20T182904.png
slug: http-2
tags:
- Binary Framing
- HPACK
- HTTP
- HTTP/2
- IETF
- Multiplexing
- Networking
- Performance
- Protocol
- RFC 7540
- Server Push
website: https://http2.github.io/
---
