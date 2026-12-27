---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Basescan Agentic Access
  operation_count: 71
  slug: basescan-agentic-access
  summary_line: 71 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  conformant_ops: 12
  description: The Accounts API from Basescan — 12 operation(s) for accounts.
  name: Basescan Accounts API
  slug: basescan-accounts-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  conformant_ops: 20
  description: The API PRO Endpoints API from Basescan — 20 operation(s) for api pro endpoints.
  name: Basescan API PRO Endpoints API
  slug: basescan-api-pro-endpoints-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  conformant_ops: 8
  description: The Blocks API from Basescan — 8 operation(s) for blocks.
  name: Basescan Blocks API
  slug: basescan-blocks-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Contracts API from Basescan — 5 operation(s) for contracts.
  name: Basescan Contracts API
  slug: basescan-contracts-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Gas Tracker API from Basescan — 5 operation(s) for gas tracker.
  name: Basescan Gas Tracker API
  slug: basescan-gas-tracker-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Geth/Parity Proxy API from Basescan — 14 operation(s) for geth/parity proxy.
  name: Basescan Geth/Parity Proxy API
  slug: basescan-geth-parity-proxy-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Logs API from Basescan — 3 operation(s) for logs.
  name: Basescan Logs API
  slug: basescan-logs-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Stats API from Basescan — 13 operation(s) for stats.
  name: Basescan Stats API
  slug: basescan-stats-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Tokens API from Basescan — 9 operation(s) for tokens.
  name: Basescan Tokens API
  slug: basescan-tokens-api
- baseURL: https://api.basescan.org/api
  baseurl_source: declared
  description: The Transactions API from Basescan — 2 operation(s) for transactions.
  name: Basescan Transactions API
  slug: basescan-transactions-api
artifact_total: 28
collections:
- collection_type: open
  name: Basescan Accounts API
  slug: open-basescan-accounts-api
- collection_type: open
  name: Basescan Accounts API PRO Endpoints API
  slug: open-basescan-api-pro-endpoints-api
- collection_type: open
  name: Basescan Accounts Blocks API
  slug: open-basescan-blocks-api
- collection_type: open
  name: Basescan Accounts Contracts API
  slug: open-basescan-contracts-api
- collection_type: open
  name: Basescan Accounts Gas Tracker API
  slug: open-basescan-gas-tracker-api
- collection_type: open
  name: Basescan Accounts Geth/Parity Proxy API
  slug: open-basescan-geth-parity-proxy-api
- collection_type: open
  name: Basescan Accounts Logs API
  slug: open-basescan-logs-api
- collection_type: open
  name: Basescan Accounts Stats API
  slug: open-basescan-stats-api
- collection_type: open
  name: Basescan Accounts Tokens API
  slug: open-basescan-tokens-api
- collection_type: open
  name: Basescan Accounts Transactions API
  slug: open-basescan-transactions-api
common:
- group: operate
  href: https://artifacts.apis.io/basescan/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/basescan/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://basescan.org
- group: agent
  href: https://artifacts.apis.io/basescan/agentic-access/basescan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/basescan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/basescan/security/basescan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basescan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/basescan/authentication/basescan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/basescan-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://basescan.org/myapikey
- group: commercial
  title: ''
  type: Plans
  url: https://etherscan.io/apis?id=8453
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://etherscan.io/privacyPolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etherscan.io/terms
- group: company
  title: ''
  type: Blog
  url: https://info.basescan.org
- group: operate
  title: ''
  type: Support
  url: https://info.basescan.org
created: '2026-06-13'
description: Base L2 blockchain explorer with a REST API for querying Base network transactions, token balances, smart contract ABIs, ERC-20 transfer events, gas prices, and block data. Powered by the Etherscan team and migrated to the unified Etherscan API V2 platform, enabling access to 50+ EVM chains with a single API key using chain ID 8453 for Base.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://basescan.org/images/brandassets/basescan-logo-circle.png
jsonld:
- class_count: 0
  name: Apis Io Context
  property_count: 0
  slug: apis-io
layout: provider
modified: '2026-09-16'
name: Basescan
nav: Providers
network: true
overview: 'Basescan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, API PRO Endpoints API, Blocks API, and 7 more. Tagged areas include Blockchain, Base, Layer 2, Explorer, and Ethereum.


  The Basescan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Basescan''s developer surface includes authentication, engineering blog, support, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 7
  slug: plans
random_paper: 32
rate_limits:
- limit_count: 7
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Basescan API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 4
  slug: basescan-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 59.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/basescan/basescan-2026-08-17T122729.png
security:
- kind: authentication
  name: Basescan Authentication
  slug: basescan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Basescan Domain Security
  slug: basescan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: basescan
tags:
- Blockchain
- Base
- Layer 2
- Explorer
- Ethereum
- EVM
- Transaction
- Tokens
- Smart Contracts
website: https://basescan.org
---
