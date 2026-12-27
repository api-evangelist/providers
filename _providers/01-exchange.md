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
    operation_distinctiveness: false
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for 01 Exchange, now part of N1, documented at https://docs.01.xyz/reference/rest-api
  name: 01 Exchange API
  slug: 01-exchange-api-2
- description: 01 Exchange API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: 01 Exchange API
  slug: 01-exchange-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://01.xyz
- group: design
  href: https://artifacts.apis.io/01-exchange/rules/01-exchange-rules.yml
  title: ''
  type: Spectral
  url: rules/01-exchange-rules.yml
- group: design
  href: https://artifacts.apis.io/01-exchange/vocabulary/01-exchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/01-exchange-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/01-exchange/changelog/01-exchange-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/01-exchange-changelog.yml
- group: design
  href: https://artifacts.apis.io/01-exchange/conformance/01-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/01-exchange-conformance.yml
- group: other
  href: https://artifacts.apis.io/01-exchange/hosts/01-exchange-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/01-exchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/01-exchange/vendors/01-exchange-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/01-exchange-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.01.xyz/changelog/01
- group: docs
  title: ''
  type: APIReference
  url: https://docs.01.xyz/reference/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.n1.xyz/agents/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.01.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/01protocol
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/01protocol
- group: company
  title: ''
  type: Blog
  url: https://01exchange.medium.com/
- group: agent
  href: https://artifacts.apis.io/01-exchange/llms/01-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/01-exchange-llms.txt
- group: auth
  href: https://artifacts.apis.io/01-exchange/security/01-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/01-exchange-domain-security.yml
coverage:
  checked: '2026-12-19'
  detail: Documentation exists at https://docs.01.xyz/reference/rest-api but no machine‑readable OpenAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.01.xyz/reference/rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: '01 Exchange (01.xyz) was a full-suite decentralized derivatives exchange on Solana, offering cross-margined and cross-collateralized Perpetual Futures and Power Perpetuals (SQUOL) built on a fully on-chain Serum limit orderbook, with support for up to 100 markets and 50 collateral tokens and up to 20x leverage. It was surfaced as a portfolio company of multicoin-capital and added to the API Evangelist network for enrichment. The people and product behind 01 are now part of N1 (app.n1.xyz), where trading, points, and rewards have migrated. This profile captures 01 Exchange''s historical developer surface: the TypeScript, Python, and Rust SDKs and on-chain program interface published by the Zero One Global Foundation (github.com/01protocol).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/01-exchange.png
layout: provider
modified: '2026-07-17'
name: 01 Exchange
nav: Providers
network: true
overview: '01 Exchange is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Decentralized Finance, Solana, and Derivatives.


  The 01 Exchange catalog on APIs.io includes 1 Spectral governance ruleset.


  01 Exchange''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: 01 Exchange API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: 01-exchange-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.28
      facet: regulatory
      mean: 20.6
      score: 5.4
      weight: 0.15
    base: 20.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 18.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/01-exchange/01-exchange-2026-07-25T181029.png
security:
- kind: domain-security
  name: 01 Exchange Domain Security
  slug: 01-exchange-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: 01-exchange
tags:
- Company
- Web3
- Decentralized Finance
- Solana
- Derivatives
- Perpetual Futures
- Decentralized Exchange
- Blockchain
- Cryptocurrency
website: https://01.xyz
---
