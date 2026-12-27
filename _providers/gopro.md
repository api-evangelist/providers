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
- group: agent
  href: https://artifacts.apis.io/gopro/well-known/gopro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gopro-well-known.yml
- group: other
  href: https://artifacts.apis.io/gopro/hosts/gopro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gopro-hosts.yml
- group: other
  href: https://artifacts.apis.io/gopro/vendors/gopro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gopro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gopro.com/en/us/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://gopro.com/help/ContactUs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gopro.com/en/us/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gopro.com/en/us/news
- group: auth
  href: https://artifacts.apis.io/gopro/security/gopro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gopro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gopro.com
coverage:
  checked: '2026-12-02'
  detail: GoPro website provides no public machine‑readable API specifications despite having a developer portal.
  evidence:
  - status: 200
    url: https://gopro.com/en/us/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GoPro, Inc. designs and manufactures versatile cameras, accessories, and software for capturing immersive, high‑definition video and photos. The company’s products, such as the HERO series, MAX, and Quik app, enable creators, athletes, and everyday users to record, edit, and share experiences across platforms. GoPro also offers a subscription service, cloud storage, and a developer ecosystem for integrating its media capabilities into third‑party applications.
image: https://static.gopro.com/assets/blta2b8522e5372af40/blt4c34e06cd0a1c3a4/69d539bd470337a479840b16/01-mission-1-pro-gallery---md.png
layout: provider
modified: '2026-12-02'
name: GoPro
nav: Providers
network: true
overview: 'GoPro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Camera, Accessories, Subscription, Video Editing, and Webcam.


  GoPro''s developer surface includes support and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gopro/gopro-2026-12-08T212933.png
security:
- kind: domain-security
  name: GoPro Domain Security
  slug: gopro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gopro
tags:
- Camera
- Accessories
- Subscription
- Video Editing
- Webcam
website: https://gopro.com
---
