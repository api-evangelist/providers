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
  href: https://artifacts.apis.io/tvision/hosts/tvision-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tvision-hosts.yml
- group: other
  href: https://artifacts.apis.io/tvision/vendors/tvision-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tvision-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.tvisioninsights.com/newsroom
- group: auth
  href: https://artifacts.apis.io/tvision/security/tvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tvisioninsights.com
- group: company
  title: ''
  type: Blog
  url: https://www.tvisioninsights.com/resources/tag/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tvisioninsights.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.tvisioninsights.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tvisioninsights.com/tvision-privacy-policy-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TVisionInsights
created: '2026-12-24'
description: TVision measures how people really watch linear TV and connected TV using computer-vision technology on a nationally representative opt-in panel, turning privacy-safe second-by-second observations of viewer presence and attention into person-level data on who is engaging with content and ads. Marketers, networks, streaming apps, data partners and TV currency and measurement platforms use its SaaS reporting, calibration data and panel feeds to plan, measure and optimize linear and CTV campaigns.
image: https://www.tvisioninsights.com/hubfs/TVision_chevrons_color_rgb-1.png
layout: provider
modified: '2026-12-25'
name: TVision
nav: Providers
network: true
overview: 'TVision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include TV Measurement, Media Analytics, Attention Measurement, CTV, and Streaming.


  TVision''s developer surface includes engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TVision Domain Security
  slug: tvision-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tvision
tags:
- TV Measurement
- Media Analytics
- Attention Measurement
- CTV
- Streaming
- Advertising
- Audience Data
- Panel Research
website: https://tvisioninsights.com
---
