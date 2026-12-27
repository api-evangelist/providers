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
  href: https://artifacts.apis.io/goin/security/goin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goin.app/
- group: company
  title: ''
  type: Blog
  url: https://www.goin.app/blog
- group: operate
  title: ''
  type: Support
  url: https://faqs.goin.app/
- group: operate
  title: ''
  type: HelpCenter
  url: https://faqs.goin.app/
- group: start
  title: ''
  type: SignUp
  url: https://goin.money/download
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goin.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goin.app/privacy
- group: commercial
  href: https://artifacts.apis.io/goin/terms/goin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goin/privacy/goin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goin/eligibility/goin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/goin/data-license/goin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goin-data-license.yml
created: '2026-07-17'
description: Goin is a European consumer fintech platform, backed by Anthemis and based in Barcelona, Spain, that helps more than 700,000 users across Europe grow their money and spend less. The app bundles automated savings (fixed daily, weekly or monthly rules and goal-based portfolios), investing, buying and selling of cryptocurrencies, cashback and rewards at hundreds of online and physical stores, gift cards and coupons, and a browser extension that surfaces discounts while shopping. Bank accounts are connected securely under Europe's PSD2 open banking regulation, and a referral program rewards users for inviting friends. Goin is a business-to-consumer mobile product distributed through the Apple App Store and Google Play; it does not publish a public developer program, API, or documentation surface. This API Evangelist profile tracks Goin as a portfolio lead and captures its public web, help, and legal presence.
image: https://cdn.prod.website-files.com/652d25c1e51ee095a85c4093/655b2df4fcfcd23afce2bf59_Frame%20427320154.jpg
layout: provider
modified: '2026-07-19'
name: Goin
nav: Providers
network: true
overview: 'Goin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Savings, and Investing.


  Goin''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 29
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
    artifact_dirs: 9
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
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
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
screenshot: https://apis.io/screenshots/goin/goin-2026-07-25T220013.png
security:
- kind: domain-security
  name: Goin Domain Security
  slug: goin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goin
tags:
- Company
- Fintech
- Personal Finance
- Savings
- Investing
- Cryptocurrency
- Cashback
- Rewards
- Open Banking
- PSD2
- Consumer App
- Europe
- Spain
website: https://www.goin.app/
---
