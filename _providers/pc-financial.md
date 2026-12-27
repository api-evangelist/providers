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
  href: https://artifacts.apis.io/pc-financial/security/pc-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pc-financial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pc-financial/llms/pc-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pc-financial-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.pcfinancial.ca/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pcoptimum.ca/presidents-choice-financial-legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pcoptimum.ca/presidents-choice-financial-legal
- group: operate
  title: ''
  type: Support
  url: https://www.pcfinancial.ca/en/contact-us/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pcfinancial.ca/en/faqs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/president's-choice-financial
- group: commercial
  href: https://artifacts.apis.io/pc-financial/terms/pc-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pc-financial-terms-of-service.yml
created: '2026-07-23'
description: PC Financial (President's Choice Financial) is the financial-services brand of Canadian grocery giant Loblaw Companies Limited. Its personal banking and Mastercard credit-card products are issued by President's Choice Bank, a federally chartered Schedule I bank and CDIC member, while insurance is offered through PC Financial Insurance. The digital-first, branchless brand centers on the no-fee PC Money Account (a Mastercard-network everyday spending account launched September 2020), a line of PC Financial and PC World Elite Mastercard credit cards, and deep integration with the PC Optimum loyalty program across Loblaw's grocery, pharmacy, and retail banners. Consumer banking (chequing, savings, mortgages) was transferred to CIBC's Simplii Financial in 2017, so PC Financial today is a rewards-linked digital banking arm rather than a full-service bank. In December 2025 Equitable Bank (EQB) agreed to acquire PC Financial from Loblaw for roughly $800 million. On open finance, PC
  Financial runs NO public first-party developer portal or API; Canada's Consumer-Driven Banking framework is legislated but not yet operational, so consumer account access today is aggregator/screen-scraping-based via providers such as Plaid and Finicity (Mastercard). The bank supports Interac e-Transfer on the PC Money Account as shared payments-rail participation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: PC Financial
nav: Providers
network: true
overview: 'PC Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule I Bank, and Digital Banking.


  PC Financial''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/pc-financial/pc-financial-2026-08-07T191717.png
security:
- kind: domain-security
  name: PC Financial Domain Security
  slug: pc-financial-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: pc-financial
tags:
- Financial Services
- Banking
- Canada
- Schedule I Bank
- Digital Banking
- Credit Cards
- Loyalty
- Interac
website: https://www.pcfinancial.ca/en/
---
