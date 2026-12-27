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
  url: https://jinglepay.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://jinglepay.com/blog/rss/
- group: auth
  href: https://artifacts.apis.io/jingle-pay/security/jingle-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jingle-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jinglepay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jinglepay.com/are/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jinglepay.com/are/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://jinglepay.com/are/en/contact
- group: commercial
  href: https://artifacts.apis.io/jingle-pay/terms/jingle-pay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jingle-pay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jingle-pay/privacy/jingle-pay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jingle-pay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jingle-pay/eligibility/jingle-pay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jingle-pay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jingle-pay/data-license/jingle-pay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jingle-pay-data-license.yml
created: '2026-07-17'
description: Jingle Pay is a DFSA-regulated (Dubai Financial Services Authority) digital financial services fintech headquartered in the UAE, offering an all-in-one mobile money account for cross-border remittances, peer-to-peer payments, real-time multi-currency exchange, and Mastercard-powered card payments. Founded and led by CEO Amir Fardghassemi, the company serves the UAE, Pakistan, Bahrain, and Canada, and reports having processed over $3.5 billion across 8M+ transactions to 150 countries for 1.5M+ unique senders. It is backed by strategic partners and investors including Bank Alfalah, MoneyGram, Mastercard, and 500 Global. Jingle Pay operates as a consumer mobile app (iOS and Android) and does not currently publish a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jingle-pay.png
layout: provider
modified: '2026-10-06'
name: Jingle Pay
nav: Providers
network: true
overview: 'Jingle Pay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Remittances, and Money Transfer.


  Jingle Pay''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jingle-pay/jingle-pay-2026-07-25T223200.png
security:
- kind: domain-security
  name: Jingle Pay Domain Security
  slug: jingle-pay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jingle-pay
tags:
- Company
- Fintech
- Payments
- Remittances
- Money Transfer
- Digital Wallet
- Financial Services
- MENA
website: https://jinglepay.com
---
