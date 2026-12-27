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
  href: https://artifacts.apis.io/axend/security/axend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axend.io
- group: company
  title: ''
  type: Blog
  url: https://blog.axend.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axend.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axend.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/axend/terms/axend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axend/eligibility/axend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axend-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/axend/data-license/axend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/axend-data-license.yml
created: '2026-07-17'
description: Axend is an online investment marketplace that connects individual investors in Latin America with private company and project investment opportunities. Operating as an aggregator, it partners with allied investment platforms and earns commissions when users register or transact through them. The platform provides portfolio-building tools to analyze projects by industry, timeline, and expected return, personalized support for managing capital, and dynamic reconfiguration so investors can adjust their preferences to optimize financial performance. Axend is a portfolio company of 500 Global. It exposes no public API, developer documentation, or SDKs at this time.
image: https://axend.io/favicon.ico
layout: provider
modified: '2026-07-18'
name: Axend
nav: Providers
network: true
overview: 'Axend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Fintech, Investment Marketplace, and Portfolio Management.


  Axend''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axend/axend-2026-07-25T202035.png
security:
- kind: domain-security
  name: Axend Domain Security
  slug: axend-domain-security
  summary_line: TLSv1.3 · DMARC
slug: axend
tags:
- Company
- Investing
- Fintech
- Investment Marketplace
- Portfolio Management
- Latin America
website: https://axend.io
---
