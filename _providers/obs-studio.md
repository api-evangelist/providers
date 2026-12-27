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
- group: other
  href: https://artifacts.apis.io/obs-studio/vendors/obs-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obs-studio-vendors.yml
- group: other
  href: https://artifacts.apis.io/obs-studio/hosts/obs-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obs-studio-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obsproject.com/forum/help/terms/
- group: operate
  title: ''
  type: Support
  url: https://obsproject.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obsproject.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://obsproject.com/forum/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://obsproject.com/forum/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://obsproject.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.obsproject.com/
- group: auth
  href: https://artifacts.apis.io/obs-studio/security/obs-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obs-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obsproject.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://obsproject.com/mcp
  - status: 403
    url: https://cdn-fastly.obsproject.com/mcp
  - status: 200
    url: https://obsproject.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: OBS (Open Broadcaster Software) is free and open source software for video recording and live streaming. It supports streaming to platforms like Twitch and YouTube, and offers high‑quality H264/AAC encoding for recordings. OBS Studio provides a flexible, plugin‑based architecture for creators to customize their broadcasting workflow.
layout: provider
modified: '2026-11-16'
name: OBS Studio
nav: Providers
network: true
overview: 'OBS Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Recording, Live Streaming, and Open-source software.


  OBS Studio''s developer surface includes support, changelog, engineering blog, documentation, and 7 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 14.3
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OBS Studio Domain Security
  slug: obs-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: obs-studio
tags:
- Video Recording
- Live Streaming
- Open-source software
website: https://obsproject.com/
---
