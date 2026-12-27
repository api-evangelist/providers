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
  href: https://artifacts.apis.io/close-brothers/security/close-brothers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/close-brothers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.closebrothers.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/close-brothers
- group: operate
  title: ''
  type: Support
  url: https://www.closebrothers.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.closebrothers.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.closebrothers.com/cookies-privacy
- group: commercial
  href: https://artifacts.apis.io/close-brothers/terms/close-brothers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/close-brothers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/close-brothers/privacy/close-brothers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/close-brothers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/close-brothers/eligibility/close-brothers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/close-brothers-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/close-brothers/data-license/close-brothers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/close-brothers-data-license.yml
created: '2026-07-23'
description: 'Close Brothers Group plc (LSE: CBG) is a UK merchant banking group founded in 1878 and a constituent of the FTSE 250 Index, headquartered at 10 Crown Place, London EC2A 4FT. The group provides specialist lending across motor, premium, asset, invoice, and property finance; takes personal and business deposits through Close Brothers Savings; manages wealth through Close Brothers Asset Management; and trades securities through Winterflood. Its banking entity, Close Brothers Limited, is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA. Close Brothers is not one of the CMA9 mandated banks; it offers savings and deposit products rather than online payment (current) accounts, and therefore carries no UK Open Banking (OBIE / PSD2) Read/Write or Open Data publishing obligation. As of this profile no public developer portal, Open Banking Open Data endpoint, or documented API surface could be confirmed for the group.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Close Brothers
nav: Providers
network: true
overview: 'Close Brothers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Merchant Banking, Specialist Lending, and Savings.


  Close Brothers'' developer surface includes support and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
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
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.0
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
screenshot: https://apis.io/screenshots/close-brothers/close-brothers-2026-07-25T205645.png
security:
- kind: domain-security
  name: Close Brothers Domain Security
  slug: close-brothers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: close-brothers
tags:
- Financial Services
- Banking
- Merchant Banking
- Specialist Lending
- Savings
- Wealth Management
- Securities
- United Kingdom
- FTSE 250
website: https://www.closebrothers.com/
---
