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
- group: company
  title: ''
  type: Blog
  url: https://www.otocapital.in/news
- group: company
  title: ''
  type: Website
  url: https://www.otocapital.in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.otocapital.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.otocapital.in/terms-of-use
- group: auth
  href: https://artifacts.apis.io/oto-capital/security/oto-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oto-capital-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oto-capital/terms/oto-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oto-capital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oto-capital/privacy/oto-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oto-capital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oto-capital/eligibility/oto-capital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oto-capital-eligibility.yml
created: '2026-07-17'
description: OTO (Oto Capital) is India's leading platform to discover, research, and buy two-wheelers online with embedded financing. It offers digital bike loans with eligibility checks in five minutes and loan approvals within thirty minutes, an EMI calculator, home delivery, and test rides across 22+ Indian cities, working with 10+ lending partners including Northern Arc, Western Capital, Ujjivan Small Finance Bank, and Suryoday Small Finance Bank. Backed by 500 Global. No public developer API, portal, or documentation surface is currently published by the company.
image: https://www.otocapital.in/icons/logo.svg
layout: provider
modified: '2026-10-06'
name: Oto Capital
nav: Providers
network: true
overview: 'Oto Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Two-Wheeler, Financing, Fintech, and Lending.


  Oto Capital''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.2
  provenance: null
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
screenshot: https://apis.io/screenshots/oto-capital/oto-capital-2026-08-07T191026.png
security:
- kind: domain-security
  name: Oto Capital Domain Security
  slug: oto-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oto-capital
tags:
- Company
- Two-Wheeler
- Financing
- Fintech
- Lending
- Consumer Finance
- Mobility
- E-Commerce
- India
website: https://www.otocapital.in
---
