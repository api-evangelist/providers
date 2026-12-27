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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.hubblehq.com/feed/
- group: company
  title: ''
  type: Website
  url: https://hubblehq.com
- group: company
  title: ''
  type: Blog
  url: https://hubblehq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.hubblehq.com/en-us/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hubblehq.com/en-us/customer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resources.yardi.com/legal/hubble/privacy-statement/
- group: start
  title: ''
  type: Login
  url: https://hubblehq.com/en-us/login
- group: auth
  title: ''
  type: Security
  url: https://hubblehq.com/security
- group: agent
  href: https://artifacts.apis.io/hubble/well-known/hubble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hubble-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hubble/well-known/hubble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hubble-security.txt
- group: auth
  href: https://artifacts.apis.io/hubble/security/hubble-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hubble-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hubble/security/hubble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubble-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hubble/privacy/hubble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubble-privacy-policy.yml
created: '2026-07-17'
description: Hubble (hubblehq.com) is the UK's largest flexible-workspace marketplace, connecting businesses with private offices, coworking desks, day offices, meeting rooms, and on-demand workspace across thousands of buildings in the UK and beyond. Founded in 2014 by Tushar Agarwal and Tom Watson, the platform lets companies configure, deliver, and manage all their space in one place on flexible one-to-24-plus-month terms, and was acquired by Yardi in January 2025. Hubble runs a consumer-facing web platform and internal backend API rather than a published public developer API; this API Evangelist profile tracks its public web, security, and discovery surface.
image: https://images.hubblehq.com/_/h:630/w:1200/plain/s3://hubblehq/site/homepage/hero-2019-10-24.jpg
layout: provider
modified: '2026-10-06'
name: Hubble
nav: Providers
network: true
overview: 'Hubble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workspace, Real Estate, Marketplace, and Co-Working.


  Hubble''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hubble/hubble-2026-07-25T221608.png
security:
- kind: domain-security
  name: Hubble Domain Security
  slug: hubble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hubble Vulnerability Disclosure
  slug: hubble-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hubble
tags:
- Company
- Workspace
- Real Estate
- Marketplace
- Co-Working
- Flexible Office
- PropTech
website: https://hubblehq.com
---
