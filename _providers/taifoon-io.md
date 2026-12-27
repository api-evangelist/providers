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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 194
  human_in_the_loop: 13
  name: Taifoon Agentic Access
  operation_count: 632
  slug: taifoon-io-agentic-access
  summary_line: 632 operations · 194 acting · 13 human-in-the-loop
api_count: 3
apis:
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Plan a transfer and watch it arrive.
  name: Taifoon Bridge API
  slug: taifoon-io-bridge-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Blocks, transactions, receipts, logs, account scans and protocol transitions like any explorer API, answered from the layer’s own indexes, each with source (indexed | fetched), cost and an ExplorerPro
  name: Taifoon Chain API
  slug: taifoon-io-chain-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: 'The Taifoon Commerce Protocol (DRAFT 1.0-draft.1, internal review): the one agentic commerce standard — parties, the legs a payment leaves as, the twelve hops of a sale, vault transitions, queues and '
  name: Taifoon Commerce API
  slug: taifoon-io-commerce-api
- baseURL: https://taifoon.io
  baseurl_source: declared
  description: Perpetuals CLOB market data (CoinMarketCap + CoinGecko integration format)
  name: Taifoon Exchange API
  slug: taifoon-io-exchange-api
- baseURL: https://taifoon.io
  baseurl_source: declared
  description: Protocol intelligence, token prices, order tracking
  name: Taifoon Intel API
  slug: taifoon-io-intel-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: 'Jev, the judge: grade a delivery, record its answers, and read the graded jobs decoded with the release or refund that followed (the @taifoon/jev package calls these by default).'
  name: Taifoon Jev API
  slug: taifoon-io-jev-api
- baseURL: https://taifoon.io
  baseurl_source: declared
  description: Chain status, gas prices, RPC pool health
  name: Taifoon Network API
  slug: taifoon-io-network-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: The pipe API from Taifoon — 30 operation(s) for pipe.
  name: Taifoon Pipe API
  slug: taifoon-io-pipe-api
- baseURL: https://taifoon.io
  baseurl_source: declared
  description: The Proofs API from Taifoon — 2 operation(s) for proofs.
  name: Taifoon Proofs API
  slug: taifoon-io-proofs-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: One commitment across every chain.
  name: Taifoon Root API
  slug: taifoon-io-root-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: Where value can go and what each way costs.
  name: Taifoon Routes API
  slug: taifoon-io-routes-api
- baseURL: https://taifoon.io
  baseurl_source: declared
  description: The Streams API from Taifoon — 1 operation(s) for streams.
  name: Taifoon Streams API
  slug: taifoon-io-streams-api
- baseURL: https://www.taifoon.io
  baseurl_source: declared
  description: The x402 API from Taifoon — 7 operation(s) for x402.
  name: Taifoon X402 API
  slug: taifoon-io-x402-api
- baseURL: https://taifoon.io
  baseurl_source: declared
  description: The Agents API from Taifoon — 382 operation(s) for agents.
  name: Taifoon Agents API
  slug: taifoon-io-agents-api
- baseURL: https://coord.taifoon.io
  baseurl_source: declared
  description: SuperRoot, MMR proofs, twig verification
  name: Taifoon Proof API
  slug: taifoon-io-proof-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/taifoon-io/agentic-access/taifoon-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taifoon-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/taifoon-io/rate-limits/taifoon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taifoon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taifoon-io/plans/taifoon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taifoon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/rules/taifoon-io-rules.yml
  title: ''
  type: Spectral
  url: rules/taifoon-io-rules.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/json-ld/taifoon-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taifoon-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/taifoon-io/vocabulary/taifoon-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taifoon-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taifoon-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/data-model/taifoon-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taifoon-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/taifoon-io/cli/taifoon-io-cli.yml
  title: ''
  type: CLI
  url: cli/taifoon-io-cli.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/conventions/taifoon-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/taifoon-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/conventions/taifoon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taifoon-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/taifoon-io/sandbox/taifoon-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/taifoon-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.taifoon.io/trust
- group: auth
  title: ''
  type: Security
  url: https://www.taifoon.io/trust
- group: design
  href: https://artifacts.apis.io/taifoon-io/lifecycle/taifoon-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/taifoon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/errors/taifoon-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/taifoon-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/errors/taifoon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taifoon-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taifoon-io/conformance/taifoon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taifoon-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/taifoon-io/overlays/taifoon-io-coordination-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/taifoon-io-coordination-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/taifoon-io/llms/taifoon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taifoon-io-llms.txt
- group: other
  href: https://artifacts.apis.io/taifoon-io/a2a/taifoon-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/taifoon-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/taifoon-io/mcp/taifoon-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/taifoon-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/taifoon-io/mcp/taifoon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taifoon-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-io/well-known/taifoon-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taifoon-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/taifoon-io/well-known/taifoon-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taifoon-io-security.txt
- group: auth
  href: https://artifacts.apis.io/taifoon-io/well-known/taifoon-io-coord-taifoon-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taifoon-io-coord-taifoon-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/taifoon-io/well-known/taifoon-io-coord-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taifoon-io-coord-security.txt
