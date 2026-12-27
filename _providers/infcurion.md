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
  href: https://artifacts.apis.io/infcurion/hosts/infcurion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infcurion-hosts.yml
- group: other
  href: https://artifacts.apis.io/infcurion/vendors/infcurion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infcurion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infcurion.com/cokeonwallet/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infcurion.com/cokeonwallet/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://ir.infcurion.com/news
- group: other
  title: ''
  type: Leadership
  url: https://infcurion.com/company/management/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infcurion.com/
- group: auth
  href: https://artifacts.apis.io/infcurion/security/infcurion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infcurion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infcurion.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 200
    url: https://infcurion.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Infcurion, Inc. is a Japanese fintech company providing embedded finance solutions, digital wallets, BaaS platforms, and consulting services. It helps businesses integrate financial functions such as payment processing, card issuance, and banking APIs to accelerate digital transformation and create new value across industries.
image: https://infcurion.com/ogp/og.png
layout: provider
modified: '2026-12-04'
name: Infcurion, Inc.
nav: Providers
network: true
overview: 'Infcurion, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, BaaS, Consulting, and Embedded Finance.


  Infcurion, Inc.''s developer surface includes documentation and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infcurion/infcurion-2026-12-08T220432.png
security:
- kind: domain-security
  name: Infcurion, Inc. Domain Security
  slug: infcurion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infcurion
tags:
- Fintech
- BaaS
- Consulting
- Embedded Finance
website: https://infcurion.com/
---
