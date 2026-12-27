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
  title: Scotiabank
  type: ParentCompany
  url: https://apis.io/providers/scotiabank/
- group: auth
  href: https://artifacts.apis.io/tangerine/security/tangerine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tangerine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tangerine.ca
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tangerine.ca/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tangerine.ca/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.tangerine.ca/en/help-centre
- group: company
  title: ''
  type: Blog
  url: https://www.tangerine.ca/en/thejuice
- group: start
  title: ''
  type: SignUp
  url: https://www.tangerine.ca/app/#/visitor-enroll/instructions?locale=en_CA
- group: start
  title: ''
  type: Login
  url: https://www.tangerine.ca/app/#/login/login-id?locale=en_CA
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/tangerine-bank
- group: commercial
  href: https://artifacts.apis.io/tangerine/terms/tangerine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tangerine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tangerine/privacy/tangerine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tangerine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tangerine/eligibility/tangerine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tangerine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tangerine/data-license/tangerine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tangerine-data-license.yml
created: '2026-07-23'
description: Tangerine is a Canadian direct (branchless) bank headquartered in Toronto, Ontario, and a federally regulated Schedule I bank chartered as Tangerine Bank (institution number 614). Founded in 1997 as ING Direct Canada, it was acquired by Scotiabank in 2012 and rebranded as Tangerine in 2014; it remains a separate legal entity operating as Scotiabank's digital-banking arm, serving roughly two million clients with no-fee chequing and savings accounts, GICs, mortgages, mutual funds, and a cash-back Mastercard delivered entirely through mobile and web. On API and open-finance posture, Tangerine publishes no first-party public developer portal or downloadable API specifications; Canada has no operational consumer-driven-banking mandate yet (the federal framework is legislated but not live), so third-party access to Tangerine account and transaction data today is aggregator-based via Plaid and Finicity (Mastercard) rather than through a documented first-party API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Tangerine
nav: Providers
network: true
overview: 'Tangerine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Digital Bank, and Neobank.


  Tangerine''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/tangerine/tangerine-2026-09-02T162525.png
security:
- kind: domain-security
  name: Tangerine Domain Security
  slug: tangerine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tangerine
tags:
- Financial Services
- Banking
- Canada
- Digital Bank
- Neobank
- Schedule I Bank
- Interac
website: https://www.tangerine.ca
---
