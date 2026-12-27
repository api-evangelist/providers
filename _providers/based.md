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
  url: https://based.one/
- group: docs
  title: ''
  type: Documentation
  url: https://basedapp.gitbook.io/docs
- group: operate
  title: ''
  type: Support
  url: https://basedapp.gitbook.io/docs/guides-and-faq/faqs
- group: company
  title: ''
  type: Blog
  url: https://based.one/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://based.one/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://based.one/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://based.one/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/basedapp
- group: agent
  href: https://artifacts.apis.io/based/llms/based-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/based-llms.txt
- group: auth
  href: https://artifacts.apis.io/based/security/based-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/based-domain-security.yml
- group: other
  href: https://artifacts.apis.io/based/privacy/based-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/based-privacy-policy.yml
created: '2026-07-17'
description: Based is a consumer crypto super app built on Hyperliquid that unifies trading, prediction markets, and real-world payments in a single self-custody account. Users trade spot and perpetual futures with sub-second execution and deep liquidity, speculate on prediction markets, and spend crypto from Solana, Arbitrum, and Polygon at 70+ million Visa merchants across 160+ countries via Based debit cards, including the premium Gold+ card. BasedCloud lets partners spin up white-label Hyperliquid trading frontends (web, mobile, desktop, Telegram), and a three-tiered affiliate program amplifies Hyperliquid referral fees. Based is backed by Pantera Capital, Coinbase Ventures, Hashed, Ethena, and Spartan Group. It publishes consumer product docs on GitBook and an agent-oriented llms.txt index, but exposes no public developer API of its own — programmatic trading runs on the underlying Hyperliquid API.
image: https://based.one/og-image-card-2.png
layout: provider
modified: '2026-07-18'
name: Based
nav: Providers
network: true
overview: 'Based is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Payments, and Prediction Markets.


  Based''s developer surface includes documentation, support, engineering blog, pricing, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/based/based-2026-07-25T202418.png
security:
- kind: domain-security
  name: Based Domain Security
  slug: based-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: based
tags:
- Company
- Cryptocurrency
- Trading
- Payments
- Prediction Markets
- Hyperliquid
- Web3
- Debit Cards
- Self-Custody
website: https://based.one/
---
