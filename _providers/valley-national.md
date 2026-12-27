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
  href: https://artifacts.apis.io/valley-national/security/valley-national-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valley-national-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valley.com
- group: company
  title: ''
  type: Blog
  url: https://valley.com/about/newsroom
- group: operate
  title: ''
  type: Support
  url: https://valley.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valley.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valley.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valley-bank
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ValleyNationalBank
- group: commercial
  href: https://artifacts.apis.io/valley-national/terms/valley-national-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valley-national-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valley-national/privacy/valley-national-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valley-national-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valley-national/eligibility/valley-national-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valley-national-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/valley-national/data-license/valley-national-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/valley-national-data-license.yml
created: '2026-07-23'
description: 'Valley National Bank is a nationally chartered commercial bank (OCC-regulated) and the principal banking subsidiary of Valley National Bancorp (NASDAQ: VLY), a regional financial holding company founded in 1927 with roughly $64 billion in assets and more than 200 offices serving consumers, families, and businesses across New Jersey, New York, Florida, Alabama, California, and Illinois. Its business spans consumer banking, commercial banking, and treasury services. As of this profile Valley National Bank operates no first-party public developer portal and publishes no downloadable API specifications; consumer-permissioned account and transaction data is reached only through third-party open-finance aggregators (Finicity by Mastercard is documented, alongside general Plaid/Tink connectivity) rather than a directly exposed FDX-conformant or first-party API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Valley National Bank
nav: Providers
network: true
overview: 'Valley National Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Commercial Banking.


  Valley National Bank''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valley-national/valley-national-2026-09-02T165326.png
security:
- kind: domain-security
  name: Valley National Bank Domain Security
  slug: valley-national-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: valley-national
tags:
- Financial Services
- Banking
- United States
- Regional Bank
- Commercial Banking
- Open Finance
website: https://valley.com
---
