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
api_count: 1
apis:
- description: Hosted GraphQL subgraph (The Graph Protocol) indexing the RAI/GEB on-chain contracts on Ethereum mainnet. Query SAFEs, collateral, system state, redemption rate, and historical data by block. Read-onl
  name: Reflexer RAI Subgraph (GraphQL)
  slug: reflexer-rai-subgraph-graphql
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://reflexer.finance/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reflexer.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reflexer.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reflexer.finance/geb-js/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reflexer.finance/geb-js/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reflexer-labs
- group: company
  title: ''
  type: Blog
  url: https://medium.com/reflexer-labs
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/AXwXHGsTaJ
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reflexer.finance/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.reflexer.finance
- group: other
  title: ''
  type: Whitepaper
  url: https://github.com/reflexer-labs/whitepapers/blob/master/English/rai-english.pdf
- group: build
  href: https://artifacts.apis.io/reflexer/packages/reflexer-packages.yml
  title: ''
  type: Packages
  url: packages/reflexer-packages.yml
- group: build
  href: https://artifacts.apis.io/reflexer/packages/reflexer-packages.yml
  title: ''
  type: SDKs
  url: packages/reflexer-packages.yml
- group: agent
  href: https://artifacts.apis.io/reflexer/llms/reflexer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reflexer-llms.txt
- group: design
  href: https://artifacts.apis.io/reflexer/conventions/reflexer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reflexer-conventions.yml
- group: agent
  href: https://artifacts.apis.io/reflexer/well-known/reflexer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reflexer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/reflexer/security/reflexer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflexer-domain-security.yml
- group: other
  href: https://artifacts.apis.io/reflexer/privacy/reflexer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reflexer-privacy-policy.yml
created: '2026-07-17'
description: 'Reflexer Labs builds RAI, a decentralized, non-pegged stable asset backed by ETH on Ethereum. Rather than tracking the US dollar, RAI uses an on-chain PID controller and algorithmic redemption rate to achieve relative price stability. The protocol is built on GEB, Reflexer''s open-source framework of smart contracts for SAFEs (collateralized debt positions), liquidations, auctions, oracles, and governance minimization. Developers integrate via the geb.js (JavaScript/TypeScript) and pyflex (Python) SDKs and query protocol state through a hosted GraphQL subgraph (The Graph Protocol). Sector: crypto / DeFi stablecoins.'
image: https://reflexer.finance/
layout: provider
modified: '2026-07-21'
name: Reflexer
nav: Providers
network: true
overview: 'Reflexer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Stablecoins, and Ethereum.


  Reflexer''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 20.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reflexer/reflexer-2026-09-02T153229.png
security:
- kind: domain-security
  name: Reflexer Domain Security
  slug: reflexer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reflexer
tags:
- Company
- Cryptocurrency
- DeFi
- Stablecoins
- Ethereum
- GraphQL
- Smart Contracts
website: https://reflexer.finance/
---
