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
  url: https://www.websterbank.com/private-banking/insights/
- group: auth
  href: https://artifacts.apis.io/webster-bank/security/webster-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webster-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.websterbank.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webster-bank
- group: docs
  title: ''
  type: Documentation
  url: https://www.websterbank.com/commercial-banking/online-access/
- group: operate
  title: ''
  type: Support
  url: https://www.websterbank.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.websterbank.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.websterbank.com/legal/
- group: company
  title: ''
  type: Blog
  url: https://www.websterbank.com/feed/
- group: commercial
  href: https://artifacts.apis.io/webster-bank/terms/webster-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webster-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webster-bank/privacy/webster-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webster-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webster-bank/eligibility/webster-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webster-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/webster-bank/ai-preferences/webster-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webster-bank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webster-bank/data-license/webster-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webster-bank-data-license.yml
created: '2026-07-23'
description: 'Webster Bank, N.A. is a nationally chartered commercial bank (National Association) and the principal banking subsidiary of Webster Financial Corporation (NYSE: WBS), a Delaware-incorporated bank and financial holding company headquartered in Stamford, Connecticut. A values-based super-regional institution with roughly $84 billion in assets, Webster serves businesses, individuals, and families across the Northeast from the New York City metro area through Connecticut, Rhode Island, and Massachusetts, and operates the HSA Bank division, a leading national provider of health savings accounts and consumer-directed benefit administration in all 50 states. Webster does not publish a first-party public developer portal or downloadable API specifications. Its open-finance posture is consumer- and commercial-permissioned data sharing delivered through aggregators rather than a direct API: in June 2026 Webster went live on Prolific Banking''s FI-Streams Connector using Plaid''s FDX-aligned
  Core Exchange specification to give commercial clients secure, tokenized connectivity to the Plaid network, and consumer account data is also reachable via Plaid and Finicity. There is no publicly documented first-party REST API, OpenAPI/Swagger definition, or self-serve developer program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Webster Bank
nav: Providers
network: true
overview: 'Webster Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Commercial Banking, and Super-Regional Bank.


  Webster Bank''s developer surface includes engineering blog, documentation, support, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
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
screenshot: https://apis.io/screenshots/webster-bank/webster-bank-2026-09-02T170549.png
security:
- kind: domain-security
  name: Webster Bank Domain Security
  slug: webster-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webster-bank
tags:
- Financial Services
- Banking
- United States
- Commercial Banking
- Super-Regional Bank
- Open Finance
- FDX
- Health Savings
website: https://www.websterbank.com/
---
