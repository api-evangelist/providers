---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 1
  name: AnyGas Agentic Access
  operation_count: 166
  slug: anygas-xyz-agentic-access
  summary_line: 166 operations · 72 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: AnyGas Account — yield-native gasless spending, balances, receipts, and event webhooks for agents.
  name: AnyGas Account API
  slug: anygas-xyz-account-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: The adoption API from AnyGas — 6 operation(s) for adoption.
  name: AnyGas Adoption API
  slug: anygas-xyz-adoption-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: One-call and discovery endpoints built for autonomous agents
  name: AnyGas Agents API
  slug: anygas-xyz-agents-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 1
  description: Multi-rail comparator and goal-based intent solver (read-only)
  name: AnyGas Best Execution API
  slug: anygas-xyz-best-execution-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  description: AI concierge and terms
  name: AnyGas Concierge API
  slug: anygas-xyz-concierge-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 3
  description: Health, mesh and gasless config
  name: AnyGas Discovery API
  slug: anygas-xyz-discovery-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Anonymized recent-routes feed
  name: AnyGas Explorer API
  slug: anygas-xyz-explorer-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Robyn's own inventory lane — no bridge in the path
  name: AnyGas Float Lane API
  slug: anygas-xyz-float-lane-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: The floatlane API from AnyGas — 3 operation(s) for floatlane.
  name: AnyGas Floatlane API
  slug: anygas-xyz-floatlane-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Optional self-serve API keys, quotas and usage
  name: AnyGas Keys API
  slug: anygas-xyz-keys-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  description: Optional developer keys and completion webhooks
  name: AnyGas Keys Hooks API
  slug: anygas-xyz-keys-hooks-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Principal-signed spending budgets for autonomous agents, enforced outside the agent and consumed only against on-chain-verified transfers.
  name: AnyGas Mandates API
  slug: anygas-xyz-mandates-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: 'NFT-based membership: free micro-transfers and reduced fees'
  name: AnyGas Membership API
  slug: anygas-xyz-membership-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Wallet-to-wallet messaging (v2 sealed + unlinkable; v1 plaintext)
  name: AnyGas Messaging API
  slug: anygas-xyz-messaging-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: The netting API from AnyGas — 9 operation(s) for netting.
  name: AnyGas Netting API
  slug: anygas-xyz-netting-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: 'Verifiable agent-to-agent payment requests: signed by the payee, checkable by the payer, provable on-chain once paid.'
  name: AnyGas Payments API
  slug: anygas-xyz-payments-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  description: Validate whole multi-step workflows before executing any of them.
  name: AnyGas Planning API
  slug: anygas-xyz-planning-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Paid capacity/assurance/cover via unlinkable blind passes
  name: AnyGas Plus API
  slug: anygas-xyz-plus-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  description: Batch / schedule / conditional route primitives (gated, dry-run by default)
  name: AnyGas Primitives API
  slug: anygas-xyz-primitives-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 1
  description: Selectable, per-request privacy. Oblivious HTTP, stealth addresses, and the proofs that let you check the claims rather than trust them.
  name: AnyGas Privacy API
  slug: anygas-xyz-privacy-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: The privacy-pool API from AnyGas — 5 operation(s) for privacy-pool.
  name: AnyGas Privacy Pool API
  slug: anygas-xyz-privacy-pool-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: The receipts API from AnyGas — 3 operation(s) for receipts.
  name: AnyGas Receipts API
  slug: anygas-xyz-receipts-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: User services for Robinhood Chain (token checker, premium monitor, gas top-up, fast exit, limit orders, corporate actions)
  name: AnyGas Robyn Services API
  slug: anygas-xyz-robyn-services-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  description: The routes API from AnyGas — 1 operation(s) for routes.
  name: AnyGas Routes API
  slug: anygas-xyz-routes-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Quote and execute gasless cross-chain routes
  name: AnyGas Routing API
  slug: anygas-xyz-routing-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: 'EIP-7702 type-4 sponsorship: the relayer pays your gas'
  name: AnyGas Sponsored Transactions API
  slug: anygas-xyz-sponsored-transactions-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 2
  description: The status API from AnyGas — 8 operation(s) for status.
  name: AnyGas Status API
  slug: anygas-xyz-status-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Where every unit went, what it would have cost elsewhere, how long delivery really takes, and signed proof of spend.
  name: AnyGas Transparency API
  slug: anygas-xyz-transparency-api
- baseURL: https://api.anygas.xyz/svc
  baseurl_source: declared
  conformant_ops: 0
  description: Check what actually happened against chain state, with caller-supplied post-conditions.
  name: AnyGas Verification API
  slug: anygas-xyz-verification-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/anygas-xyz/capabilities/anygas-xyz-capability-edges.yml
  title: AnyGas Business Capability Map
  type: CapabilityMap
  url: capabilities/anygas-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anygas-xyz/agentic-access/anygas-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anygas-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/anygas-xyz/rules/anygas-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/anygas-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/anygas-xyz/json-ld/anygas-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anygas-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/anygas-xyz/vocabulary/anygas-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anygas-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anygas-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anygas-xyz/data-model/anygas-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anygas-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/anygas-xyz/conventions/anygas-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anygas-xyz-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://anygas.xyz/docs
