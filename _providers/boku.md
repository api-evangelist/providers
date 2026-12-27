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
api_count: 1
apis:
- description: Boku Direct is Boku's payment gateway API for accepting local payment methods — mobile wallets, account-to-account transfers, and direct carrier billing — with support for one-off charges, subscriptio
  name: Boku Direct - Payment Gateway API
  slug: boku-direct-payment-gateway-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.boku.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.boku.com/feed/
- group: auth
  href: https://artifacts.apis.io/boku/security/boku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boku-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/boku/security/boku-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boku-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.boku.com/boku-bug-bounty-program
- group: company
  title: ''
  type: Website
  url: https://www.boku.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.boku.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.boku.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.boku.com/json/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.boku.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.boku.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boku.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boku.com/payments-privacy-notice
- group: agent
  href: https://artifacts.apis.io/boku/llms/boku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boku-llms.txt
- group: commercial
  href: https://artifacts.apis.io/boku/terms/boku-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boku-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boku/privacy/boku-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boku-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boku/eligibility/boku-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boku-eligibility.yml
created: '2026-07-17'
description: Boku is a global mobile payments network that connects digital merchants to more than 200 local payment methods — mobile wallets, real-time account-to-account bank transfers, and direct carrier billing — across 70+ countries, reaching over 7 billion payment accounts. Through its Boku Direct payment gateway API, merchants such as Epic Games, Google, Meta, Microsoft, Netflix, Sony, Spotify, and Tencent accept local payments, run subscriptions, and settle globally. Boku processes over $9 billion in payments annually and is publicly traded on the London Stock Exchange (LON:BOKU).
image: https://developer.boku.com/json/static/images/boku-logo.png
layout: provider
modified: '2026-10-06'
name: Boku
nav: Providers
network: true
overview: 'Boku is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Mobile Payments, Carrier Billing, and Digital Wallet.


  Boku''s developer surface includes engineering blog, documentation, API reference, support, and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    base: 17.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boku/boku-2026-07-25T203528.png
security:
- kind: domain-security
  name: Boku Domain Security
  slug: boku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boku Vulnerability Disclosure
  slug: boku-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: boku
tags:
- Company
- Payments
- Mobile Payments
- Carrier Billing
- Digital Wallet
- Local Payment Methods
- Subscription
- Fintech
website: https://www.boku.com
---
