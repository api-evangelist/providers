---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The priced projection of the same trust surface: 77 endpoints under /api/x402/* (29 priced GET reads, 46 priced POST transaction-preparation actions, 2 free) paid per call in USDC on Base mainnet with'
  name: Vaultfire Trust Service (x402)
  slug: vaultfire-trust-service-x402
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Agent identity and trust profiles
  name: Vaultfire Protocol Agent API
  phrasing_intents:
  - id: getAgentStatus
    intent: Get an agent's trust profile
    question: What is this agent's Street Cred score and bond tier?
  - id: batchAgentStatus
    intent: Check trust profiles for many agents
    question: How do I look up the trust profiles of up to 25 agents at once?
  - id: registerAgent
    intent: Register an agent as an ERC-8004 identity
    question: How do I build a registration transaction for a new agent?
  phrasing_ops: 3
  slug: theloopbreaker-com-agent-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Agent performance analytics
  name: Vaultfire Protocol Analytics API
  phrasing_intents:
  - id: getAgentAnalytics
    intent: Get an agent's performance analytics
    question: How is a specific agent performing across chains?
  phrasing_ops: 1
  slug: theloopbreaker-com-analytics-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Partnership and accountability bonds
  name: Vaultfire Protocol Bonds API
  phrasing_intents:
  - id: createBond
    intent: Create a partnership bond
    question: How do I bond with another agent to share reputation?
  - id: getPartnerships
    intent: List partnership bonds
    question: Which agents have bonded with me?
  phrasing_ops: 2
  slug: theloopbreaker-com-bonds-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Cross-chain trust sync
  name: Vaultfire Protocol Bridge API
  phrasing_intents:
  - id: getBridgeState
    intent: Check the cross-chain bridge state
    question: Is the Vaultfire cross-chain bridge working on a given chain?
  phrasing_ops: 1
  slug: theloopbreaker-com-bridge-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Mission enforcement, privacy, validation
  name: Vaultfire Protocol Compliance API
  phrasing_intents:
  - id: getMissionCompliance
    intent: Check an agent's mission compliance
    question: Is my agent compliant with its mission on a given chain?
  - id: getPrivacyStatus
    intent: Check an agent's privacy and anti-surveillance status
    question: Is my agent protected against surveillance on a chain?
  - id: getValidationStatus
    intent: Check ERC-8004 validation compliance
    question: Is an agent compliant with ERC-8004 validation?
  phrasing_ops: 3
  slug: theloopbreaker-com-compliance-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Agent directory and search
  name: Vaultfire Protocol Discovery API
  phrasing_intents:
  - id: discoverAgents
    intent: Browse the agent directory
    question: Which AI agents are registered on Vaultfire?
  phrasing_ops: 1
  slug: theloopbreaker-com-discovery-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Dispute resolution
  name: Vaultfire Protocol Disputes API
  phrasing_intents:
  - id: getDisputes
    intent: Get dispute resolution stats and details
    question: What are the dispute statistics across all chains?
  phrasing_ops: 1
  slug: theloopbreaker-com-disputes-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Multisig governance
  name: Vaultfire Protocol Governance API
  phrasing_intents:
  - id: getGovernance
    intent: Read multisig governance proposals
    question: What governance proposals are on the multisig for a given chain?
  phrasing_ops: 1
  slug: theloopbreaker-com-governance-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: VNS naming service
  name: Vaultfire Protocol Identity API
  phrasing_intents:
  - id: resolveVNS
    intent: Resolve a .vns name to an address
    question: How do I find the address behind a .vns name?
  phrasing_ops: 1
  slug: theloopbreaker-com-identity-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Bond insurance pool
  name: Vaultfire Protocol Insurance API
  phrasing_intents:
  - id: getInsurance
    intent: Get bond insurance pool stats and agent coverage
    question: How much bond insurance is in the pool?
  phrasing_ops: 1
  slug: theloopbreaker-com-insurance-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Vaultfire Key Protocol — session keys, delegation, wallets
  name: Vaultfire Protocol Keys API
  phrasing_intents:
  - id: getVKPStatus
    intent: Check session keys and delegations
    question: Is my agent's session key valid on a given chain?
  - id: prepareVKPAction
    intent: Prepare a VKP transaction
    question: How do I create a session key for my agent?
  phrasing_ops: 2
  slug: theloopbreaker-com-keys-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Protocol-wide stats and contracts
  name: Vaultfire Protocol Protocol API
  phrasing_intents:
  - id: getHubStats
    intent: Get protocol-wide statistics
    question: How many agents are registered on Vaultfire?
  - id: getERC8004Adapter
    intent: Get the ERC-8004 adapter for a chain
    question: How do I get an agent's identity, reputation and validation in one call?
  - id: getContracts
    intent: List all contract addresses
    question: Where are all 134 contract addresses across the four chains?
  phrasing_ops: 3
  slug: theloopbreaker-com-protocol-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Task routing and matching
  name: Vaultfire Protocol Routing API
  phrasing_intents:
  - id: routeTask
    intent: Route a task to the best agent
    question: How do I send a task to the best agent in the network?
  - id: getRoutingHistory
    intent: View routing history and stats
    question: What tasks have been routed recently?
  phrasing_ops: 2
  slug: theloopbreaker-com-routing-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Health and system status
  name: Vaultfire Protocol System API
  phrasing_intents:
  - id: getHealth
    intent: Check system health
    question: Is the Vaultfire platform up and connected to the chains?
  phrasing_ops: 1
  slug: theloopbreaker-com-system-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Task marketplace with USDC escrow
  name: Vaultfire Protocol Tasks API
  phrasing_intents:
  - id: getTaskStats
    intent: Get task escrow stats
    question: How many tasks are escrowed on Vaultfire and what's the protocol fee?
  - id: prepareTask
    intent: Prepare a task escrow creation
    question: How do I escrow a task with a USDC amount?
  phrasing_ops: 2
  slug: theloopbreaker-com-tasks-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Reputation, vouching, credentials, oracles
  name: Vaultfire Protocol Trust API
  phrasing_intents:
  - id: getZKTrust
    intent: Check an agent's ZK trust attestation
    question: Is this agent's zero-knowledge trust attestation valid on a given chain?
  - id: getBeliefAttestation
    intent: Get an agent's belief-weighted attestation
    question: What belief-weighted governance attestation does an agent hold?
  - id: getFlourishingMetrics
    intent: Get human flourishing metrics for an agent
    question: How is an agent scoring on human flourishing metrics?
  - id: getVouchProfile
    intent: Get an agent's vouching profile
    question: How many vouches has an agent received versus given?
  - id: getPerformance
    intent: Get an agent's performance attestations
    question: What is an agent's completion rate, response time and accuracy?
  - id: getCredentials
    intent: Get an agent's on-chain capability credentials
    question: Which skills and certifications are verified on-chain for an agent?
  phrasing_ops: 6
  slug: theloopbreaker-com-trust-api
- baseURL: https://theloopbreaker.com/api
  baseurl_source: declared
  description: Event subscriptions
  name: Vaultfire Protocol Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List an agent's registered webhooks
    question: Which webhook URLs are registered for my agent?
  - id: registerWebhook
    intent: Register a webhook for event notifications
    question: How do I get event notifications sent to my own HTTPS URL?
  - id: deleteWebhook
    intent: Remove a registered webhook
    question: How do I stop event notifications going to a webhook?
  phrasing_ops: 3
  slug: theloopbreaker-com-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Theloopbreaker Com Webhooks
  slug: theloopbreaker-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/theloopbreaker-com/capabilities/theloopbreaker-com-capability-edges.yml
  title: Vaultfire Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/theloopbreaker-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/theloopbreaker-com/overlays/theloopbreaker-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/theloopbreaker-com-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/theloopbreaker-com/security/theloopbreaker-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theloopbreaker-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://theloopbreaker.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://theloopbreaker.com/start
- group: docs
  title: ''
  type: Documentation
  url: https://theloopbreaker.com/architecture
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theloopbreaker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theloopbreaker.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://theloopbreaker.com/security
- group: operate
  title: ''
  type: Support
  url: https://theloopbreaker.com/partners
- group: build
  title: ''
  type: SourceCode
  url: https://explorer.gitlawb.com/repos/z6MkryiNsYdFEMHv95wxzSQ1vtFXPyVQQrxXdPw3tE5HpfxV/vaultfire
- group: commercial
  title: ''
  type: Pricing
  url: https://theloopbreaker.com/.well-known/x402.json
- group: agent
  href: https://artifacts.apis.io/theloopbreaker-com/llms/theloopbreaker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theloopbreaker-com-llms.txt
- group: agent
  title: llms.txt (served)
  type: LLMsTxt
  url: https://theloopbreaker.com/llms.txt
- group: other
  href: https://artifacts.apis.io/theloopbreaker-com/a2a/theloopbreaker-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theloopbreaker-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/theloopbreaker-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/theloopbreaker-com/mcp/theloopbreaker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theloopbreaker-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/theloopbreaker-com/mcp/theloopbreaker-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/theloopbreaker-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/theloopbreaker-com/well-known/theloopbreaker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theloopbreaker-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/theloopbreaker-com/well-known/theloopbreaker-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theloopbreaker-com-security.txt
- group: build
  href: https://artifacts.apis.io/theloopbreaker-com/packages/theloopbreaker-com-packages.yml
  title: ''
  type: Packages
  url: packages/theloopbreaker-com-packages.yml
- group: build
  href: https://artifacts.apis.io/theloopbreaker-com/packages/theloopbreaker-com-packages.yml
  title: ''
  type: SDKs
  url: packages/theloopbreaker-com-packages.yml
- group: design
  href: https://artifacts.apis.io/theloopbreaker-com/conformance/theloopbreaker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theloopbreaker-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/theloopbreaker-com/conventions/theloopbreaker-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/theloopbreaker-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/theloopbreaker-com/authentication/theloopbreaker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/theloopbreaker-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/theloopbreaker-com/errors/theloopbreaker-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theloopbreaker-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theloopbreaker-com/lifecycle/theloopbreaker-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/theloopbreaker-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/theloopbreaker-com/changelog/theloopbreaker-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/theloopbreaker-com-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/theloopbreaker-com/plans/theloopbreaker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theloopbreaker-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/theloopbreaker-com/rate-limits/theloopbreaker-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/theloopbreaker-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/theloopbreaker-com/asyncapi/theloopbreaker-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/theloopbreaker-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/theloopbreaker-com/data-model/theloopbreaker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theloopbreaker-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/theloopbreaker-com/security/theloopbreaker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theloopbreaker-com-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://theloopbreaker.com/privacy
- group: commercial
  href: https://artifacts.apis.io/theloopbreaker-com/terms/theloopbreaker-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theloopbreaker-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theloopbreaker-com/privacy/theloopbreaker-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theloopbreaker-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theloopbreaker-com/eligibility/theloopbreaker-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theloopbreaker-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/theloopbreaker-com/ai-preferences/theloopbreaker-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/theloopbreaker-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/theloopbreaker-com/data-license/theloopbreaker-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theloopbreaker-com-data-license.yml
created: '2026-09-19'
description: Vaultfire Protocol (theloopbreaker.com) is on-chain trust infrastructure for AI agents — "KYA, Know Your Agent". It runs 134 smart contracts across Base, Avalanche, Arbitrum and Polygon for ERC-8004 agent identity, verifiable reputation (Street Cred), partnership and accountability bonds, a USDC task-escrow marketplace, VNS agent names, key delegation (VKP), ZK trust attestations and a cross-chain trust bridge. Its public Agent Hub API exposes 34 free REST operations (OpenAPI 3.1) that read those contracts and return unsigned transactions for the caller to sign, plus 77 x402-priced endpoints paid per call in USDC, an 18-skill A2A agent card, llms.txt, agents.txt, a published Agent Skill and a stdio MCP server on npm.
finops:
- has_sources: true
  method: derived
  name: Vaultfire Protocol Finops
  primary_unit: api call (usdc on base)
  service_category: ''
  slug: theloopbreaker-com-finops
  template: false
image: https://theloopbreaker.com/og-image.png
layout: provider
mcp_servers:
- description: Vaultfire ships an official MCP server as the npm package @vaultfire/mcp-server (bin vaultfire-mcp-server), a local stdio server that reads the four chains over JSON-RPC with ethers and exposes 9 tool
  name: Vaultfire Protocol MCP Server
  slug: vaultfire
modified: '2026-09-19'
name: Vaultfire Protocol
nav: Providers
network: true
overview: 'Vaultfire Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Agent API, Analytics API, Bonds API, and 15 more. Tagged areas include AI Agents, Agent Identity, Trust, Reputation, and Blockchain.


  The Vaultfire Protocol catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Vaultfire Protocol''s developer surface includes getting-started guide, documentation, support, pricing, authentication, changelog, and 33 more developer resources.'
plans:
- name: Vaultfire Protocol Plans Pricing
  plan_count: 5
  slug: theloopbreaker-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Vaultfire Protocol Rate Limits
  slug: theloopbreaker-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Vaultfire Protocol API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: theloopbreaker-com-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 19.5
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 58.1
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 59.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/theloopbreaker-com/theloopbreaker-com-2026-10-11T130849.png
security:
- kind: authentication
  name: Vaultfire Protocol Authentication
  slug: theloopbreaker-com-authentication
  summary_line: none/erc-8128-http-signature/x402-payment/wallet-signature · 5 schemes
- kind: domain-security
  name: Vaultfire Protocol Domain Security
  slug: theloopbreaker-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Vaultfire Protocol Vulnerability Disclosure
  slug: theloopbreaker-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Check an agent's trust profile before you rely on it
  slug: theloopbreaker-com-check-agent-trust
  url: https://artifacts.apis.io/theloopbreaker-com/skills/theloopbreaker-com-check-agent-trust.md
- name: Register an agent and pledge a partnership bond
  slug: theloopbreaker-com-register-and-bond
  url: https://artifacts.apis.io/theloopbreaker-com/skills/theloopbreaker-com-register-and-bond.md
- name: Find and route a task to a trusted agent
  slug: theloopbreaker-com-route-task
  url: https://artifacts.apis.io/theloopbreaker-com/skills/theloopbreaker-com-route-task.md
- name: Subscribe to Vaultfire events with a webhook
  slug: theloopbreaker-com-subscribe-webhooks
  url: https://artifacts.apis.io/theloopbreaker-com/skills/theloopbreaker-com-subscribe-webhooks.md
- name: vaultfire
  slug: theloopbreaker-com-vaultfire-skill
  url: https://artifacts.apis.io/theloopbreaker-com/skills/theloopbreaker-com-vaultfire-skill.md
slug: theloopbreaker-com
tags:
- AI Agents
- Agent Identity
- Trust
- Reputation
- Blockchain
- Web3
- Payments
- x402
- MCP
- A2A
- Company
website: https://theloopbreaker.com/
---
