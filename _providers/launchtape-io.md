---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: full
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/launchtape-io/plans/launchtape-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchtape-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/launchtape-io/cli/launchtape-io-cli.yml
  title: ''
  type: CLI
  url: cli/launchtape-io-cli.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://launchtape.io/#terms
- group: design
  href: https://artifacts.apis.io/launchtape-io/lifecycle/launchtape-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/launchtape-io-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/launchtape-io/hosts/launchtape-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/launchtape-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchtape-io/vendors/launchtape-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/launchtape-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/launchtape-io/packages/launchtape-io-packages.yml
  title: ''
  type: SDKs
  url: packages/launchtape-io-packages.yml
- group: build
  href: https://artifacts.apis.io/launchtape-io/packages/launchtape-io-packages.yml
  title: ''
  type: Packages
  url: packages/launchtape-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/launchtape-io/security/launchtape-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchtape-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchtape.io/
- group: docs
  title: ''
  type: Documentation
  url: https://launchtape.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://launchtape.io/#buy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchtape.io/#terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchtape-io
created: '2026-12-25'
description: 'Launch Tape is a one-person Canadian data project that sells a frozen archive of Solana pump fun launch data recorded by its own on-chain recorders between Oct 3 and Nov 21, 2026: bonding-curve trades, the first 30 minutes of PumpSwap trades after graduation, top-20 holder snapshots, at-launch coin details, per-wallet daily activity and Meteora pool data, delivered as Parquet, JSON lines and CSV with a free sample and a data dictionary, plus a first-party Python package and CLI (launchtape) for loading, verifying and backtesting the files. There is no hosted API; an MCP server once listed in the MCP registry has been retired.'
image: https://launchtape.io/og-159.png
layout: provider
modified: '2026-12-25'
name: Launch Tape
nav: Providers
network: true
overview: 'Launch Tape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solana, Blockchain, Cryptocurrency, and Market Data.


  Launch Tape''s developer surface includes CLI, documentation, pricing, and 11 more developer resources.'
plans:
- name: Launch Tape Plans Pricing
  plan_count: 3
  slug: launchtape-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Launch Tape Rate Limits
  slug: launchtape-io-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 20.6
      score: 8.8
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Launch Tape Domain Security
  slug: launchtape-io-domain-security
  summary_line: TLSv1.3
slug: launchtape-io
tags:
- Company
- Solana
- Blockchain
- Cryptocurrency
- Market Data
- Datasets
- Meme Coins
- Python
website: https://launchtape.io/
---
