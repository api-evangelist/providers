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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.unisub.io/rss/
- group: company
  title: ''
  type: Website
  url: https://unisub.io
- group: company
  title: ''
  type: Blog
  url: https://blog.unisub.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://unisub.io/pricing
- group: auth
  title: ''
  type: Security
  url: https://unisub.io/security
- group: operate
  title: FAQ
  type: Support
  url: https://unisub.io/faq
- group: start
  title: Merchant App
  type: Login
  url: https://app.unisub.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unisub-io
- group: docs
  href: https://artifacts.apis.io/unisub-llc/graphql/unisub-llc-graphql.md
  title: ''
  type: GraphQL
  url: graphql/unisub-llc-graphql.md
- group: design
  href: https://artifacts.apis.io/unisub-llc/data-model/unisub-llc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unisub-llc-data-model.yml
- group: design
  href: https://artifacts.apis.io/unisub-llc/components/unisub-llc-components.yml
  title: ''
  type: Components
  url: components/unisub-llc-components.yml
- group: agent
  href: https://artifacts.apis.io/unisub-llc/llms/unisub-llc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unisub-llc-llms.txt
- group: auth
  href: https://artifacts.apis.io/unisub-llc/security/unisub-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unisub-llc-domain-security.yml
created: '2026-07-17'
description: UniSub is a recurring crypto-payments platform that lets merchants accept automated on-chain subscriptions and deposits directly from customer wallets (MetaMask, WalletConnect, Coinbase Wallet) in USDT, USDC, DAI, WBTC, WETH and other ERC20/Polygon tokens across EVM-compatible chains. Subscriptions are executed by audited smart contracts, and merchants integrate through an embeddable payment widget, checkout links, or per-merchant API/webhooks, with a hosted dashboard for subscribers and analytics. A 500 Global portfolio company based in Batumi, Georgia, UniSub also publishes its SubscriptionApp smart contracts and a The Graph subgraph on GitHub.
graphqls:
- description: 'generated: ''2026-07-21'''
  name: UniSub Subscription-App Subgraph (GraphQL)
  slug: unisub-llc-graphql
image: https://app.unisub.io/assets/unisub-logo-vertical.svg
layout: provider
modified: '2026-10-06'
name: Unisub
nav: Providers
network: true
overview: 'Unisub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cryptocurrency, Subscription, and Recurring Billing.


  Unisub''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unisub-llc/unisub-llc-2026-09-02T164912.png
security:
- kind: domain-security
  name: Unisub Domain Security
  slug: unisub-llc-domain-security
  summary_line: DMARC
slug: unisub-llc
tags:
- Company
- Payments
- Cryptocurrency
- Subscription
- Recurring Billing
- Web3
- Blockchain
website: https://unisub.io
---
