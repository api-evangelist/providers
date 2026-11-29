---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Partner-only API access for shipping, payment, and integration partners. Not self-serve; access granted under partnership agreements.
  name: Mercari Partner API
  slug: partner-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/mercari/security/mercari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercari-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mercari
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mercari-inc-
- group: company
  title: ''
  type: Website
  url: https://www.mercari.com/
- group: other
  title: ''
  type: Developer
  url: https://about.mercari.com/en/business/
- group: commercial
  href: https://artifacts.apis.io/mercari/plans/mercari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mercari-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mercari/rate-limits/mercari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mercari-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mercari/finops/mercari-finops.yml
  title: ''
  type: FinOps
  url: finops/mercari-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://about.mercari.com/en/press/news/
created: '2026-05-08'
description: Mercari is a peer-to-peer marketplace for new and used goods, operating in Japan and the United States. Mercari does not maintain a public developer API; integration is restricted to approved partners (e.g., shipping carriers, payment partners) under direct agreements.
finops:
- has_sources: true
  method: generated
  name: Mercari Finops
  primary_unit: ''
  service_category: Marketplace
  slug: mercari-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercari.png
layout: provider
modified: '2026-09-16'
name: Mercari
nav: Providers
network: true
overview: 'Mercari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Resale, P2P, E-Commerce, and Peer-to-Peer.


  Mercari''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Mercari Plans Pricing
  plan_count: 1
  slug: mercari-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Mercari Rate Limits
  slug: mercari-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mercari/mercari-2026-06-20T185213.png
security:
- kind: domain-security
  name: Mercari Domain Security
  slug: mercari-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mercari
tags:
- Marketplace
- Resale
- P2P
- E-Commerce
- Peer-to-Peer
website: https://www.mercari.com/
---
