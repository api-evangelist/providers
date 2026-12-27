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
  href: https://artifacts.apis.io/capitalfloat/hosts/capitalfloat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capitalfloat-hosts.yml
- group: other
  href: https://artifacts.apis.io/capitalfloat/vendors/capitalfloat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capitalfloat-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.axio.co.in/media
- group: auth
  href: https://artifacts.apis.io/capitalfloat/security/capitalfloat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capitalfloat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.axio.co.in
- group: company
  title: ''
  type: Blog
  url: https://www.axio.co.in/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.axio.co.in/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axio.co.in/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/capitalfloat/terms/capitalfloat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capitalfloat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capitalfloat/privacy/capitalfloat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capitalfloat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capitalfloat/eligibility/capitalfloat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capitalfloat-eligibility.yml
coverage:
  checked: '2026-10-07'
  detail: API reference page returns 404, suggesting access requires partner login.
  evidence:
  - status: 404
    url: https://www.axio.co.in/api
  reason: partner-login
  state: gated
created: '2026-10-06'
description: Capitalfloat, now operating as Axio, is an Indian consumer finance platform offering pay‑later, credit, and personal finance management solutions. Founded to provide flexible financing for online shoppers and small businesses, Axio has expanded into a unified financial services ecosystem, serving millions of customers across India with digital loans, budgeting tools, and merchant partnerships. The company focuses on transparent, technology‑driven credit products and aims to make credit worthy for all.
image: https://cdn.prod.website-files.com/67efed6ce5cf32249dadb268/6821d3ee49d9bd2e8a7dd446_1.png
layout: provider
modified: '2026-10-06'
name: Capitalfloat
nav: Providers
network: true
overview: 'Capitalfloat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Fintech, Consumer Finance, and India.


  Capitalfloat''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capitalfloat/capitalfloat-2026-11-03T123207.png
security:
- kind: domain-security
  name: Capitalfloat Domain Security
  slug: capitalfloat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capitalfloat
tags:
- Company
- Finance
- Fintech
- Consumer Finance
- India
- Payments
website: https://www.axio.co.in
---
