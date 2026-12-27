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
  href: https://artifacts.apis.io/finda/security/finda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finda.co.kr
- group: company
  title: ''
  type: About
  url: https://finda.co.kr/about-us
- group: company
  title: ''
  type: Careers
  url: https://finda.co.kr/culture
- group: operate
  title: ''
  type: Support
  url: https://finda.co.kr/voc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finda.co.kr/agreement/service/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finda.co.kr/terms/privacy
- group: commercial
  href: https://artifacts.apis.io/finda/terms/finda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finda/privacy/finda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finda/eligibility/finda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finda-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/finda/data-license/finda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finda-data-license.yml
created: '2026-07-17'
description: Finda (핀다) is a South Korean fintech company founded in 2015 and headquartered in Seoul that operates a licensed online loan-comparison and financial-product marketplace. Through its mobile app and website, Finda lets consumers compare loan products from 76+ financial institutions and 400+ products in about a minute, refinance existing loans ("갈아타기"), aggregate accounts and cards for asset management, run financial calculators (interest, DSR, year-end tax, mortgage eligibility), and monitor and manage their credit. Registered as a loan-brokerage/loan-collection corporation under Korea's Financial Services Act, Finda earns commissions from partner financial institutions rather than charging consumers. It reports 3.47M+ cumulative members and 256T+ won in managed loan assets, and is backed by 500 Global. Finda is a consumer B2C platform and does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finda.png
layout: provider
modified: '2026-07-19'
name: Finda
nav: Providers
network: true
overview: 'Finda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Loans, and Lending.


  Finda''s developer surface includes support and 10 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finda/finda-2026-07-25T214514.png
security:
- kind: domain-security
  name: Finda Domain Security
  slug: finda-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: finda
tags:
- Company
- Fintech
- Financial Services
- Loans
- Lending
- Loan Comparison
- Personal Finance
- Credit
- South Korea
website: https://finda.co.kr
---
