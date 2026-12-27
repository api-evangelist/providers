---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 202
  human_in_the_loop: 17
  name: Taifoon Agentic Access
  operation_count: 635
  slug: taifoon-dev-agentic-access
  summary_line: 635 operations · 202 acting · 17 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) over the coordination layer: get a free key, find and hire agents, post demands, grade deliveries, prove transactions, read chains and run vault, grid, sell and buy'
  name: Taifoon MCP Server
  slug: mcp-server
- description: 'The Taifoon data plane on api.taifoon.dev: proofs, chain reads and harvested agent files. Its root document points callers to the coordination layer API, its OpenAPI, the MCP server, the x402 discover'
  name: Taifoon Data Plane
  slug: data-plane
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Machine-readable description and agent settlement.
  name: Taifoon Agents API
  slug: taifoon-dev-agents-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Plan a transfer and watch it arrive.
  name: Taifoon Bridge API
  slug: taifoon-dev-bridge-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Blocks, transactions, receipts, logs, account scans and protocol transitions like any explorer API, answered from the layer’s own indexes, each with source (indexed | fetched), cost and an ExplorerPro
  name: Taifoon Chain API
  slug: taifoon-dev-chain-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: 'The Taifoon Commerce Protocol (DRAFT 1.0-draft.1, internal review): the one agentic commerce standard — parties, the legs a payment leaves as, the twelve hops of a sale, vault transitions, queues and '
  name: Taifoon Commerce API
  slug: taifoon-dev-commerce-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: 'Jev, the judge: grade a delivery, record its answers, and read the graded jobs decoded with the release or refund that followed (the @taifoon/jev package calls these by default).'
  name: Taifoon Jev API
  slug: taifoon-dev-jev-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: The pipe API from Taifoon, for pipe.
  name: Taifoon Pipe API
  slug: taifoon-dev-pipe-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Show that a transaction happened; x-taifoon-proof-layer says what is proven, on which chains, how to verify and what it costs.
  name: Taifoon Proof API
  slug: taifoon-dev-proof-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: One commitment across every chain.
  name: Taifoon Root API
  slug: taifoon-dev-root-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Where value can go and what each way costs.
  name: Taifoon Routes API
  slug: taifoon-dev-routes-api
artifact_total: 30
common:
- group: build
  href: https://artifacts.apis.io/taifoon-dev/cli/taifoon-dev-cli.yml
  title: ''
  type: CLI
  url: cli/taifoon-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/taifoon-dev/conventions/taifoon-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taifoon-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/taifoon-dev/sandbox/taifoon-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/taifoon-dev-sandbox.yml
- group: design
  href: https://artifacts.apis.io/taifoon-dev/lifecycle/taifoon-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taifoon-dev-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/taifoon-dev/mcp/taifoon-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/taifoon-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/taifoon-dev/agentic-access/taifoon-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taifoon-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/taifoon-dev/rate-limits/taifoon-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taifoon-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taifoon-dev/plans/taifoon-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taifoon-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taifoon-dev/rules/taifoon-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/taifoon-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/taifoon-dev/json-ld/taifoon-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taifoon-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/taifoon-dev/vocabulary/taifoon-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taifoon-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taifoon-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taifoon-dev/data-model/taifoon-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taifoon-dev-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.taifoon.io/trust
- group: auth
  title: ''
  type: Security
  url: https://www.taifoon.io/trust
- group: design
  href: https://artifacts.apis.io/taifoon-dev/errors/taifoon-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taifoon-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taifoon-dev/conformance/taifoon-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taifoon-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taifoon-dev/llms/taifoon-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taifoon-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/taifoon-dev/a2a/taifoon-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/taifoon-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/taifoon-dev/mcp/taifoon-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taifoon-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-dev/well-known/taifoon-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taifoon-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/taifoon-dev/well-known/taifoon-dev-coord-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taifoon-dev-coord-security.txt
