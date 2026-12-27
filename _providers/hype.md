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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hype/llms/hype-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hype-llms.txt
- group: other
  href: https://artifacts.apis.io/hype/hosts/hype-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hype-hosts.yml
- group: other
  href: https://artifacts.apis.io/hype/vendors/hype-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hype-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hype/security/hype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hype-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hype.meme/
- group: docs
  title: ''
  type: Documentation
  url: https://hype.meme/guides
- group: operate
  title: ''
  type: Support
  url: https://hype.meme/help
- group: operate
  title: ''
  type: Contact
  url: https://hype.meme/contact
- group: start
  title: ''
  type: SignUp
  url: https://hype.meme/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hype.meme/toc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hype.meme/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/HypeHQ
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/CTdvQEnyDv
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/app/apple-store/id6477802830
created: '2026-12-16'
description: Hype is a consumer onchain trading app, operated by Hypeshot, Inc. and backed by Y Combinator, for discovering memecoins and other tokens across Solana, Ethereum, Base and more, tracking onchain wallets, paper trading, and trading supported spot and perpetual futures markets on the web or iOS. Its site publishes trading guides, a learn library, a help center, product disclosures and a leaderboard; no public developer API or API documentation was found on hype.meme.
image: https://hype.meme/hype-logo.png
layout: provider
modified: '2026-12-16'
name: Hype
nav: Providers
network: true
overview: 'Hype is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Onchain, and Meme Coins.


  Hype''s developer surface includes documentation, support, signup flow, and 11 more developer resources.'
plans:
- name: Hype Plans Pricing
  plan_count: 0
  slug: hype-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Hype Rate Limits
  slug: hype-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hype Domain Security
  slug: hype-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hype
tags:
- Company
- Cryptocurrency
- Trading
- Onchain
- Meme Coins
- Wallet Tracking
- Perpetual Futures
- Mobile App
website: https://hype.meme/
---
