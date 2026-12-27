---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  description: The Addresses API from Blockstream — 11 operation(s) for addresses.
  name: Blockstream Addresses API
  slug: blockstream-addresses-api
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  description: The Assets API from Blockstream — 7 operation(s) for assets.
  name: Blockstream Assets API
  slug: blockstream-assets-api
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  description: The Blocks API from Blockstream — 11 operation(s) for blocks.
  name: Blockstream Blocks API
  slug: blockstream-blocks-api
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Fee Estimates API from Blockstream — 1 operation(s) for fee estimates.
  name: Blockstream Fee Estimates API
  slug: blockstream-fee-estimates-api
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Mempool API from Blockstream — 3 operation(s) for mempool.
  name: Blockstream Mempool API
  slug: blockstream-mempool-api
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Mining API from Blockstream — 1 operation(s) for mining.
  name: Blockstream Mining API
  slug: blockstream-mining-api
- baseURL: https://blockstream.info/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Transactions API from Blockstream — 10 operation(s) for transactions.
  name: Blockstream Transactions API
  slug: blockstream-transactions-api
artifact_total: 18
collections:
- collection_type: open
  name: Blockstream Esplora HTTP Addresses API
  slug: open-blockstream-addresses-api
- collection_type: open
  name: Blockstream Esplora HTTP Addresses Assets API
  slug: open-blockstream-assets-api
- collection_type: open
  name: Blockstream Esplora HTTP Addresses Blocks API
  slug: open-blockstream-blocks-api
- collection_type: open
  name: Blockstream Esplora HTTP Addresses Fee Estimates API
  slug: open-blockstream-fee-estimates-api
- collection_type: open
  name: Blockstream Esplora HTTP Addresses Mempool API
  slug: open-blockstream-mempool-api
- collection_type: open
  name: Blockstream Esplora HTTP Addresses Mining API
  slug: open-blockstream-mining-api
- collection_type: open
  name: Blockstream Esplora HTTP Addresses Transactions API
  slug: open-blockstream-transactions-api
common:
- group: company
  title: ''
  type: Website
  url: https://blockstream.info
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Blockstream/esplora/blob/master/API.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blockstream
- group: company
  title: ''
  type: Blog
  url: https://blockstream.com/blog/
- group: other
  href: https://artifacts.apis.io/blockstream/overlays/blockstream-esplora-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blockstream-esplora-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/blockstream/authentication/blockstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockstream-authentication.yml
- group: design
  href: https://artifacts.apis.io/blockstream/conventions/blockstream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockstream-conventions.yml
- group: design
  href: https://artifacts.apis.io/blockstream/errors/blockstream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blockstream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blockstream/data-model/blockstream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockstream-data-model.yml
- group: design
  href: https://artifacts.apis.io/blockstream/lifecycle/blockstream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blockstream-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blockstream/conformance/blockstream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockstream-conformance.yml
- group: build
  href: https://artifacts.apis.io/blockstream/packages/blockstream-packages.yml
  title: ''
  type: Packages
  url: packages/blockstream-packages.yml
- group: build
  href: https://artifacts.apis.io/blockstream/packages/blockstream-packages.yml
  title: ''
  type: SDKs
  url: packages/blockstream-packages.yml
- group: agent
  href: https://artifacts.apis.io/blockstream/mcp/blockstream-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/blockstream-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blockstream/llms/blockstream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockstream-llms.txt
- group: agent
  href: https://artifacts.apis.io/blockstream/well-known/blockstream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockstream-well-known.yml
- group: start
  href: https://artifacts.apis.io/blockstream/sandbox/blockstream-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blockstream-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/blockstream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/blockstream/security/blockstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockstream-domain-security.yml
created: '2026-07-17'
description: 'Blockstream is a Bitcoin infrastructure company whose products include the Liquid Network sidechain, the Green self-custody wallet, Blockstream Satellite, and Bitcoin mining and data services. For developers its flagship public API is Esplora, the open-source Bitcoin block explorer behind blockstream.info: a no-authentication HTTP REST API for reading blocks, transactions, addresses, scripthashes, the mempool, and fee estimates across Bitcoin mainnet, testnet, and signet, plus Liquid/Elements issued assets. Amounts are returned in satoshis and hashes are hex-encoded, with cursor pagination over confirmed transaction history. Blockstream also ships GDK, its open-source cross-platform wallet SDK.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blockstream.png
layout: provider
modified: '2026-09-16'
name: Blockstream
nav: Providers
network: true
overview: 'Blockstream is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Addresses API, Assets API, Blocks API, and 4 more. Tagged areas include Company, Bitcoin, Blockchain, Cryptocurrency, and Block Explorer.


  The Blockstream catalog on APIs.io includes 1 Spectral governance ruleset.


  Blockstream''s developer surface includes documentation, engineering blog, authentication, sandbox, and 15 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Blockstream API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: blockstream-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 14.0
    developer_ergonomics: 43.6
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 22.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blockstream/blockstream-2026-07-25T203345.png
security:
- kind: authentication
  name: Blockstream Authentication
  slug: blockstream-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Blockstream Domain Security
  slug: blockstream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Check a Bitcoin address balance and history
  slug: blockstream-check-address
  url: https://artifacts.apis.io/blockstream/skills/blockstream-check-address.md
slug: blockstream
tags:
- Company
- Bitcoin
- Blockchain
- Cryptocurrency
- Block Explorer
- Financial Services
- Infrastructure
website: https://blockstream.info
---
