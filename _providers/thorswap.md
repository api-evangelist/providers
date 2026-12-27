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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: THORSwap.finance is the flagship DEX interface to THORChain, NEAR Intents, Maya Protocol and Chainflip, allowing anyone to trade native assets in a decentralized manner, earn yield, stake, provide liq
  name: THORSwap API
  slug: thorswap-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/thorswap/security/thorswap-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/thorswap-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/thorswap/llms/thorswap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thorswap-llms.txt
- group: auth
  href: https://artifacts.apis.io/thorswap/well-known/thorswap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thorswap-security.txt
- group: auth
  href: https://artifacts.apis.io/thorswap/well-known/thorswap-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thorswap-app-security.txt
- group: agent
  href: https://artifacts.apis.io/thorswap/well-known/thorswap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thorswap-well-known.yml
- group: other
  href: https://artifacts.apis.io/thorswap/hosts/thorswap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thorswap-hosts.yml
- group: other
  href: https://artifacts.apis.io/thorswap/vendors/thorswap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thorswap-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thorswap.finance/terms
- group: docs
  title: ''
  type: Documentation
  url: https://dev.thorswap.finance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thorswap
- group: auth
  href: https://artifacts.apis.io/thorswap/security/thorswap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thorswap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thorswap/security/thorswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thorswap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thorswap.finance/
coverage:
  checked: '2026-11-16'
  detail: The main site returns a JavaScript shell and the documentation pages are only available as rendered markdown without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://thorswap.finance/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: THORSwap is a leading multi-chain decentralized exchange aggregator powered by SwapKit. It offers a DEX interface for cross-chain protocols, supports token swaps across multiple blockchains, provides a portfolio dashboard, and includes features like brand assets, tutorials, and community support. The platform aims to simplify DeFi trading and expand accessibility across ecosystems.
image: https://thorswap.finance/og-image-thorswap.jpg
layout: provider
modified: '2026-11-16'
name: THORSwap
nav: Providers
network: true
overview: 'THORSwap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Decentralized Exchange, Multi-Chain, Swap Kit, and Cryptocurrency.


  THORSwap''s developer surface includes documentation and 12 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.6
      score: 12.6
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: THORSwap Domain Security
  slug: thorswap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: THORSwap Vulnerability Disclosure
  slug: thorswap-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thorswap
tags:
- DeFi
- Decentralized Exchange
- Multi-Chain
- Swap Kit
- Cryptocurrency
website: https://thorswap.finance/
---
