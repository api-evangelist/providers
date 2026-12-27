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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.teller.org/rss/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/teller-protocol/teller-protocol-v2/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/teller-protocol/teller-protocol-v2/blob/develop/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.teller.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teller.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teller-protocol
- group: company
  title: ''
  type: Blog
  url: https://medium.com/teller-finance
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/teller-protocol/teller-protocol-v2
- group: build
  href: https://artifacts.apis.io/teller-finance/packages/teller-finance-packages.yml
  title: ''
  type: Packages
  url: packages/teller-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/teller-finance/packages/teller-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/teller-finance-packages.yml
- group: design
  href: https://artifacts.apis.io/teller-finance/components/teller-finance-components.yml
  title: ''
  type: Components
  url: components/teller-finance-components.yml
- group: agent
  href: https://artifacts.apis.io/teller-finance/llms/teller-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teller-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/teller-finance/security/teller-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teller-finance-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teller-protocol/teller-borrow-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teller-protocol/teller-mcp
created: '2026-07-17'
description: Teller Finance (Teller Protocol) is a decentralized, multi-chain lending and borrowing protocol on Ethereum, Base, Arbitrum, Polygon, and BNB Chain. Borrowers take fixed-APR, time-based loans from isolated lending pools using their tokens as collateral, with no oracle-driven margin-call liquidations, through an open order-book of markets governed by the TellerV2 smart contract. The developer surface is on-chain (Solidity smart contracts) plus a GraphQL subgraph for read-side data and an embeddable Cash Advance widget (npm) that any dapp can drop into its front end - there is no hosted REST API, OAuth server, or API-key program; authentication is wallet-based. Teller was surfaced as a portfolio company of Bessemer Venture Partners and enriched here from its public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teller-finance.png
layout: provider
modified: '2026-10-06'
name: Teller Finance
nav: Providers
network: true
overview: 'Teller Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, DeFi, Lending, and Blockchain.


  Teller Finance''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    - against: base
      contribution: -1.11
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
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
    developer_ergonomics: 24.9
    discoverability: 55.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teller-finance/teller-finance-2026-09-02T162744.png
security:
- kind: domain-security
  name: Teller Finance Domain Security
  slug: teller-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: teller-finance
tags:
- Company
- Fintech
- DeFi
- Lending
- Blockchain
- Ethereum
- Smart Contracts
website: https://www.teller.org/
---
