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
  href: https://artifacts.apis.io/vancity-community-investment-bank/security/vancity-community-investment-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vancity-community-investment-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vancitycommunityinvestmentbank.ca/
- group: company
  title: ''
  type: Blog
  url: https://www.vancitycommunityinvestmentbank.ca/about/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vancity-community-investment-bank/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vancitycommunityinvestmentbank.ca/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vancitycommunityinvestmentbank.ca/legal/
- group: operate
  title: ''
  type: Support
  url: https://www.vancitycommunityinvestmentbank.ca/contact-us/
- group: start
  title: ''
  type: Login
  url: https://banking.vcib.ca/commercial
- group: commercial
  title: ''
  type: Pricing
  url: https://vancitycommunityinvestmentbank.ca/rates/
- group: company
  title: ''
  type: Careers
  url: https://www.vancitycommunityinvestmentbank.ca/about/careers/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.vancitycommunityinvestmentbank.ca/faq/
- group: agent
  href: https://artifacts.apis.io/vancity-community-investment-bank/llms/vancity-community-investment-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vancity-community-investment-bank-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vancity-community-investment-bank/terms/vancity-community-investment-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vancity-community-investment-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vancity-community-investment-bank/privacy/vancity-community-investment-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vancity-community-investment-bank-privacy-policy.yml
created: '2026-07-23'
description: Vancity Community Investment Bank (VCIB) is a federally regulated Schedule I chartered bank headquartered in Toronto, Ontario, and a wholly owned subsidiary of Vancouver City Savings Credit Union (Vancity), Canada's largest community credit union. Established to carry the cooperative "community-first" finance model into the national banking system, VCIB is a values-driven, Certified B Corporation and CDIC member that provides impact-focused commercial banking - commercial real estate and affordable-housing lending, clean-energy and green-building finance, social-enterprise banking, Impact GICs, high-interest savings, and business Visa products - to organizations driving social, economic, and environmental change. As a small impact/commercial bank rather than one of the Big Six, VCIB operates no public developer portal, exposes no first-party developer API, and publishes no downloadable API specifications. Canada's Consumer-Driven Banking (open banking) framework, legislated
  in Budget 2024 and the 2024 Fall Economic Statement under the Financial Consumer Agency of Canada, is not yet operational, so any third-party access to VCIB customer data today would be voluntary and aggregator-mediated rather than via a documented open API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Vancity Community Investment Bank
nav: Providers
network: true
overview: 'Vancity Community Investment Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule I Bank, and Credit Union.


  Vancity Community Investment Bank''s developer surface includes engineering blog, support, pricing, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 15.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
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
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vancity-community-investment-bank/vancity-community-investment-bank-2026-09-02T165352.png
security:
- kind: domain-security
  name: Vancity Community Investment Bank Domain Security
  slug: vancity-community-investment-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vancity-community-investment-bank
tags:
- Financial Services
- Banking
- Canada
- Schedule I Bank
- Credit Union
- Impact Banking
- Community Finance
- Consumer-Driven Banking
website: https://www.vancitycommunityinvestmentbank.ca/
---
