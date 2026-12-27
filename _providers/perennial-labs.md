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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://perennial.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.perennial.finance
- group: docs
  title: ''
  type: APIReference
  url: https://docs.perennial.finance/building-on-perennial/frontend-and-client-integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.perennial.finance/building-on-perennial/before-integrating
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/equilibria-xyz
- group: build
  href: https://artifacts.apis.io/perennial-labs/packages/perennial-labs-packages.yml
  title: ''
  type: Packages
  url: packages/perennial-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/perennial-labs/packages/perennial-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/perennial-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/perennial-labs/llms/perennial-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perennial-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/perennial-labs/lifecycle/perennial-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perennial-labs-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/perennial-labs/security/perennial-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perennial-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/perennial-labs/security/perennial-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perennial-labs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.perennial.finance/security/audits-and-bug-bounty.md
created: '2026-07-17'
description: Perennial is an on-chain (EVM) perpetual-derivatives protocol — a composable, fully on-chain primitive for permissionless perpetual markets, liquidity provisioning (LPs up to 50x), vaults, collateral accounts, and intent-based order flow with off-chain solvers. Built by Equilibria and backed by Polychain, its developer surface is Solidity smart contracts (MultiInvoker batching) plus first-party TypeScript and Python SDKs and a subgraph, rather than a hosted REST API. The v2 protocol has been audited by Zellic and Sherlock and runs an Immunefi bug-bounty program (up to $500k). The hosted application (perennial.finance) has since been sunset, but the protocol contracts, documentation, and SDKs remain published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perennial-labs.png
layout: provider
modified: '2026-07-20'
name: Perennial Labs
nav: Providers
network: true
overview: 'Perennial Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defi Derivatives, DeFi, Perpetuals, and Derivatives.


  Perennial Labs'' developer surface includes documentation, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 20.6
      score: 13.7
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.92
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perennial-labs/perennial-labs-2026-09-02T151040.png
security:
- kind: domain-security
  name: Perennial Labs Domain Security
  slug: perennial-labs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Perennial Labs Vulnerability Disclosure
  slug: perennial-labs-vulnerability-disclosure
  summary_line: disclosure policy published
slug: perennial-labs
tags:
- Company
- Defi Derivatives
- DeFi
- Perpetuals
- Derivatives
- Blockchain
- Ethereum
- Trading
- Web3
- SDK
website: https://perennial.finance
---
