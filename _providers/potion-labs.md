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
- group: auth
  href: https://artifacts.apis.io/potion-labs/security/potion-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/potion-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://potion.fi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ntropika-Labs
- group: company
  title: ''
  type: Blog
  url: https://potion.fi/category/blogging/
created: '2026-07-17'
description: Potion Labs (which rebranded its engineering org to Ntropika Labs) is a decentralized finance team behind Potion Finance / Potion Protocol, an on-chain risk-management and options platform on Ethereum. Potion is a "perfectly priced put AMM" — a decentralized put-option / DeFi insurance marketplace where liquidity providers earn yield by selling downside protection through a proprietary bonding curve based on the Kelly Criterion, while buyers get automated routing to the best price across independent liquidity providers. The protocol is delivered as Solidity smart contracts with TypeScript/Vue frontends rather than a hosted REST API. Backed by Polychain Capital. This profile was surfaced from Polychain's portfolio and enriched from the team's public GitHub org and website; the project appears largely dormant (contracts deployed to the deprecated Ropsten testnet, and potion.fi now serves a DeFi blog).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/potion-labs.png
layout: provider
modified: '2026-07-20'
name: Potion Labs
nav: Providers
network: true
overview: 'Potion Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Options, Smart Contracts, and Ethereum.


  Potion Labs'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 16.6
      score: 0.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/potion-labs/potion-labs-2026-09-02T151830.png
security:
- kind: domain-security
  name: Potion Labs Domain Security
  slug: potion-labs-domain-security
  summary_line: TLSv1.3
slug: potion-labs
tags:
- Company
- DeFi
- Options
- Smart Contracts
- Ethereum
- Web3
- Risk Management
- Insurance
- Blockchain
website: https://potion.fi/
---
