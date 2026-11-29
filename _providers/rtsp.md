---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
api_count: 2
apis:
- description: The Real-Time Streaming Protocol (RTSP) is a stateful protocol defined in RFC 2326 (1.0) and RFC 7826 (2.0). It defines methods including OPTIONS, DESCRIBE, SETUP, PLAY, PAUSE, RECORD, ANNOUNCE, GET_P
  name: RTSP Protocol
  slug: rtsp-protocol
- description: Common open-source RTSP server and client implementations used in production. MediaMTX (formerly rtsp-simple-server) is a ready-to-use media server supporting RTSP/RTMP/WebRTC with an HTTP API for man
  name: RTSP Implementations
  slug: rtsp-implementations
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/rtsp/plans/rtsp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rtsp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rtsp/rate-limits/rtsp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rtsp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rtsp/finops/rtsp-finops.yml
  title: ''
  type: FinOps
  url: finops/rtsp-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.ietf.org/
- group: auth
  href: https://artifacts.apis.io/rtsp/security/rtsp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rtsp-domain-security.yml
- group: docs
  title: ''
  type: Specification
  url: https://datatracker.ietf.org/doc/html/rfc7826
- group: docs
  title: ''
  type: Specification
  url: https://datatracker.ietf.org/doc/html/rfc2326
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Real-Time_Streaming_Protocol
created: '2025-01-01'
description: Real-Time Streaming Protocol (RTSP) is an application-level network protocol designed for controlling streaming media servers. Defined by IETF RFC 2326 (RTSP 1.0) and RFC 7826 (RTSP 2.0), it acts as a network remote control for multimedia servers, enabling on-demand delivery of real-time audio and video data. RTSP controls sessions between endpoints but relies on RTP (Real-time Transport Protocol) for actual media transport. It is widely used in IP cameras, DVR systems, media servers, and live streaming platforms.
finops:
- has_sources: false
  method: generated
  name: RTSP Finops
  primary_unit: request
  service_category: API
  slug: rtsp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rtsp.png
json_schemas:
- name: RTSP Session
  property_count: 8
  slug: rtsp-session
json_structures:
- name: RTSP Session Structure
  property_count: 0
  slug: rtsp-session-structure
jsonld:
- class_count: 3
  name: Rtsp Context
  property_count: 8
  slug: rtsp-context
layout: provider
modified: '2026-05-02'
name: RTSP
nav: Providers
network: true
overview: 'RTSP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Video, Media, Protocol, and Real-Time.


  The RTSP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: RTSP Plans Pricing
  plan_count: 3
  slug: rtsp-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: RTSP Rate Limits
  slug: rtsp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RTSP — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rtsp-jsonschema-spectral-rules
screenshot: https://apis.io/screenshots/rtsp/rtsp-2026-06-20T193241.png
security:
- kind: domain-security
  name: RTSP Domain Security
  slug: rtsp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rtsp
tags:
- Streaming
- Video
- Media
- Protocol
- Real-Time
website: https://www.ietf.org/
---
