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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://kyash.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.kyash.co/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.kyash.co/feed
- group: operate
  title: ''
  type: Support
  url: https://help.kyash.co/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.kyash.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kyash
- group: commercial
  title: ''
  type: Pricing
  url: https://kyash.co/biz/payout
- group: start
  title: ''
  type: SignUp
  url: https://kyash.co/biz/payout/inquiry
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kyash.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kyash.co/legal/policy/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://kyash.co/legal/policy/security
- group: auth
  href: https://artifacts.apis.io/kyash/security/kyash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kyash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kyash/security/kyash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyash-domain-security.yml
- group: design
  href: https://artifacts.apis.io/kyash/lifecycle/kyash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kyash-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://kyash.co/news/maintenance
- group: build
  href: https://artifacts.apis.io/kyash/packages/kyash-packages.yml
  title: ''
  type: Packages
  url: packages/kyash-packages.yml
- group: agent
  href: https://artifacts.apis.io/kyash/llms/kyash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kyash-llms.txt
- group: company
  title: ''
  type: News
  url: https://kyash.co/news/press-release
- group: other
  title: ''
  type: Company
  url: https://kyash.co/company
- group: company
  title: ''
  type: Careers
  url: https://kyash.co/recruit
- group: operate
  title: ''
  type: ContactUs
  url: https://kyash.co/contact
- group: other
  href: https://artifacts.apis.io/kyash/privacy/kyash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kyash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kyash/compliance/kyash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kyash-compliance.yml
created: '2026-07-17'
description: 'Kyash Inc. (株式会社Kyash) is a Tokyo-based fintech founded in 2015 that operates a consumer mobile wallet and Visa prepaid card in Japan, covering charging, peer-to-peer transfers, shared accounts, buy-now-pay-later, personal finance management, and contactless payment through Apple Pay, Google Pay, and Samsung Pay. Kyash is a registered Funds Transfer Service Provider (Kanto Local Finance Bureau No. 00082) and a third-party Prepaid Payment Instrument Issuer (No. 00698), and is ISO/IEC 27001:2022, PCI DSS, and TRUSTe certified. Its business-facing product is Kyash Payout, a mass payout service that sends funds to Japanese domestic bank accounts or Kyash wallets at a flat 50 yen per transfer, integrated either by Zengin/CSV file upload or by direct API integration including a balance API. Kyash previously sold Kyash Direct, an API-based Visa card issuer processing platform launched in 2019. All API access is sales-gated: Kyash publishes no developer portal, API reference, specification,
  SDK, or sandbox.'
image: https://cdn.prod.website-files.com/5db15c3bca3871afff172c17/5e999e9506f3ea01ffabcdbb_kyash_logo_symbol_blue.png
layout: provider
modified: '2026-07-25'
name: Kyash
nav: Providers
network: true
overview: 'Kyash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Payments, Fintech, and Digital Wallet.


  Kyash''s developer surface includes engineering blog, support, pricing, signup flow, product news, and 18 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyash/kyash-2026-07-25T224346.png
security:
- kind: domain-security
  name: Kyash Domain Security
  slug: kyash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kyash Trust Center
  slug: kyash-trust-center
  summary_line: ISO/IEC 27001:2022, PCI DSS, TRUSTe
slug: kyash
tags:
- Company
- Financial Services
- Payments
- Fintech
- Digital Wallet
- Prepaid Cards
- Money Transfer
- Payouts
- Japan
- Visa
website: https://kyash.co/
---
