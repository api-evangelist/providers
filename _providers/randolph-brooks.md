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
- group: start
  title: ''
  type: Login
  url: https://www.rbfcu.org/online/login
- group: auth
  href: https://artifacts.apis.io/randolph-brooks/security/randolph-brooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/randolph-brooks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rbfcu.org
- group: company
  title: ''
  type: Blog
  url: https://www.rbfcu.org/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rbfcu.org/privacy-security
- group: operate
  title: ''
  type: Support
  url: https://www.rbfcu.org/contact-us
- group: other
  href: https://artifacts.apis.io/randolph-brooks/privacy/randolph-brooks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/randolph-brooks-privacy-policy.yml
created: '2026-07-23'
description: Randolph-Brooks Federal Credit Union (RBFCU) is a member-owned, not-for-profit federal credit union headquartered in Live Oak, Texas, federally insured by the NCUA and serving more than one million members across Texas and beyond. Chartered as a federal credit union rather than a state or national bank, RBFCU is one of the largest credit unions in the United States by membership and assets, offering retail banking, mortgages, auto loans, credit cards, and deposit products through branches and digital channels. As a member-focused retail institution, RBFCU publishes no first-party public developer program, API documentation, or downloadable OpenAPI/Swagger specifications; consumer-permissioned account data is reached through third-party aggregators (such as Plaid, MX, Finicity, or Akoya) rather than a directly documented open-finance API, and it publishes no stated CFPB Section 1033 data-access posture or documented FDX participation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Randolph-Brooks FCU
nav: Providers
network: true
overview: 'Randolph-Brooks FCU is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Union, and Consumer Banking.


  Randolph-Brooks FCU''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 20.4
      score: 6.6
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/randolph-brooks/randolph-brooks-2026-09-02T152842.png
security:
- kind: domain-security
  name: Randolph-Brooks FCU Domain Security
  slug: randolph-brooks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: randolph-brooks
tags:
- Financial Services
- Banking
- United States
- Credit Union
- Consumer Banking
- Open Finance
website: https://www.rbfcu.org
---