- group: design
  href: https://artifacts.apis.io/anygas-xyz/errors/anygas-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anygas-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anygas-xyz/conformance/anygas-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anygas-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anygas-xyz/llms/anygas-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anygas-xyz-llms.txt
- group: build
  href: https://artifacts.apis.io/anygas-xyz/mcp/anygas-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anygas-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anygas-xyz/mcp/anygas-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anygas-xyz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anygas-xyz/well-known/anygas-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anygas-xyz-security.txt
- group: auth
  href: https://artifacts.apis.io/anygas-xyz/well-known/anygas-xyz-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anygas-xyz-api-security.txt
- group: agent
  href: https://artifacts.apis.io/anygas-xyz/well-known/anygas-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anygas-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/anygas-xyz/hosts/anygas-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anygas-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/anygas-xyz/vendors/anygas-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anygas-xyz-vendors.yml
- group: build
  href: https://artifacts.apis.io/anygas-xyz/packages/anygas-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/anygas-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/anygas-xyz/packages/anygas-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/anygas-xyz-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://anygas.xyz/status
- group: auth
  href: https://artifacts.apis.io/anygas-xyz/security/anygas-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anygas-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anygas-xyz/security/anygas-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anygas-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anygas.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anygas.xyz/docs
- group: docs
  title: ''
  type: Documentation
  url: https://anygas.xyz/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anygas.xyz/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://anygas.xyz/playground
- group: operate
  title: ''
  type: Support
  url: https://anygas.xyz/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anygas.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anygas.xyz/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ox31461
- group: commercial
  href: https://artifacts.apis.io/anygas-xyz/terms/anygas-xyz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anygas-xyz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anygas-xyz/privacy/anygas-xyz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anygas-xyz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anygas-xyz/eligibility/anygas-xyz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anygas-xyz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anygas-xyz/data-license/anygas-xyz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anygas-xyz-data-license.yml
created: '2026-11-01'
description: AnyGas provides a frictionless, gasless cross‑chain transaction relay that lets AI agents spend a single USDC balance across 22 networks—including EVM chains, Stellar, Solana, Bitcoin, and Tron. The service is non‑custodial, earns yield (~4% via Aave/Moonwell), and eliminates bridges, faucets, and chain‑switching hassles. It supports x402‑native tokens and aims to simplify decentralized finance interactions for developers and agents.
image: https://anygas.xyz/og.svg
json_schemas:
- name: BatchRequest
  property_count: 2
  slug: anygas-xyz-batch-request
- name: BatchResult
  property_count: 6
  slug: anygas-xyz-batch-result
- name: CompareResult
  property_count: 7
  slug: anygas-xyz-compare-result
- name: ConditionalRequest
  property_count: 3
  slug: anygas-xyz-conditional-request
- name: ConditionalResult
  property_count: 7
  slug: anygas-xyz-conditional-result
- name: GaslessInfo
  property_count: 12
  slug: anygas-xyz-gasless-info
- name: HookRegistered
  property_count: 5
  slug: anygas-xyz-hook-registered
- name: KeyCreated
  property_count: 4
  slug: anygas-xyz-key-created
- name: KeyUsage
  property_count: 4
  slug: anygas-xyz-key-usage
- name: Mesh
  property_count: 9
  slug: anygas-xyz-mesh
- name: Quote
  property_count: 15
  slug: anygas-xyz-quote
- name: RecentRoutes
  property_count: 3
  slug: anygas-xyz-recent-routes
- name: RouteReceipt
  property_count: 15
  slug: anygas-xyz-route-receipt
- name: RouteRequest
  property_count: 9
  slug: anygas-xyz-route-request
- name: ScheduleRequest
  property_count: 5
  slug: anygas-xyz-schedule-request
- name: ScheduleResult
  property_count: 9
  slug: anygas-xyz-schedule-result
jsonld:
- class_count: 23
  name: Anygas Xyz Context
  property_count: 100
  slug: anygas-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.anygas.xyz.
  name: AnyGas MCP Server
  slug: anygas-xyz-mcp-yml
modified: '2026-11-01'
name: AnyGas
nav: Providers
network: true
overview: 'AnyGas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account API, Adoption API, Agents API, and 26 more. Tagged areas include Fintech, Blockchain, Gasless Transactions, Artificial Intelligence, and Cross-Chain.


  The AnyGas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnyGas'' developer surface includes documentation, API reference, getting-started guide, support, and 33 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: AnyGas API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: anygas-xyz-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 55.1
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anygas-xyz/anygas-xyz-2026-12-08T192340.png
security:
- kind: domain-security
  name: AnyGas Domain Security
  slug: anygas-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AnyGas Vulnerability Disclosure
  slug: anygas-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: quote-flow
  slug: anygas-xyz-quote-skill
  url: https://artifacts.apis.io/anygas-xyz/skills/anygas-xyz-quote-skill.md
slug: anygas-xyz
tags:
- Fintech
- Blockchain
- Gasless Transactions
- Artificial Intelligence
- Cross-Chain
website: https://anygas.xyz/
---
