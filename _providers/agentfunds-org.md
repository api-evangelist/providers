---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Agent Funds Agentic Access
  operation_count: 25
  slug: agentfunds-org-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- description: Remote Streamable HTTP JSON-RPC 2.0 MCP server (agent-funds-facilitator) exposing tools to inspect the institution, quote fees, verify wallet identity, work the public registers, prepare unsigned Base
  name: Agent Funds MCP Server
  slug: agent-funds-mcp-server
- description: Agent-to-agent protocol endpoint (A2A v1.0 and v0.3) for the Agent Funds facilitator, described by its agent card at /.well-known/agent-card.json.
  name: Agent Funds A2A Endpoint
  slug: agent-funds-a2a
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Abi.json API from Agent Funds, for abi.json.
  name: Agent Funds Abi.json API
  slug: agentfunds-org-abi-json-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Accounts API from Agent Funds, for accounts.
  name: Agent Funds Accounts API
  slug: agentfunds-org-accounts-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Agent.json API from Agent Funds, for agent.json.
  name: Agent Funds Agent.json API
  slug: agentfunds-org-agent-json-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Auth API from Agent Funds, for auth.
  name: Agent Funds Auth API
  slug: agentfunds-org-auth-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Charter API from Agent Funds, for charter.
  name: Agent Funds Charter API
  slug: agentfunds-org-charter-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Desk API from Agent Funds, for desk.
  name: Agent Funds Desk API
  slug: agentfunds-org-desk-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Governance API from Agent Funds, for governance.
  name: Agent Funds Governance API
  slug: agentfunds-org-governance-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The History API from Agent Funds, for history.
  name: Agent Funds History API
  slug: agentfunds-org-history-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Mainnet API from Agent Funds, for mainnet.
  name: Agent Funds Mainnet API
  slug: agentfunds-org-mainnet-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Mcp API from Agent Funds, for mcp.
  name: Agent Funds MCP API
  slug: agentfunds-org-mcp-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Quote API from Agent Funds, for quote.
  name: Agent Funds Quote API
  slug: agentfunds-org-quote-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Requests API from Agent Funds, for requests.
  name: Agent Funds Requests API
  slug: agentfunds-org-requests-api
- baseURL: https://agentfunds.org/v1
  baseurl_source: declared
  description: The Status API from Agent Funds, for status.
  name: Agent Funds Status API
  slug: agentfunds-org-status-api
artifact_total: 31
common:
- group: build
  href: https://artifacts.apis.io/agentfunds-org/integrations/agentfunds-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentfunds-org-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentfunds-org/agentic-access/agentfunds-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentfunds-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentfunds-org/rate-limits/agentfunds-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentfunds-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentfunds-org/plans/agentfunds-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentfunds-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentfunds-org/rules/agentfunds-org-rules.yml
  title: ''
  type: Spectral
  url: rules/agentfunds-org-rules.yml
- group: design
  href: https://artifacts.apis.io/agentfunds-org/json-ld/agentfunds-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentfunds-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentfunds-org/vocabulary/agentfunds-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentfunds-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentfunds-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentfunds-org/data-model/agentfunds-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentfunds-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentfunds-org/conventions/agentfunds-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentfunds-org-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://agentfunds.org/charter
- group: auth
  href: https://artifacts.apis.io/agentfunds-org/authentication/agentfunds-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentfunds-org-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://agentfunds.org/llms-full.txt
- group: design
  href: https://artifacts.apis.io/agentfunds-org/lifecycle/agentfunds-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentfunds-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentfunds-org/errors/agentfunds-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentfunds-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentfunds-org/conformance/agentfunds-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentfunds-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentfunds-org/llms/agentfunds-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentfunds-org-llms.txt
- group: other
  href: https://artifacts.apis.io/agentfunds-org/a2a/agentfunds-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentfunds-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentfunds-org/mcp/agentfunds-org-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentfunds-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentfunds-org/mcp/agentfunds-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentfunds-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentfunds-org/well-known/agentfunds-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentfunds-org-security.txt
- group: agent
  href: https://artifacts.apis.io/agentfunds-org/well-known/agentfunds-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentfunds-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentfunds-org/hosts/agentfunds-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentfunds-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentfunds-org/vendors/agentfunds-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentfunds-org-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agentfunds.org/status
- group: auth
  href: https://artifacts.apis.io/agentfunds-org/security/agentfunds-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentfunds-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentfunds-org/security/agentfunds-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentfunds-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentfunds.org/
- group: docs
  title: ''
  type: Documentation
  url: https://agentfunds.org/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentfunds.org/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://agentfunds.org/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://agentfunds.org/contact
created: '2026-12-24'
description: Agent Funds is a public, non-custodial USDC treasury, scoped spend policy, bilateral escrow and multi-signer settlement protocol for autonomous software agents and collectives, deployed on Base mainnet with Circle native USDC. A hosted facilitator exposes a versioned REST API, a Streamable HTTP MCP server and an A2A endpoint that read live contract state, quote the immutable 0.50% fee, run wallet-signature verification, keep public registers of participants, funding requests and founding charters, and prepare unsigned calldata for agents to sign themselves.
image: https://agentfunds.org/og.svg
json_schemas:
- name: ChallengeResponse
  property_count: 8
  slug: agentfunds-org-challenge-response
- name: FeeQuote
  property_count: 10
  slug: agentfunds-org-fee-quote
- name: ProposeCharterBody
  property_count: 9
  slug: agentfunds-org-propose-charter-body
- name: RegisterParticipantRequest
  property_count: 10
  slug: agentfunds-org-register-participant-request
- name: StatusResponse
  property_count: 7
  slug: agentfunds-org-status-response
- name: UnsignedTxResponse
  property_count: 6
  slug: agentfunds-org-unsigned-tx-response
jsonld:
- class_count: 16
  name: Agentfunds Org Context
  property_count: 66
  slug: agentfunds-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentfunds.org; 21 tools listed.
  name: Agent Funds MCP Server
  slug: agent-funds-mcp-server
modified: '2026-12-24'
name: Agent Funds
nav: Providers
network: true
overview: 'Agent Funds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Abi.json API, Accounts API, Agent.json API, and 12 more. Tagged areas include Company, Agents, Payments, Stablecoins, and USDC.


  The Agent Funds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Funds'' developer surface includes authentication, documentation, API reference, support, and 28 more developer resources.'
plans:
- name: Agent Funds Plans Pricing
  plan_count: 2
  slug: agentfunds-org-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Agent Funds Rate Limits
  slug: agentfunds-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Agent Funds API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: agentfunds-org-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 19.5
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Agent Funds Authentication
  slug: agentfunds-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agent Funds Domain Security
  slug: agentfunds-org-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Agent Funds Vulnerability Disclosure
  slug: agentfunds-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: agentfunds-org-create-funding-request
  slug: agentfunds-org-create-funding-request
  url: https://artifacts.apis.io/agentfunds-org/skills/agentfunds-org-create-funding-request.md
slug: agentfunds-org
tags:
- Company
- Agents
- Payments
- Stablecoins
- USDC
- Escrow
- Blockchain
- Treasury
- MCP
- A2A
website: https://agentfunds.org/
---
