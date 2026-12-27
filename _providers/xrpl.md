---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    mcp_server: platform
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: JSON-RPC interface to the XRP Ledger mainnet for querying accounts, transactions, ledgers, order books, AMM pools, NFTs, and server info. Served by community-run public rippled and Clio nodes.
  name: XRPL JSON-RPC API (Mainnet)
  slug: xrpl-json-rpc-api-mainnet
- description: WebSocket interface to the XRP Ledger mainnet supporting all JSON-RPC methods plus real-time subscriptions for ledger closes, transactions, account activity, order book updates, and payment path findi
  name: XRPL WebSocket API (Mainnet)
  slug: xrpl-websocket-api-mainnet
- description: JSON-RPC interface to the XRP Ledger Altnet testnet for development and testing. Supports the same method set as mainnet. Testnet XRP has no monetary value and can be obtained via the XRPL faucet.
  name: XRPL JSON-RPC API (Testnet)
  slug: xrpl-json-rpc-api-testnet
- description: WebSocket interface to the XRP Ledger Altnet testnet for development and testing. Supports real-time subscriptions identical to mainnet WebSocket API.
  name: XRPL WebSocket API (Testnet)
  slug: xrpl-websocket-api-testnet
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/xrpl/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/xrpl/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xrpl/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.xrpl.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/XRPLF/rippled/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/XRPLF/rippled/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/XRPLF/rippled/blob/develop/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/XRPLF/rippled/blob/develop/CONTRIBUTING.md
- group: commercial
  title: ISC
  type: License
  url: https://github.com/XRPLF/rippled/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/xrpl/security/xrpl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrpl-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XRPLF
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/XRPLF/rippled
- group: docs
  title: ''
  type: Documentation
  url: https://xrpl.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://xrpl.org/docs/tutorials/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://xrpl.org/blog/
- group: company
  title: ''
  type: Blog
  url: https://xrpl.org/blog/
- group: operate
  title: ''
  type: Community
  url: https://xrpl.org/community
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sfX3ERAMjH
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripple.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ripple.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://livenet.xrpl.org/
- group: other
  title: ''
  type: Explorer
  url: https://livenet.xrpl.org/
- group: other
  title: ''
  type: Faucet
  url: https://faucet.altnet.rippletest.net/accounts
- group: build
  title: ''
  type: SDKs
  url: https://xrpl.org/docs/references/client-libraries
- group: commercial
  href: https://artifacts.apis.io/xrpl/terms/xrpl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xrpl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xrpl/privacy/xrpl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xrpl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xrpl/eligibility/xrpl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xrpl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xrpl/ai-preferences/xrpl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xrpl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xrpl/data-license/xrpl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xrpl-data-license.yml
created: '2026-06-14'
description: The XRP Ledger (XRPL) is a decentralized, public blockchain with fast settlement and low transaction costs. It provides HTTP/WebSocket JSON-RPC APIs for querying accounts, transactions, ledgers, order books, payment channels, and network statistics. Developers can connect to community-run public servers on mainnet, testnet, and devnet without authentication for most operations.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://xrpl.org/img/xrp-ledger-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at xrpl.org over HTTP; 6 tools listed.
  name: XRP Ledger MCP Server
  slug: xrpl
modified: '2026-06-14'
name: XRP Ledger
nav: Providers
network: true
overview: 'XRP Ledger is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, XRP, Cryptocurrency, DeFi, and Ledger.


  XRP Ledger''s developer surface includes documentation, getting-started guide, changelog, engineering blog, and 25 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 14
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: base
      contribution: 6.14
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.77
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 80.0
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 85.0
  previous_composite: 29.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xrpl/xrpl-2026-06-20T201721.png
security:
- kind: domain-security
  name: XRP Ledger Domain Security
  slug: xrpl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: xrpl
tags:
- Blockchain
- XRP
- Cryptocurrency
- DeFi
- Ledger
- Web3
website: https://www.xrpl.org/
---
