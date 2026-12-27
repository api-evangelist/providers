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
  type: Website
  url: https://www.joinkudos.com
- group: operate
  title: ''
  type: Support
  url: https://support.joinkudos.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://www.joinkudos.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.joinkudos.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinkudos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinkudos.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/kudos/well-known/kudos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kudos-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kudos/security/kudos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kudos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kudos/llms/kudos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kudos-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kudos/terms/kudos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kudos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kudos/privacy/kudos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kudos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kudos/eligibility/kudos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kudos-eligibility.yml
created: '2026-07-17'
description: Kudos is a consumer credit-card rewards and smart-shopping assistant operated by Kudos Technologies, Inc., founded in 2021 by Tikue Anazodo and Ahmad Ismail. Its browser extension and iOS/Android apps sit at online checkout and recommend which of a shopper's connected cards to use to maximize points, cash back, and card benefits. Kudos Boost pays cashback at 15,000+ stores, redeemable as Amazon gift cards or PayPal cash, and the product bundles free credit-score access, a wallet and credit-management hub, a best-card cheatsheet, weekly insights scores, a Dream Wallet planner, and an Explore card-comparison and Test Drive tool. Kudos is backed by QED Investors. As of July 2026 Kudos publishes no public developer API, developer portal, OpenAPI specification, or SDKs; its only machine-readable public surface is mobile app-association metadata at app.joinkudos.com.
image: https://cdn.prod.joinkudos.com/Promotional.jpg?v=1
layout: provider
modified: '2026-07-19'
name: Kudos
nav: Providers
network: true
overview: 'Kudos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Credit Cards, Rewards, and Cashback.


  Kudos'' developer surface includes support, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kudos/kudos-2026-07-25T224323.png
security:
- kind: domain-security
  name: Kudos Domain Security
  slug: kudos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kudos
tags:
- Company
- Credit
- Credit Cards
- Rewards
- Cashback
- Fintech
- Consumer Finance
- Personal Finance
- Browser Extension
- Shopping
website: https://www.joinkudos.com
---
