---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
api_count: 5
apis:
- description: Treasury Services API family covering payments (USD clearing, global ACH, RTP, wires, Pay by Bank), liquidity, cash management, trade finance, and FX, exposed to corporate and financial-institution cl
  name: BNY Treasury Services API
  slug: treasury-services-api
- description: Asset Servicing API family for custody, fund accounting, middle-office, and transfer-agency operations, published through the BNY Developer Marketplace. API reference is gated behind Nexen single sign
  name: BNY Asset Servicing API
  slug: asset-servicing-api
- description: Markets API family spanning FX, securities finance, fixed income, and equities, published through the BNY Developer Marketplace. API reference is gated behind Nexen single sign-on; no OpenAPI is publi
  name: BNY Markets API
  slug: markets-api
- description: Pershing API family for clearing, custody, and the NetX360+ / Wove wealth platforms serving broker-dealers and RIAs, published through the BNY Developer Marketplace. API reference is gated behind Nexe
  name: BNY Pershing API
  slug: pershing-api
- description: Public, smart-contract-only product that broadcasts BNY-attested fund accounting data to public blockchains for on-chain and off-chain consumers (first implementation is the BlackRock USD Digital Liqu
  name: BNY Data On-Chain
  slug: data-on-chain
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bnymellon/bny-data-on-chain/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/BNYMellon/bny-data-on-chain/blob/main/CONTRIBUTING.md
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.bny.com/corporate/global/en/about-us/trust-center.html
- group: auth
  href: https://artifacts.apis.io/bny-mellon/security/bny-mellon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bny-mellon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bny.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bny.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bny.com/app/open/apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bnymellon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-bank-of-new-york-mellon-corporation
- group: operate
  title: ''
  type: Support
  url: https://developer.bny.com/app/open/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bny.com/corporate/global/en/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bny.com/corporate/global/en/data-privacy.html
- group: company
  title: ''
  type: About
  url: https://www.bny.com/corporate/global/en/about-us.html
- group: start
  title: ''
  type: Login
  url: https://developer.bny.com/login
- group: start
  href: https://artifacts.apis.io/bny-mellon/sandbox/bny-mellon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bny-mellon-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/bny-mellon/terms/bny-mellon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bny-mellon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bny-mellon/eligibility/bny-mellon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bny-mellon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bny-mellon/ai-preferences/bny-mellon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bny-mellon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bny-mellon/data-license/bny-mellon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bny-mellon-data-license.yml
created: '2026-07-23'
description: BNY Mellon (legal parent The Bank of New York Mellon Corporation, rebranded to "BNY" in 2024) is a US money-center bank and the world's largest custodian, overseeing roughly $50 trillion in assets under custody and/or administration. Its principal banking subsidiary, The Bank of New York Mellon, is a nationally chartered bank (OCC-supervised) headquartered in New York City, operating across Securities Services, Market & Wealth Services, and Investment & Wealth Management with brand families including Pershing, Eagle Investment Systems, and BNY Markets. On open finance, BNY runs a genuine first-party developer program — the BNY Developer Marketplace at developer.bny.com (formerly marketplace.bnymellon.com) — publishing Treasury Services (payments, liquidity, cash management, trade finance, FX), Asset Servicing, Markets, and Pershing API families to corporate, fintech, and financial-institution clients. Registration and full API reference are gated behind Nexen single sign-on,
  and no OpenAPI/Swagger is publicly downloadable. BNY also ships a public, smart-contract-only "Data On-Chain" product that broadcasts fund accounting data to Ethereum. Consumer/business-banking account data is reached primarily through aggregators such as Plaid rather than a first-party consumer data API. No FDX participation or CFPB 1033 posture is publicly documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: BNY Mellon
nav: Providers
network: true
overview: 'BNY Mellon is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Custody Bank, and Treasury Services.


  BNY Mellon''s developer surface includes documentation, support, sandbox, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 21.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bny-mellon/bny-mellon-2026-07-25T203518.png
security:
- kind: domain-security
  name: BNY Mellon Domain Security
  slug: bny-mellon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bny-mellon
tags:
- Financial Services
- Banking
- United States
- Custody Bank
- Treasury Services
- Payments
- Digital Assets
- Open Finance
website: https://www.bny.com
---
