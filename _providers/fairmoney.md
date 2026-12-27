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
  href: https://artifacts.apis.io/fairmoney/security/fairmoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairmoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairmoney.io
- group: company
  title: ''
  type: About
  url: https://fairmoney.io/about-us
- group: other
  title: ''
  type: Loans
  url: https://fairmoney.io/loans
- group: other
  title: ''
  type: FlexiCredit
  url: https://fairmoney.io/products/flexicredit
- group: other
  title: ''
  type: AssetFinance
  url: https://fairmoney.io/products/asset-finance
- group: other
  title: ''
  type: Savings
  url: https://fairmoney.io/savings-products
- group: other
  title: ''
  type: BusinessBanking
  url: https://fairmoney.io/business/banking
- group: other
  title: ''
  type: Download
  url: https://fairmoney.io/download
- group: company
  title: ''
  type: Blog
  url: https://fairmoney.io/blog
- group: company
  title: ''
  type: Press
  url: https://fairmoney.io/press
- group: company
  title: ''
  type: Newsroom
  url: https://fairmoney.io/newsroom
- group: company
  title: ''
  type: Careers
  url: https://fairmoney.io/careers
- group: operate
  title: ''
  type: FAQ
  url: https://fairmoney.io/faqs
- group: operate
  title: ''
  type: Contact
  url: https://fairmoney.io/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/fairmoney
- group: company
  title: ''
  type: LinkedIn
  url: https://ng.linkedin.com/company/fairmoney
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=ng.com.fairmoney.fairmoney
created: '2026-05-24'
description: FairMoney is a credit-led digital bank for emerging markets, founded in 2017 and headquartered in Paris, France, with operating subsidiaries in Nigeria and India. The company began life as a France-incubated micro- lending app and pivoted to focus on Africa, becoming one of the largest digital lenders in Nigeria after the Central Bank of Nigeria granted its subsidiary a Microfinance Bank (MfB) license. FairMoney's consumer mobile app offers near-instant collateral-free personal loans, FlexiCredit, asset finance, savings products (FairLock, FairSave, FairTarget, FairDollar), a current account, debit cards, bill payments, and peer-to-peer transfers. Its Business Banking arm extends current accounts, payments, and credit to Nigerian SMEs. In India, FairMoney operates as a digital lender disbursing small-ticket personal loans through its mobile app. FairMoney does not publish a public developer API, OpenAPI specification, SDKs, or a third-party developer portal; integration is internal
  and partner- driven, and the company's only public technical surface is its engineering GitHub organization, which mirrors infrastructure-as-code and open-source tooling forks (Terraform AWS modules, GitHub Actions, rubocop, puma plugins, salesforce_bulk_api) rather than a product API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fairmoney.png
layout: provider
modified: '2026-05-24'
name: FairMoney
nav: Providers
network: true
overview: 'FairMoney is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Bank, Neobank, Mobile Banking, Micro-Lending, and Consumer Credit.


  FairMoney''s developer surface includes engineering blog, FAQ, GitHub presence, and 15 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 5.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.97
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - india
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - europe
    - france-iberia
    - india-south-asia
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fairmoney/fairmoney-2026-06-20T181017.png
security:
- kind: domain-security
  name: FairMoney Domain Security
  slug: fairmoney-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fairmoney
tags:
- Digital Bank
- Neobank
- Mobile Banking
- Micro-Lending
- Consumer Credit
- Personal Loans
- Savings
- Cards
- Payments
- Business Banking
- SME Banking
- Financial Inclusion
- Emerging Markets
- Nigeria
- India
- Africa
- Fintech
website: https://fairmoney.io
---
