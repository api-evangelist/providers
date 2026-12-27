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
    event_surface_described: documented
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kresmion data and tools
  name: Kresmion API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kresmion-com/hosts/kresmion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kresmion-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://kresmion.com/settings/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kresmion.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://kresmion.com/support
- group: build
  title: ''
  type: SDKs
  url: https://kresmion.com/sdk/kresmion_mcp.py
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kresmion.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kresmion.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://kresmion.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://kresmion.com/auth/login
- group: other
  title: ''
  type: Leadership
  url: https://kresmion.com/research/TEAM
- group: company
  title: ''
  type: Blog
  url: https://blog.kresmion.com/
- group: docs
  title: ''
  type: APIReference
  url: https://kresmion.com/developers
- group: auth
  href: https://artifacts.apis.io/kresmion-com/security/kresmion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kresmion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kresmion.com/
created: '2026-11-14'
description: 'kresmion-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://kresmion.com/og/landing
layout: provider
modified: '2026-11-14'
name: kresmion-com
nav: Providers
network: true
overview: 'kresmion-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  kresmion-com''s developer surface includes support, pricing, engineering blog, API reference, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 42.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kresmion-com/kresmion-com-2026-12-08T223455.png
security:
- kind: domain-security
  name: kresmion-com Domain Security
  slug: kresmion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kresmion-com
tags:
- Company
website: https://kresmion.com/
---
