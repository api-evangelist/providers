---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/daze/security/daze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daze.chat/
- group: operate
  title: Discord Community
  type: Support
  url: https://discord.com/invite/Z4dWvVARxh
- group: other
  title: Daze on the App Store
  type: iOSApp
  url: https://apps.apple.com/us/app/daze-freeform-chat/id6497405419
- group: other
  title: Daze on Google Play
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.marblemedia.dazechat
created: '2026-07-17'
description: Daze is a mobile "freeform chat" application for iOS and Android, published by Marble Media (Android package com.marblemedia.dazechat, iOS App Store id 6497405419). It is a consumer social messaging product with an active Discord community and is venture-backed by a16z, Kindred Ventures, and Menlo Ventures. As of this enrichment pass, Daze exposes no public API, developer portal, SDKs, documentation, or machine-readable discovery surface (all /.well-known/ and /llms.txt probes returned 404); it is a consumer app rather than an API provider. This profile is maintained in the API Evangelist network as a portfolio-lead company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/daze.png
layout: provider
modified: '2026-07-18'
name: Daze
nav: Providers
network: true
overview: 'Daze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chat, Messaging, Social, and Mobile.


  Daze''s developer surface includes support and 4 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.99
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daze/daze-2026-07-25T211447.png
security:
- kind: domain-security
  name: Daze Domain Security
  slug: daze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daze
tags:
- Company
- Chat
- Messaging
- Social
- Mobile
- Consumer
website: https://daze.chat/
---
