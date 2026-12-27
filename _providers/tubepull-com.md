---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Video Download API allowing developers to retrieve video files via a simple endpoint.
  name: TubePull API
  slug: tubepull-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tubepull-com/plans/tubepull-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tubepull-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tubepull-com/authentication/tubepull-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tubepull-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tubepull-com/llms/tubepull-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tubepull-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tubepull-com/well-known/tubepull-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tubepull-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tubepull-com/hosts/tubepull-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tubepull-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tubepull-com/vendors/tubepull-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tubepull-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tubepull.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tubepull.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tubepull.com/pricing
- group: start
  title: ''
  type: Login
  url: https://tubepull.com/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://tubepull.com/developers/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tubepull.com/developers
- group: company
  title: ''
  type: Blog
  url: https://tubepull.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://tubepull.com/setup-mcp
- group: auth
  href: https://artifacts.apis.io/tubepull-com/security/tubepull-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tubepull-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tubepull.com/
coverage:
  checked: '2026-11-27'
  detail: Developer portal pages are rendered via JavaScript and block automated fetching of machine-readable specs.
  evidence:
  - status: 200
    url: https://tubepull.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: TubePull provides a web‑based service that lets users download and archive videos and audio from more than ten platforms, including YouTube, TikTok, Instagram, SoundCloud, Twitch and others. It offers free downloads limited to 1080p and three per day, with a paid Pro plan ($4.99 /mo) that removes limits, adds 2K/4K resolution, batch downloading and longer video support. The tool is aimed at creators, students, archivists, educators, researchers and podcasters who need to save their own uploads or content they are legally allowed to download.
image: https://tubepull.com/assets/social/og-image.jpg?v=6a3fdc3a
layout: provider
modified: '2026-11-27'
name: TubePull
nav: Providers
network: true
overview: 'TubePull is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Download, Browser Tool, Pro Subscription, GIF Generator, and Audio Extraction.


  TubePull''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 11 more developer resources.'
plans:
- name: TubePull Plans Pricing
  plan_count: 3
  slug: tubepull-com-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    mcp: derived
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
security:
- kind: authentication
  name: TubePull Authentication
  slug: tubepull-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TubePull Domain Security
  slug: tubepull-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tubepull-com
tags:
- Video Download
- Browser Tool
- Pro Subscription
- GIF Generator
- Audio Extraction
website: https://tubepull.com/
---
