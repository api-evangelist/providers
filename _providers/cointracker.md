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
  url: https://www.cointracker.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.cointracker.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coin-tracker
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cointracker.io/
- group: build
  href: https://artifacts.apis.io/cointracker/packages/cointracker-packages.yml
  title: ''
  type: Packages
  url: packages/cointracker-packages.yml
- group: build
  href: https://artifacts.apis.io/cointracker/packages/cointracker-packages.yml
  title: ''
  type: SDKs
  url: packages/cointracker-packages.yml
- group: design
  href: https://artifacts.apis.io/cointracker/lifecycle/cointracker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cointracker-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cointracker/security/cointracker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cointracker-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cointracker/llms/cointracker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cointracker-llms.txt
created: '2026-07-17'
description: CoinTracker is a cryptocurrency portfolio tracker and crypto tax software that connects a user's exchange accounts and blockchain wallets to automatically track holdings, calculate cost basis and capital gains, and generate tax reports and IRS forms. It supports a large catalog of exchanges, wallets, and cryptocurrencies, and offers tax-loss harvesting, performance tracking, and integrations with consumer tax-filing products. For developers and partners, CoinTracker publishes a first-party JavaScript SDK (@cointracker/tax-kit) for supplying cost-basis data; its core HTTP API is offered through enterprise and partner integrations rather than a self-serve public developer program. This profile was surfaced as a VC-portfolio lead and enriched by the API Evangelist pipeline from publicly discoverable surfaces (npm, GitHub, status page, DNS/TLS).
image: https://avatars.githubusercontent.com/u/39571539?v=4
layout: provider
modified: '2026-10-06'
name: CoinTracker
nav: Providers
network: true
overview: 'CoinTracker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Tax, Portfolio Tracking, and Fintech.


  CoinTracker''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cointracker/cointracker-2026-07-25T210039.png
security:
- kind: domain-security
  name: CoinTracker Domain Security
  slug: cointracker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cointracker
tags:
- Company
- Cryptocurrency
- Tax
- Portfolio Tracking
- Fintech
- Accounting
- Blockchain
website: https://www.cointracker.io/
---
