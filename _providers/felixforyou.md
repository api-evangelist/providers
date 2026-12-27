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
api_count: 1
apis:
- description: Felix is Canada’s first truly integrated healthcare platform offering on‑demand treatment for everyday health needs like weight loss, mental health, sexual health, and more.
  name: Felix API
  slug: felix-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/felixforyou/llms/felixforyou-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/felixforyou-llms.txt
- group: auth
  href: https://artifacts.apis.io/felixforyou/well-known/felixforyou-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/felixforyou-help-security.txt
- group: agent
  href: https://artifacts.apis.io/felixforyou/well-known/felixforyou-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/felixforyou-well-known.yml
- group: other
  href: https://artifacts.apis.io/felixforyou/hosts/felixforyou-hosts.yml
  title: ''
  type: Hosts
  url: hosts/felixforyou-hosts.yml
- group: other
  href: https://artifacts.apis.io/felixforyou/vendors/felixforyou-vendors.yml
  title: ''
  type: Vendors
  url: vendors/felixforyou-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.felixforyou.ca/terms-of-use/
- group: operate
  href: https://help.felixforyou.ca/en/
  title: ''
  type: Support
  url: https://help.felixforyou.ca/en/?_gl=1*xxythh*_gcl_aw*R0NMLjE3NjUyODk2NjIuMTIzNDU.*_gcl_au*MjAwMTY3MzExLjE3NjIxNzg5NDMuMzc0MTE4Mzk2LjE3Njg1ODI2MDcuMTc2ODU4MjYwNw..
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.felixforyou.ca/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.felixforyou.ca/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.felixforyou.ca/news/
- group: docs
  title: ''
  type: Documentation
  url: https://help.felixforyou.ca/
- group: auth
  href: https://artifacts.apis.io/felixforyou/security/felixforyou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/felixforyou-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.felixforyou.ca
created: '2026-12-02'
description: Felix Health is Canada’s first fully integrated digital‑first healthcare platform, offering on‑demand treatment for everyday health needs such as weight loss, mental health, sexual health and more. Founded in 2019, it provides end‑to‑end services from diagnosis to prescription, all accessible from home. The company serves over 1 million patients and has filled more than 1 million prescriptions, employing a team of medical and product professionals.
image: https://www.felixforyou.ca/wp-content/uploads/2026/10/Home.jpg
layout: provider
modified: '2026-12-02'
name: Felix Health
nav: Providers
network: true
overview: 'Felix Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Digital Health, Telehealth, Weight Loss, and Canada.


  Felix Health''s developer surface includes support, pricing, documentation, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Felix Health Domain Security
  slug: felixforyou-domain-security
  summary_line: TLSv1.3 · DMARC
slug: felixforyou
tags:
- Healthcare
- Digital Health
- Telehealth
- Weight Loss
- Canada
website: https://www.felixforyou.ca
---
