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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hyperliquid Wallet Data API providing wallet activity and analytics.
  name: WalletFollow API
  slug: walletfollow-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/walletfollow-ai/llms/walletfollow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walletfollow-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/walletfollow-ai/hosts/walletfollow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/walletfollow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/walletfollow-ai/vendors/walletfollow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/walletfollow-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://walletfollow.ai/news
- group: start
  title: ''
  type: Login
  url: https://walletfollow.ai/login
- group: auth
  href: https://artifacts.apis.io/walletfollow-ai/security/walletfollow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walletfollow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walletfollow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://walletfollow.ai/api
- group: commercial
  title: ''
  type: Pricing
  url: https://walletfollow.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walletfollow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://walletfollow.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://walletfollow.ai/blog
coverage:
  checked: '2026-11-28'
  detail: API documentation page loads a JavaScript app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://walletfollow.ai/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WalletFollow provides a Hyperliquid wallet tracking and copy‑trading platform that lets users monitor wallet activity, explore trading strategies, and build watchlists. The service offers real‑time analytics, portfolio copying, AI‑driven insights, and a public API for developers to integrate wallet data into their applications. It aims to make crypto wallet research accessible and actionable for traders and analysts.
layout: provider
modified: '2026-11-28'
name: WalletFollow
nav: Providers
network: true
overview: 'WalletFollow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cryptocurrency, Wallets, and Analytics.


  WalletFollow''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: WalletFollow Domain Security
  slug: walletfollow-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: walletfollow-ai
tags:
- Company
- Fintech
- Cryptocurrency
- Wallets
- Analytics
- Copy Trading
website: https://walletfollow.ai/
---
