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
  href: https://artifacts.apis.io/conexus-credit-union/security/conexus-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conexus-credit-union-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/conexus-credit-union/llms/conexus-credit-union-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conexus-credit-union-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.conexus.ca/
- group: other
  title: ''
  type: OnlineBanking
  url: https://banking.online.conexus.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conexus-credit-union
- group: company
  title: ''
  type: Blog
  url: https://www.conexus.ca/about-us/meet-conexus/news/member-news
- group: operate
  title: ''
  type: Support
  url: https://www.conexus.ca/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conexus.ca/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conexus.ca/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.conexus.ca/security
- group: commercial
  href: https://artifacts.apis.io/conexus-credit-union/terms/conexus-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conexus-credit-union-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conexus-credit-union/eligibility/conexus-credit-union-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conexus-credit-union-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/conexus-credit-union/data-license/conexus-credit-union-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conexus-credit-union-data-license.yml
created: '2026-07-23'
description: Conexus Credit Union is Saskatchewan's largest credit union, a member-owned cooperative financial institution headquartered in Regina with over $10 billion in consolidated assets under management, more than 140,000 members, roughly 30 branches, and over 800 employees across the province. As a provincially regulated Saskatchewan credit union it operates under a cooperative charter, with member deposits guaranteed by the Credit Union Deposit Guarantee Corporation (CUDGC). In November 2024 Conexus announced its intent to explore a merger with Cornerstone and Synergy credit unions. Conexus does not publish a first-party public developer API or a developer portal; developer.conexus.ca does not resolve, and /developer and /api on the corporate site return 404. Consumer financial-data access is provided through third-party aggregators (notably Plaid in Canada) via screen-scraping and connection-based data sharing rather than a first-party API. Digital and online banking are delivered
  through core-banking and fintech partners (banking.online.conexus.ca), and investing runs through the credit-union system's Aviso Wealth / Qtrade and Thrive Wealth partners. Canada's federal Consumer-Driven Banking (open banking) framework, overseen by the Financial Consumer Agency of Canada (FCAC), is legislated but not yet operational, so Conexus's open-finance access remains voluntary and aggregator-mediated today.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Conexus Credit Union
nav: Providers
network: true
overview: 'Conexus Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Cooperative.


  Conexus Credit Union''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conexus-credit-union/conexus-credit-union-2026-07-25T210244.png
security:
- kind: domain-security
  name: Conexus Credit Union Domain Security
  slug: conexus-credit-union-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conexus-credit-union
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Cooperative
- Saskatchewan
- Open Banking
website: https://www.conexus.ca/
---
