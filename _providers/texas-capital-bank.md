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
api_count: 2
apis:
- description: 'Relationship-based, partner-onboarded API and integration options for treasury and ERP connectivity — including ConnectNow embedded banking for Sage and NetSuite, direct platform integrations, custom '
  name: Texas Capital Bank Treasury & ERP Integration APIs
  slug: treasury-erp-integration
- description: Consumer-permissioned account and transaction data is made available to third parties through the Finicity (Mastercard) data aggregator rather than a first-party Texas Capital Bank API. This is the ho
  name: Consumer Data Access (Aggregator)
  slug: consumer-data-access
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/texas-capital-bank/security/texas-capital-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texas-capital-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://texascapitalbank.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/texas-capital-bank
- group: company
  title: ''
  type: Blog
  url: https://texascapitalbank.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.texascapitalbank.com/helpful-information/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://texascapitalbank.com/online-privacy-policy-url
- group: other
  href: https://artifacts.apis.io/texas-capital-bank/privacy/texas-capital-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/texas-capital-bank-privacy-policy.yml
created: '2026-07-23'
description: 'Texas Capital Bank, National Association is the banking subsidiary of Texas Capital Bancshares, Inc. (NASDAQ: TCBI), a Dallas-headquartered full-service financial services firm founded in 1998 with roughly $31.5 billion in assets (FYE 2025). As a nationally chartered commercial bank it serves businesses, entrepreneurs, and institutions across Texas and the United States with commercial and business banking, treasury management, mortgage/warehouse finance, and investment banking. On the open-finance dimension the bank is relationship-first rather than developer-first: it markets treasury and ERP API integrations (including its ConnectNow embedded banking for Sage and NetSuite, direct platform integrations, and SFTP/XChange file transfer) but exposes them through partner onboarding with dedicated bankers, not a public self-serve developer portal. There is no public first-party developer portal, no downloadable OpenAPI/Swagger, and no self-serve API signup. Consumer account and
  transaction data is made available to permissioned third parties through the Finicity (Mastercard) aggregator rather than a first-party API, which is the honest posture for most US regional banks under the voluntary, fragmented US open-banking landscape (CFPB Section 1033 and the industry FDX standard).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Texas Capital Bank
nav: Providers
network: true
overview: 'Texas Capital Bank is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Commercial Banking, and Treasury Management.


  Texas Capital Bank''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 20.4
      score: 6.6
      weight: 0.15
    base: 11.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/texas-capital-bank/texas-capital-bank-2026-09-02T163249.png
security:
- kind: domain-security
  name: Texas Capital Bank Domain Security
  slug: texas-capital-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: texas-capital-bank
tags:
- Financial Services
- Banking
- United States
- Commercial Banking
- Treasury Management
- Regional Bank
- Open Finance
website: https://texascapitalbank.com/
---
