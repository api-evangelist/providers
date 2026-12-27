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
  url: https://www.boh.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.boh.com/wealth/investments/login
- group: company
  title: ''
  type: Website
  url: https://www.boh.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-of-hawaii
- group: docs
  title: ''
  type: Documentation
  url: https://www.boh.com/personal/online-mobile
- group: operate
  title: ''
  type: Support
  url: https://www.boh.com/welcome
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boh.com/privacy
- group: auth
  href: https://artifacts.apis.io/bank-of-hawaii/security/bank-of-hawaii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-hawaii-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boh.com/terms
- group: commercial
  href: https://artifacts.apis.io/bank-of-hawaii/terms/bank-of-hawaii-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bank-of-hawaii-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bank-of-hawaii/eligibility/bank-of-hawaii-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bank-of-hawaii-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bank-of-hawaii/data-license/bank-of-hawaii-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bank-of-hawaii-data-license.yml
created: '2026-07-23'
description: 'Bank of Hawaii is a state-chartered commercial bank organized under the laws of the State of Hawaii in 1897, a member of the Federal Reserve System and FDIC-insured. It is the principal banking subsidiary of Bank of Hawaii Corporation (NYSE: BOH), a Honolulu-headquartered regional financial services company serving Hawaii, Guam, and other Pacific islands with consumer, commercial, and wealth-management banking. As a regional US institution, Bank of Hawaii publishes no first-party public developer portal and exposes no documented public API surface; probes of developer.boh.com and developers.boh.com do not resolve. US open finance is voluntary and fragmented, and consumer-permissioned data access to Bank of Hawaii accounts is available in practice only through third-party aggregators (for example Plaid), not through a direct bank-operated API. No Financial Data Exchange (FDX) membership and no published CFPB Section 1033 data-access posture were found at the time of this record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Bank of Hawaii
nav: Providers
network: true
overview: 'Bank of Hawaii is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Open Finance.


  Bank of Hawaii''s developer surface includes engineering blog, documentation, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bank-of-hawaii/bank-of-hawaii-2026-10-11T101527.png
security:
- kind: domain-security
  name: Bank of Hawaii Domain Security
  slug: bank-of-hawaii-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bank-of-hawaii
tags:
- Financial Services
- Banking
- United States
- Regional Bank
- Open Finance
- Hawaii
website: https://www.boh.com
---
