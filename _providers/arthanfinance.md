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
- group: auth
  href: https://artifacts.apis.io/arthanfinance/security/arthanfinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arthanfinance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arthan.finance
- group: company
  title: ''
  type: Blog
  url: https://arthan.finance/Blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arthan.finance/Termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arthan.finance/Privacypolicy
- group: docs
  title: ''
  type: Documentation
  url: https://arthan.finance/investor
- group: company
  title: ''
  type: Blog
  url: https://arthan.finance/Blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arthan.finance/Termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arthan.finance/Privacypolicy
- group: commercial
  href: https://artifacts.apis.io/arthanfinance/terms/arthanfinance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arthanfinance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arthanfinance/privacy/arthanfinance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arthanfinance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arthanfinance/eligibility/arthanfinance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arthanfinance-eligibility.yml
created: '2026-09-26'
description: Arthanfinance is an Indian fintech platform focused on providing small business loans and financial services. It aims to empower entrepreneurs by offering quick loan disbursement, with over 600 crore rupees disbursed and more than 150,000 lives impacted. The company emphasizes digital solutions, partnerships with government bodies, and a growing ecosystem of products and services for SMEs.
layout: provider
modified: '2026-09-26'
name: Arthanfinance
nav: Providers
network: true
overview: 'Arthanfinance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Loans, Small Business, and India.


  Arthanfinance''s developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arthanfinance/arthanfinance-2026-10-11T100417.png
security:
- kind: domain-security
  name: Arthanfinance Domain Security
  slug: arthanfinance-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: arthanfinance
tags:
- Company
- Fintech
- Loans
- Small Business
- India
website: https://arthan.finance
---
