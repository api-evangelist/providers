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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://saffron.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saffron.finance
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.saffron.finance/introduction/index.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saffron-finance
- group: company
  title: ''
  type: Blog
  url: https://medium.com/saffron-finance
- group: other
  title: ''
  type: Whitepaper
  url: https://docs.saffron.finance/whitepaper/saffron-fixed-income-vault.md
- group: operate
  title: ''
  type: Support
  url: https://docs.saffron.finance/introduction/community.md
- group: company
  title: ''
  type: Twitter
  url: https://x.com/saffron
- group: other
  title: ''
  type: Telegram
  url: https://t.me/saffronfinance
- group: agent
  href: https://artifacts.apis.io/saffron-finance/llms/saffron-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saffron-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/saffron-finance/security/saffron-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saffron-finance-domain-security.yml
created: '2026-07-17'
description: 'Saffron Finance is a decentralized peer-to-peer interest-rate risk adjustment protocol built on Ethereum. Underlying DeFi yield is transformed by a smart-contract vault system according to each user''s indicated risk preference, splitting deposits into senior (fixed-income, risk-averse) and junior (variable, risk-seeking) tranches across Uniswap V3 fixed-income vaults. The protocol is governed by the Saffron DAO and its SFI token, and was surfaced in the API Evangelist network as a portfolio company of Multicoin Capital in the crypto-web3 sector. Saffron is an on-chain protocol rather than a hosted web-API provider: its developer surface is Solidity smart contracts, published documentation, audits, and whitepapers rather than a REST/HTTP API.'
image: https://saffron.finance/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.saffron.finance over HTTP; 3 tools listed.
  name: Saffron Finance MCP Server
  slug: saffron-finance
modified: '2026-07-21'
name: Saffron Finance
nav: Providers
network: true
overview: 'Saffron Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DeFi, Yield, and Fixed Income.


  Saffron Finance''s developer surface includes documentation, getting-started guide, engineering blog, support, and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 27.9
    discoverability: 51.7
    operational_transparency: 4.8
  previous_composite: 9.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saffron-finance/saffron-finance-2026-09-02T154252.png
security:
- kind: domain-security
  name: Saffron Finance Domain Security
  slug: saffron-finance-domain-security
  summary_line: TLSv1.3 · HSTS
slug: saffron-finance
tags:
- Company
- Web3
- DeFi
- Yield
- Fixed Income
- Vault
- Ethereum
- Smart Contracts
- Governance
- Cryptocurrency
website: https://saffron.finance
---
