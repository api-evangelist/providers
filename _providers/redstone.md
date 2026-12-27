---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: open
    cli: quarter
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public HTTP gateway that serves signed data packages and historical token prices aggregated by the RedStone oracle network. Read-only and unauthenticated; responses carry ECDSA signatures and the prov
  name: RedStone Cache / Price API
  slug: redstone-cache-price-api
- description: Production data-package gateway exposing the latest signed data packages per data-service (e.g. redstone-primary-prod) for the Pull model and SDK consumption.
  name: RedStone Oracle Gateway
  slug: redstone-oracle-gateway
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.redstone.finance/blog
- group: company
  title: ''
  type: Website
  url: https://www.redstone.finance
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.redstone.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redstone.finance
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redstone.finance/docs/category/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.redstone.finance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redstone-finance
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/redstone
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redstone.finance/documents/RedStone---Privacy-Policy.pdf
- group: build
  href: https://artifacts.apis.io/redstone/packages/redstone-packages.yml
  title: ''
  type: Packages
  url: packages/redstone-packages.yml
- group: build
  href: https://artifacts.apis.io/redstone/packages/redstone-packages.yml
  title: ''
  type: SDKs
  url: packages/redstone-packages.yml
- group: build
  href: https://artifacts.apis.io/redstone/cli/redstone-cli.yml
  title: ''
  type: CLI
  url: cli/redstone-cli.yml
- group: auth
  href: https://artifacts.apis.io/redstone/authentication/redstone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redstone-authentication.yml
- group: design
  href: https://artifacts.apis.io/redstone/conventions/redstone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redstone-conventions.yml
- group: design
  href: https://artifacts.apis.io/redstone/data-model/redstone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redstone-data-model.yml
- group: auth
  href: https://artifacts.apis.io/redstone/security/redstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redstone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/redstone/security/redstone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redstone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redstone/security/redstone-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/redstone-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/redstone/mcp/redstone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/redstone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/redstone/llms/redstone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redstone-llms.txt
- group: other
  href: https://artifacts.apis.io/redstone/privacy/redstone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redstone-privacy-policy.yml
created: '2026-07-17'
description: 'RedStone is a modular blockchain oracle infrastructure provider delivering tamper-proof price feeds and off-chain data to smart contracts across 100+ EVM and non-EVM networks. It aggregates data from 20+ centralized and decentralized exchanges, signs each data package with the provider''s key, and delivers it through three models: Pull (Core, on-demand data injected into a transaction via the EVM connector), Push (on-chain relayers that write prices to a feed contract), and a Hybrid ERC-7412 flow. RedStone also runs a public HTTP cache/gateway API for reading signed data packages and historical prices, publishes SDKs (TypeScript, Rust), chain connectors (EVM, Starknet, TON, Fuel, Radix, Casper), a CLI, and on-chain example contracts. It secures billions of dollars of value for 200+ DeFi protocols and supports Proof of Reserve and MEV-resistant (OEV) products.'
image: https://cdn.prod.website-files.com/67519197ce9eaef4601a6287/677f9f8bb6ae73e45b28a6fb_Variant2%20(3).png
layout: provider
modified: '2026-10-06'
name: RedStone
nav: Providers
network: true
overview: 'RedStone is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Blockchain, Oracle, and DeFi.


  RedStone''s developer surface includes engineering blog, documentation, getting-started guide, support, CLI, authentication, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 24.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 26.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redstone/redstone-2026-09-02T153202.png
security:
- kind: authentication
  name: RedStone Authentication
  slug: redstone-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: RedStone Domain Security
  slug: redstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RedStone Vulnerability Disclosure
  slug: redstone-vulnerability-disclosure
  summary_line: disclosure policy published
slug: redstone
tags:
- Company
- Infrastructure
- Blockchain
- Oracle
- DeFi
- Price Feeds
- Data
- Web3
- Smart Contracts
website: https://www.redstone.finance
---
