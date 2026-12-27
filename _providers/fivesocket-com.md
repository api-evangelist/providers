---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 4
  name: FiveSocket Agentic Access
  operation_count: 36
  slug: fivesocket-com-agentic-access
  summary_line: 36 operations · 11 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fivesocket.com
  baseurl_source: declared
  description: The Accounts API from FiveSocket, for accounts.
  name: FiveSocket Accounts API
  slug: fivesocket-com-accounts-api
- baseURL: https://api.fivesocket.com
  baseurl_source: declared
  description: The Market API from FiveSocket, for market.
  name: FiveSocket Market API
  slug: fivesocket-com-market-api
- baseURL: https://api.fivesocket.com
  baseurl_source: declared
  description: The Ready API from FiveSocket, for ready.
  name: FiveSocket Ready API
  slug: fivesocket-com-ready-api
- baseURL: https://api.fivesocket.com
  baseurl_source: declared
  description: The Server Verifications API from FiveSocket, for server verifications.
  name: FiveSocket Server Verifications API
  slug: fivesocket-com-server-verifications-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/fivesocket-com/agentic-access/fivesocket-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fivesocket-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fivesocket-com/plans/fivesocket-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fivesocket-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/rules/fivesocket-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fivesocket-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/json-ld/fivesocket-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fivesocket-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fivesocket-com/vocabulary/fivesocket-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fivesocket-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fivesocket-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/data-model/fivesocket-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fivesocket-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/conventions/fivesocket-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fivesocket-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/conventions/fivesocket-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fivesocket-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/errors/fivesocket-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fivesocket-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fivesocket-com/conformance/fivesocket-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fivesocket-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fivesocket-com/llms/fivesocket-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fivesocket-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fivesocket-com/mcp/fivesocket-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fivesocket-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fivesocket-com/well-known/fivesocket-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fivesocket-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fivesocket-com/hosts/fivesocket-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fivesocket-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fivesocket-com/vendors/fivesocket-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fivesocket-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fivesocket-com/packages/fivesocket-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fivesocket-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fivesocket-com/packages/fivesocket-com-packages.yml
  title: ''
  type: Packages
  url: packages/fivesocket-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fivesocket.com/terms
- group: auth
  title: ''
  type: Security
  url: https://fivesocket.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fivesocket.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fivesocket.com/pricing
- group: build
  title: ''
  type: Postman
  url: https://learning.postman.com/docs/use/postman-vault/use-vault-secrets
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fivesocket.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fivesocket.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fivesocket
- group: auth
  href: https://artifacts.apis.io/fivesocket-com/authentication/fivesocket-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fivesocket-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fivesocket-com/security/fivesocket-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fivesocket-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fivesocket-com/security/fivesocket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fivesocket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fivesocket.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fivesocket.com/quickstart
created: '2026-12-19'
description: FiveSocket provides secure REST access to live MetaTrader 5 account data, enabling developers to read balances, positions, candles, trade history, and execute trading controls via hosted MCP services. The platform offers tiered pricing, free trial usage, and integrates with major prop‑firm challenges, delivering a cloud‑based MT5 terminal without requiring Windows or VPS.
image: https://fivesocket.com/brand/fivesocket-og-share.png
json_schemas:
- name: BacktestRun
  property_count: 6
  slug: fivesocket-com-backtest-run
- name: ExecutionCommand
  property_count: 21
  slug: fivesocket-com-execution-command
- name: ExecutionSymbolsObservation
  property_count: 9
  slug: fivesocket-com-execution-symbols-observation
- name: PropStatus
  property_count: 8
  slug: fivesocket-com-prop-status
- name: ServerVerificationStreamEvent
  property_count: 0
  slug: fivesocket-com-server-verification-stream-event
- name: Snapshot
  property_count: 13
  slug: fivesocket-com-snapshot
jsonld:
- class_count: 34
  name: Fivesocket Com Context
  property_count: 92
  slug: fivesocket-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fivesocket.com.
  name: FiveSocket MCP Server
  slug: fivesocket-com-mcp-yml
modified: '2026-12-19'
name: FiveSocket
nav: Providers
network: true
overview: 'FiveSocket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Market API, Ready API, and 1 more. Tagged areas include Fintech, Trading, Meta Trader, and Cloud.


  The FiveSocket catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FiveSocket''s developer surface includes pricing, API reference, authentication, documentation, and 27 more developer resources.'
plans:
- name: FiveSocket Plans Pricing
  plan_count: 5
  slug: fivesocket-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: FiveSocket API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 11
  slug: fivesocket-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 20.6
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.11
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 50.6
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FiveSocket Authentication
  slug: fivesocket-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FiveSocket Domain Security
  slug: fivesocket-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FiveSocket Vulnerability Disclosure
  slug: fivesocket-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: fivesocket-com-place-order
  slug: fivesocket-com-place-order
  url: https://artifacts.apis.io/fivesocket-com/skills/fivesocket-com-place-order.md
slug: fivesocket-com
tags:
- Fintech
- Trading
- Meta Trader
- Cloud
website: https://fivesocket.com/
---
