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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cega-fi/cega-sdk-evm/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/cega-fi/cega-sdk-evm/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.cega.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.cega.fi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cega-fi
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/cega-fi/cega-sdk-evm/blob/main/documentation/v1.md
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cega-fi/cega-sdk-evm
- group: build
  href: https://artifacts.apis.io/cega/packages/cega-packages.yml
  title: ''
  type: Packages
  url: packages/cega-packages.yml
- group: build
  href: https://artifacts.apis.io/cega/packages/cega-packages.yml
  title: ''
  type: SDKs
  url: packages/cega-packages.yml
- group: agent
  href: https://artifacts.apis.io/cega/llms/cega-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cega-llms.txt
- group: auth
  href: https://artifacts.apis.io/cega/security/cega-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cega-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cega/terms/cega-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cega-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cega/data-license/cega-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cega-data-license.yml
created: '2026-07-17'
description: 'Cega is a decentralized exotic derivatives protocol building on-chain structured products for investors: exotic options such as Fixed Coupon Notes (pure options and bond + options) and Dual Currency Swaps that generate yield with built-in downside protection. Cega is live on Ethereum Mainnet and Arbitrum One (EVM) and on Solana, and exposes its protocol to developers through first-party TypeScript SDKs on npm (@cega-fi) plus a GraphQL subgraph rather than a hosted REST API. Backed by Pantera Capital and surfaced into the API Evangelist network from its VC portfolio.'
image: https://avatars.githubusercontent.com/u/97279340?v=4
layout: provider
modified: '2026-07-18'
name: Cega
nav: Providers
network: true
overview: 'Cega is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Derivatives, and Options.


  Cega''s developer surface includes documentation and 12 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.91
      facet: regulatory
      mean: 20.6
      score: 7.9
      weight: 0.15
    - against: base
      contribution: -1.16
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cega Domain Security
  slug: cega-domain-security
  summary_line: DMARC
slug: cega
tags:
- Company
- Cryptocurrency
- DeFi
- Derivatives
- Options
- Structured Products
- Blockchain
- Solana
- Ethereum
- SDK
website: https://www.cega.fi/
---