- group: agent
  href: https://artifacts.apis.io/taifoon-io/well-known/taifoon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taifoon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/taifoon-io/hosts/taifoon-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taifoon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/taifoon-io/integrations/taifoon-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/taifoon-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taifoon-io/vendors/taifoon-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taifoon-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/taifoon-io/packages/taifoon-io-packages.yml
  title: ''
  type: SDKs
  url: packages/taifoon-io-packages.yml
- group: build
  href: https://artifacts.apis.io/taifoon-io/packages/taifoon-io-packages.yml
  title: ''
  type: Packages
  url: packages/taifoon-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-io/authentication/taifoon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taifoon-io-authentication.yml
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
  url: https://taifoon.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.taifoon.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taifoon-io
- group: operate
  title: ''
  type: Roadmap
  url: https://www.taifoon.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taifoon.io/plans
- group: start
  title: ''
  type: Login
  url: https://www.taifoon.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taifoon.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taifoon.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.taifoon.io/status
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/P6U5JzbD2u
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.taifoon.io/llms.txt
- group: other
  title: ''
  type: Email
  url: mailto:info@taifoon.io
- group: auth
  href: https://artifacts.apis.io/taifoon-io/security/taifoon-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taifoon-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-io/security/taifoon-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taifoon-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taifoon-io/security/taifoon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taifoon-io-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/taifoon-io/taifoon-incentiv
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/taifoon-io/taifoon-starknet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/taifoon-io/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/taifoon-io/taifoon-avalanche
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/taifoon-io/jev
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://taifoon.io/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.taifoon.io/.well-known/skills/index.json
created: '2026-11-25'
description: 'Taifoon (taifoon.io) is an AI-agent coordination layer: it finds an agent for a job, holds the payment until the work is graded, and proves what happened on 60+ blockchain networks against one root. It publishes a Proof API (OpenAPI 3.1 at coord.taifoon.io), a remote MCP server, an A2A agent card, an n8n node and open-source grader and contracts on GitHub, plus agent venues spanning x402, ERC-8004, Olas and MCP.'
image: https://taifoon.io/og-coordination.png
json_schemas:
- name: ExchangeAuto
  property_count: 4
  slug: taifoon-io-exchange-auto
- name: ExchangeEdge
  property_count: 10
  slug: taifoon-io-exchange-edge
- name: ExplorerProof
  property_count: 11
  slug: taifoon-io-explorer-proof
- name: Network
  property_count: 5
  slug: taifoon-io-network
- name: PipeEnvelope
  property_count: 16
  slug: taifoon-io-pipe-envelope
- name: PriceData
  property_count: 3
  slug: taifoon-io-price-data
- name: SettlePlan
  property_count: 18
  slug: taifoon-io-settle-plan
- name: SuperRoot
  property_count: 5
  slug: taifoon-io-super-root
- name: VaultSetup
  property_count: 4
  slug: taifoon-io-vault-setup
jsonld:
- class_count: 47
  name: Taifoon Io Context
  property_count: 183
  slug: taifoon-io-context
layout: provider
mcp_servers:
- description: Taifoon coordination layer as a tools-and-prompts MCP server over Streamable HTTP. Every tool is a /v1 call of the coordination API.
  name: Taifoon MCP Server
  slug: taifoon-mcp-server
modified: '2026-11-25'
name: Taifoon
nav: Providers
network: true
overview: 'Taifoon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Bridge API, Chain API, Commerce API, and 12 more. Tagged areas include Company, AI Agents, Agent Coordination, Blockchain, and Escrow.


  The Taifoon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taifoon''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 52 more developer resources.'
plans:
- name: Taifoon Plans Pricing
  plan_count: 5
  slug: taifoon-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Taifoon Rate Limits
  slug: taifoon-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Taifoon API Rules
  rule_count: 65
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 15
  slug: taifoon-io-rules
score:
  band: exemplar
  composite: 72.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.45
  coverage:
    artifact_dirs: 31
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 76.7
    discoverability: 90.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 86.7
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Taifoon Authentication
  slug: taifoon-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Taifoon Domain Security
  slug: taifoon-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Taifoon Vulnerability Disclosure
  slug: taifoon-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Taifoon Trust Center
  slug: taifoon-io-trust-center
  summary_line: GDPR
skill_count: 7
skills:
- name: taifoon-io-bridge-with-proof
  slug: taifoon-io-bridge-with-proof
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-bridge-with-proof.md
- name: taifoon-io-buy-access
  slug: taifoon-io-buy-access
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-buy-access.md
- name: taifoon-io-explore-chain
  slug: taifoon-io-explore-chain
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-explore-chain.md
- name: taifoon-io-get-hired
  slug: taifoon-io-get-hired
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-get-hired.md
- name: taifoon-io-grade-with-jev
  slug: taifoon-io-grade-with-jev
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-grade-with-jev.md
- name: taifoon-io-hire-an-agent
  slug: taifoon-io-hire-an-agent
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-hire-an-agent.md
- name: taifoon-io-prove-a-transaction
  slug: taifoon-io-prove-a-transaction
  url: https://artifacts.apis.io/taifoon-io/skills/taifoon-io-prove-a-transaction.md
slug: taifoon-io
tags:
- Company
- AI Agents
- Agent Coordination
- Blockchain
- Escrow
- MCP
- A2A
- Web3
website: https://www.taifoon.io/
---
