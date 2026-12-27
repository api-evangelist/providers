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
    openapi_examples: documented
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
  score: 1.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://bitcoin.org
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bitcoin.org/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bitcoin.org/reference/rpc/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bitcoin.org/devguide/
- group: build
  title: ''
  type: Examples
  url: https://developer.bitcoin.org/examples/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitcoin
- group: auth
  href: https://artifacts.apis.io/bitcoin/security/bitcoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcoin-domain-security.yml
created: '2026-07-17'
description: Bitcoin is the original decentralized peer-to-peer digital currency and open-source protocol, first described in the 2008 whitepaper by Satoshi Nakamoto. It is not a company or a hosted commercial API; the reference implementation, Bitcoin Core, exposes a local JSON-RPC interface for node operators and application developers to query the blockchain, manage wallets, build and broadcast transactions, and interact with the peer-to-peer network. bitcoin.org and the developer documentation site at developer.bitcoin.org publish developer guides, an extensive RPC API command reference, worked examples, and reference material for building Bitcoin applications. This profile was seeded as a Ribbit Capital portfolio-sector lead and enriched from Bitcoin's public developer surface.
image: https://bitcoin.org/img/icons/opengraph.png
layout: provider
modified: '2026-07-18'
name: Bitcoin
nav: Providers
network: true
overview: 'Bitcoin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Bitcoin, and Digital Currency.


  Bitcoin''s developer surface includes documentation, API reference, getting-started guide, code examples, and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 12.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.66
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
    contract_quality: 7.8
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitcoin/bitcoin-2026-07-25T203139.png
security:
- kind: domain-security
  name: Bitcoin Domain Security
  slug: bitcoin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitcoin
tags:
- Company
- Cryptocurrency
- Blockchain
- Bitcoin
- Digital Currency
- Payments
- Open Source
- JSON-RPC
- Protocol
website: https://bitcoin.org
---
