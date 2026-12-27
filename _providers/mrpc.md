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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: MetaRPC — Meta RPC LLC Agentic Access
  operation_count: 158
  slug: mrpc-agentic-access
  summary_line: 158 operations · 8 acting
api_count: 1
apis:
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: 'Account management: CRUD, connectivity, enable/disable, password changes'
  name: MetaRPC — Meta RPC LLC Accounts API
  slug: mrpc-accounts-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Authentication and user management
  name: MetaRPC — Meta RPC LLC Auth API
  slug: mrpc-auth-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: 'Copier management: start, stop, update, pause, list masters and copiers'
  name: MetaRPC — Meta RPC LLC Copy API
  slug: mrpc-copy-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Equity protector configuration and callbacks
  name: MetaRPC — Meta RPC LLC Equity Protector API
  slug: mrpc-equityprotector-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Logs and trade logs
  name: MetaRPC — Meta RPC LLC Logs API
  slug: mrpc-logs-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: The Manager API from MetaRPC — Meta RPC LLC, for manager.
  name: MetaRPC — Meta RPC LLC Manager API
  slug: mrpc-manager-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Open and closed orders, trade statistics
  name: MetaRPC — Meta RPC LLC Orders API
  slug: mrpc-orders-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: The Reports API from MetaRPC — Meta RPC LLC, for reports.
  name: MetaRPC — Meta RPC LLC Reports API
  slug: mrpc-reports-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Endpoints for confirming (or rejecting) new master trades held by copiers that were started with SlaveTradeConfirmation = true.
  name: MetaRPC — Meta RPC LLC Slave Trade Confirm API
  slug: mrpc-slavetradeconfirm-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Symbol mapping, symbol parameters and server names
  name: MetaRPC — Meta RPC LLC Symbol Mapping API
  slug: mrpc-symbolmapping-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Server-side WebSocket endpoints that broadcast copier events in real time. Each endpoint upgrades an HTTP GET into a WebSocket and pushes JSON messages (camelCase, enums as strings) to every subscribe
  name: MetaRPC — Meta RPC LLC WebSockets API
  slug: mrpc-websockets-api
- baseURL: https://copy.mrpc.pro
  baseurl_source: declared
  description: Provider discovery and token/password authentication for standalone CT/TL accounts.
  name: MetaRPC — Meta RPC LLC Provider Accounts API
  slug: mrpc-provider-accounts-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/mrpc/agentic-access/mrpc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mrpc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mrpc/plans/mrpc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mrpc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mrpc/rules/mrpc-rules.yml
  title: ''
  type: Spectral
  url: rules/mrpc-rules.yml
- group: design
  href: https://artifacts.apis.io/mrpc/json-ld/mrpc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mrpc-context.jsonld
- group: design
  href: https://artifacts.apis.io/mrpc/vocabulary/mrpc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mrpc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mrpc/data-model/mrpc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mrpc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mrpc/authentication/mrpc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mrpc-authentication.yml
- group: design
  href: https://artifacts.apis.io/mrpc/errors/mrpc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mrpc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mrpc/conformance/mrpc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mrpc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mrpc/llms/mrpc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mrpc-llms.txt
- group: other
  href: https://artifacts.apis.io/mrpc/hosts/mrpc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mrpc-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mrpc.pro/terms
- group: operate
  title: ''
  type: Support
  url: https://mrpc.pro/help/control-panel
- group: start
  title: ''
  type: Sandbox
  url: https://mrpc.pro/tutorials/console/python
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mrpc.pro/privacy
- group: start
  title: ''
  type: Login
  url: https://mrpc.pro/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MetaRPC
- group: start
  title: ''
  type: GettingStarted
  url: https://metarpc.github.io/PyCopier/providers/
- group: docs
  title: ''
  type: APIReference
  url: https://mrpc.pro/api
- group: auth
  href: https://artifacts.apis.io/mrpc/security/mrpc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrpc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mrpc.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://mrpc.pro/openapi/mt4.json
created: '2026-12-05'
description: MetaRPC provides cloud-based APIs for MetaTrader 4 and 5, enabling developers to run trading bots via REST, WebSocket, and gRPC without needing Windows or VPS. The platform offers trade copier functionality, SDKs for Python, C#, and Node.js, and extensive documentation for integration, pricing, and support.
image: https://mrpc.pro/_content/mrpc.shared/media/mt5-demo/v5/mrpc-mt5-demo-en-poster.jpg
json_schemas:
- name: AccountResult
  property_count: 19
  slug: mrpc-account-result
- name: AccountSummaryRow
  property_count: 20
  slug: mrpc-account-summary-row
- name: CopyService
  property_count: 80
  slug: mrpc-copy-service
- name: StartCopierApiRequest
  property_count: 48
  slug: mrpc-start-copier-api-request
- name: Stats
  property_count: 26
  slug: mrpc-stats
- name: TradeLog
  property_count: 41
  slug: mrpc-trade-log
jsonld:
- class_count: 38
  name: Mrpc Context
  property_count: 287
  slug: mrpc-context
layout: provider
modified: '2026-12-05'
name: MetaRPC — Meta RPC LLC
nav: Providers
network: true
overview: 'MetaRPC — Meta RPC LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Auth API, Copy API, and 9 more. Tagged areas include Company, Trading, Cloud, and Meta Trader.


  The MetaRPC — Meta RPC LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MetaRPC — Meta RPC LLC''s developer surface includes authentication, support, sandbox, getting-started guide, API reference, documentation, and 16 more developer resources.'
plans:
- name: MetaRPC — Meta RPC LLC Plans Pricing
  plan_count: 4
  slug: mrpc-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: MetaRPC — Meta RPC LLC API Rules
  rule_count: 36
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 4
  slug: mrpc-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.42
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 47.4
    developer_ergonomics: 51.2
    discoverability: 71.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MetaRPC — Meta RPC LLC Authentication
  slug: mrpc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MetaRPC — Meta RPC LLC Domain Security
  slug: mrpc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mrpc
tags:
- Company
- Trading
- Cloud
- Meta Trader
website: https://mrpc.pro/
---