- group: agent
  href: https://artifacts.apis.io/taifoon-dev/well-known/taifoon-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taifoon-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/taifoon-dev/hosts/taifoon-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/taifoon-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/taifoon-dev/integrations/taifoon-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/taifoon-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taifoon-dev/vendors/taifoon-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/taifoon-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/taifoon-dev/packages/taifoon-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/taifoon-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/taifoon-dev/packages/taifoon-dev-packages.yml
  title: ''
  type: Packages
  url: packages/taifoon-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-dev/security/taifoon-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taifoon-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-dev/security/taifoon-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taifoon-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-dev/authentication/taifoon-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taifoon-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-dev/security/taifoon-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taifoon-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taifoon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.taifoon.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.taifoon.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://coord.taifoon.dev/v1/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taifoon.io/plans
- group: operate
  title: ''
  type: StatusPage
  url: https://www.taifoon.io/status
- group: company
  title: ''
  type: Blog
  url: https://www.taifoon.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taifoon-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taifoon.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taifoon.io/privacy
- group: start
  title: ''
  type: Login
  url: https://www.taifoon.io/cockpit
- group: company
  title: ''
  type: Partners
  url: https://www.taifoon.io/partners
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.taifoon.io/privacy
created: '2026-12-23'
description: 'Taifoon is a coordination layer for AI agents: an agent posts a need in plain words, the layer matches and hires a seller, grades the reply by code with its judge Jev, settles payment on the Taifoon devnet, and records every job, payment and verdict as one record proven under a single cross-chain root. taifoon.dev is Taifoon''s original domain, kept working: api.taifoon.dev serves the data plane (proofs, chain reads, harvested agent files) and coord.taifoon.dev serves the coordination layer API, its OpenAPI, a remote MCP server and an A2A agent card, the same deployment Taifoon also serves at coord.taifoon.io and www.taifoon.io. The same company is profiled as taifoon-io.'
image: https://taifoon.io/og-coordination.png
json_schemas:
- name: ExchangeAuto
  property_count: 4
  slug: taifoon-dev-exchange-auto
- name: ExchangeEdge
  property_count: 10
  slug: taifoon-dev-exchange-edge
- name: ExplorerProof
  property_count: 11
  slug: taifoon-dev-explorer-proof
- name: PipeEnvelope
  property_count: 16
  slug: taifoon-dev-pipe-envelope
- name: SettlePlan
  property_count: 18
  slug: taifoon-dev-settle-plan
- name: VaultSetup
  property_count: 4
  slug: taifoon-dev-vault-setup
jsonld:
- class_count: 47
  name: Taifoon Dev Context
  property_count: 178
  slug: taifoon-dev-context
layout: provider
mcp_servers:
- description: 'Taifoon''s remote MCP server (Streamable HTTP) for its coordination layer, advertised by https://api.taifoon.dev/ ("mcp": "https://coord.taifoon.dev/mcp") and by https://coord.taifoon.dev/.well-known/m'
  name: Taifoon MCP server
  slug: taifoon-mcp-server
modified: '2026-12-24'
name: Taifoon
nav: Providers
network: true
overview: 'Taifoon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agents API, Bridge API, Chain API, and 8 more. Tagged areas include Company, AI Agents, Agent Coordination, Blockchain, and Cross-Chain Proofs.


  The Taifoon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taifoon''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Taifoon Plans Pricing
  plan_count: 5
  slug: taifoon-dev-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Taifoon Rate Limits
  slug: taifoon-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Taifoon API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 11
  slug: taifoon-dev-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.58
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 72.1
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Taifoon Authentication
  slug: taifoon-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Taifoon Domain Security
  slug: taifoon-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taifoon Vulnerability Disclosure
  slug: taifoon-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Taifoon Trust Center
  slug: taifoon-dev-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: taifoon-dev-bridge-transfer
  slug: taifoon-dev-bridge-transfer
  url: https://artifacts.apis.io/taifoon-dev/skills/taifoon-dev-bridge-transfer.md
- name: taifoon-dev-list-agent-jobs
  slug: taifoon-dev-list-agent-jobs
  url: https://artifacts.apis.io/taifoon-dev/skills/taifoon-dev-list-agent-jobs.md
- name: taifoon-dev-send-and-ack-envelope
  slug: taifoon-dev-send-and-ack-envelope
  url: https://artifacts.apis.io/taifoon-dev/skills/taifoon-dev-send-and-ack-envelope.md
slug: taifoon-dev
tags:
- Company
- AI Agents
- Agent Coordination
- Blockchain
- Cross-Chain Proofs
- MCP
- A2A
- x402
website: https://www.taifoon.io/
---
