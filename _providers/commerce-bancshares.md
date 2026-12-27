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
api_count: 1
apis:
- description: Commerce Bank's corporate API program, published through a registration-gated external developer portal and the CommercePayments developer platform, covering payments, treasury, and embedded-banking i
  name: Commerce Bank Developer APIs
  slug: commerce-developer-apis
artifact_total: 2
common:
- group: start
  title: ''
  type: Login
  url: https://banking.commercebank.com/cbi/login.aspx
- group: auth
  href: https://artifacts.apis.io/commerce-bancshares/security/commerce-bancshares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commerce-bancshares-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commercebank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.commercebank.com/
- group: company
  title: ''
  type: Blog
  url: https://www.commercebank.com/business/trends-and-insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commercebank.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commercebank.com/security-center/privacy-statement
- group: operate
  title: ''
  type: Support
  url: https://www.commercebank.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commerce_bank
- group: agent
  href: https://artifacts.apis.io/commerce-bancshares/llms/commerce-bancshares-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commerce-bancshares-llms.txt
- group: commercial
  href: https://artifacts.apis.io/commerce-bancshares/terms/commerce-bancshares-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commerce-bancshares-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commerce-bancshares/privacy/commerce-bancshares-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commerce-bancshares-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commerce-bancshares/eligibility/commerce-bancshares-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commerce-bancshares-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/commerce-bancshares/data-license/commerce-bancshares-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commerce-bancshares-data-license.yml
created: '2026-07-23'
description: 'Commerce Bank is the principal banking subsidiary of Commerce Bancshares, Inc. (NASDAQ CBSH), a Missouri-based regional bank holding company with roughly $32 billion in assets and dual headquarters in Kansas City and St. Louis. Commerce Bank is a Missouri state-chartered bank and Federal Reserve member, founded in 1865, offering personal, business, commercial, and wealth-management services across the U.S. Midwest. Its API posture is corporate/embedded-banking oriented rather than a fully open public program: it runs a registration-gated external developer portal (developers.commercebank.com) and a CommercePayments developer platform, and delivers ERP-embedded banking via Commerce Connections Direct. Consumer-permissioned data sharing is largely intermediated through aggregators such as Plaid and platforms like Modern Treasury rather than a documented first-party, self-serve open-banking API. No public FDX or CFPB Section 1033 data-access posture is documented, and no downloadable
  OpenAPI/Swagger is publicly available.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Commerce Bank
nav: Providers
network: true
overview: 'Commerce Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Payments.


  Commerce Bank''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 19.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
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
screenshot: https://apis.io/screenshots/commerce-bancshares/commerce-bancshares-2026-07-25T210127.png
security:
- kind: domain-security
  name: Commerce Bank Domain Security
  slug: commerce-bancshares-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commerce-bancshares
tags:
- Financial Services
- Banking
- United States
- Regional Bank
- Payments
- Treasury Management
- Embedded Banking
- Open Finance
website: https://www.commercebank.com/
---
