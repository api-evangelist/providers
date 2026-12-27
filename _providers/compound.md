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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for querying Compound Finance v2 protocol data via The Graph subgraph, including markets, accounts, borrows, repays, liquidations, and token transfers.
  name: Compound Finance GraphQL API
  slug: compound-finance-graphql-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://compound.finance
- group: auth
  href: https://artifacts.apis.io/compound/security/compound-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compound-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compound/security/compound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compound-domain-security.yml
created: '2026-06-14'
description: Compound is a decentralized, blockchain-based protocol that allows users to lend and borrow cryptocurrencies (DeFi lending protocol) built on Ethereum.
graphqls:
- description: Compound Finance is a decentralized, blockchain-based DeFi lending protocol built on Ethereum. It allows users to supply assets to earn interest or borrow assets against supplied collateral. The proto
  name: Compound Finance GraphQL API
  slug: compound-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/compound.png
layout: provider
modified: '2026-09-16'
name: Compound Finance
nav: Providers
network: true
overview: Compound Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Lending, Borrowing, Ethereum, and Blockchain.
random_paper: 29
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.39
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compound/compound-2026-06-20T174841.png
security:
- kind: domain-security
  name: Compound Finance Domain Security
  slug: compound-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Compound Finance Vulnerability Disclosure
  slug: compound-vulnerability-disclosure
  summary_line: no policy recorded
slug: compound
tags:
- DeFi
- Lending
- Borrowing
- Ethereum
- Blockchain
- Finance
- Cryptocurrency
website: https://compound.finance
---
