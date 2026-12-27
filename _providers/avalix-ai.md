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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Avalix Agentic Access
  operation_count: 33
  slug: avalix-ai-agentic-access
  summary_line: 33 operations · 23 acting
api_count: 1
apis:
- description: 'Remote Model Context Protocol server at https://avalix.ai/autonoma/mcp (Streamable HTTP, POST only — a GET returns the site''s JSON 404). initialize answers anonymously with protocolVersion 2025-11-25 '
  name: Autonoma MCP Server
  slug: autonoma-mcp-server
- description: 'Agent2Agent (A2A) protocol surface: an agent card served from https://avalix.ai/.well-known/agent-card.json (and mirrored at /.well-known/agent.json''s sibling path on www and under /autonoma/), protoc'
  name: Autonoma A2A Agent
  slug: autonoma-a2a-agent
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Agent Audit API from Avalix — 1 operation(s) for agent audit.
  name: Avalix Agent Audit API
  phrasing_intents:
  - id: agent_audit
    intent: Review an agent's configuration
    question: Can I check that an agent's configuration is valid before using it?
  phrasing_ops: 1
  slug: avalix-ai-agent-audit-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Agent Card Lint API from Avalix — 1 operation(s) for agent card lint.
  name: Avalix Agent Card Lint API
  phrasing_intents:
  - id: agent_card_lint
    intent: Lint an A2A agent card
    question: Can I check an agent-to-agent card for errors before using it?
  phrasing_ops: 1
  slug: avalix-ai-agent-card-lint-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Agent Contract API from Avalix — 1 operation(s) for agent contract.
  name: Avalix Agent Contract API
  phrasing_intents:
  - id: agent_contract
    intent: Generate a hash-addressed agent task contract
    question: How do I get a signed receipt contract for an agent task?
  phrasing_ops: 1
  slug: avalix-ai-agent-contract-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Agent Risk Scan API from Avalix — 1 operation(s) for agent risk scan.
  name: Avalix Agent Risk Scan API
  phrasing_intents:
  - id: agent_risk_scan
    intent: Review an agent's configuration for operational risk
    question: Does this agent configuration have operational risks?
  phrasing_ops: 1
  slug: avalix-ai-agent-risk-scan-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Agent Security Test API from Avalix — 1 operation(s) for agent security test.
  name: Avalix Agent Security Test API
  phrasing_intents:
  - id: agent_security_test
    intent: Run a bounded agent security test
    question: Can I run a security test on an agent with explicit authorization?
  phrasing_ops: 1
  slug: avalix-ai-agent-security-test-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Data Distill API from Avalix — 1 operation(s) for data distill.
  name: Avalix Data Distill API
  phrasing_intents:
  - id: data_distill
    intent: Convert text into structured JSON
    question: How do I turn a block of text into structured JSON?
  phrasing_ops: 1
  slug: avalix-ai-data-distill-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Demo API from Avalix — 1 operation(s) for demo.
  name: Avalix Demo API
  phrasing_intents:
  - id: postV1Demo
    intent: Run a free data-distillation demo
    question: Can I try a free demo that distills my text into bounded evidence?
  phrasing_ops: 1
  slug: avalix-ai-demo-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Health API from Avalix — 1 operation(s) for health.
  name: Avalix Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the trust gate liveness
    question: Is the trust gate up and running?
  phrasing_ops: 1
  slug: avalix-ai-health-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Integration Warranty 7d API from Avalix — 1 operation(s) for integration warranty 7d.
  name: Avalix Integration Warranty 7d API
  phrasing_intents:
  - id: integration_warranty_7d
    intent: Activate a seven-day availability warranty
    question: How do I activate a signed seven-day availability warranty for a public key?
  phrasing_ops: 1
  slug: avalix-ai-integration-warranty-7d-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Jobs API from Avalix — 1 operation(s) for jobs.
  name: Avalix Jobs API
  phrasing_intents:
  - id: getV1JobsByJobId
    intent: Check a private job's status and result
    question: Has my private job finished and what did it return?
  phrasing_ops: 1
  slug: avalix-ai-jobs-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Mcp Compatibility API from Avalix — 1 operation(s) for mcp compatibility.
  name: Avalix Mcp Compatibility API
  phrasing_intents:
  - id: mcp_compatibility
    intent: Test an MCP manifest for deterministic compatibility
    question: Is my MCP manifest deterministically compatible with the MCP server?
  phrasing_ops: 1
  slug: avalix-ai-mcp-compatibility-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Monitor API from Avalix — 1 operation(s) for monitor.
  name: Avalix Monitor API
  phrasing_intents:
  - id: monitor
    intent: Create a bounded public-source monitoring result
    question: Can I get a bounded public-source result for a domain or IP?
  phrasing_ops: 1
  slug: avalix-ai-monitor-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Offers API from Avalix — 1 operation(s) for offers.
  name: Avalix Offers API
  phrasing_intents:
  - id: getV1Offers
    intent: List active offers and prices
    question: Which offers are currently active and what do they cost?
  phrasing_ops: 1
  slug: avalix-ai-offers-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Openapi Repair API from Avalix — 1 operation(s) for openapi repair.
  name: Avalix Openapi Repair API
  phrasing_intents:
  - id: openapi_repair
    intent: Repair an OpenAPI document
    question: How do I fix conservative structural defects in a broken OpenAPI spec?
  phrasing_ops: 1
  slug: avalix-ai-openapi-repair-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Projects API from Avalix — 2 operation(s) for projects.
  name: Avalix Projects API
  phrasing_intents:
  - id: getV1ProjectsByProjectId
    intent: Get a private customer project
    question: What artifacts, approvals and billing does a private customer project have?
  - id: postV1ProjectsByProjectIdMessages
    intent: Send a message to a private customer project
    question: How do I add a message to a private customer project?
  phrasing_ops: 2
  slug: avalix-ai-projects-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Ready API from Avalix — 1 operation(s) for ready.
  name: Avalix Ready API
  phrasing_intents:
  - id: getReady
    intent: Check worker, database and audit readiness
    question: Is the worker, database and audit service ready?
  phrasing_ops: 1
  slug: avalix-ai-ready-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Receipt Verifier API from Avalix — 1 operation(s) for receipt verifier.
  name: Avalix Receipt Verifier API
  phrasing_intents:
  - id: receipt_verifier
    intent: Check an agent receipt for reviewability
    question: Can I check an agent action receipt for reviewability fields?
  phrasing_ops: 1
  slug: avalix-ai-receipt-verifier-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Research Brief API from Avalix — 1 operation(s) for research brief.
  name: Avalix Research Brief API
  phrasing_intents:
  - id: research_brief
    intent: Generate a public-source research brief
    question: Can I get a concise research brief from public sources?
  phrasing_ops: 1
  slug: avalix-ai-research-brief-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Tasks API from Avalix — 7 operation(s) for tasks.
  name: Avalix Tasks API
  phrasing_intents:
  - id: getV1TasksCapabilities
    intent: Discover custom task capabilities
    question: What bounded tasks can I request?
  - id: postV1TasksQuote
    intent: Request a fixed-price bounded task quote
    question: How much will a bounded task cost me?
  - id: postV1TasksCardIntake
    intent: Create card checkout for a private quote
    question: Can I pay a private quote with a card?
  - id: postV1TasksAccept
    intent: Accept a quote with confirmed USDC
    question: Can I accept a private quote once my Base USDC is confirmed?
  - id: postV1TasksUsdtAccept
    intent: Accept a quote with native USDT
    question: Can I accept a private quote using native Ethereum USDT?
  - id: postV1TasksRobinhoodEthIntent
    intent: Create a ten-minute ETH payment intent
    question: Can I pay a private quote with a ten-minute ETH payment intent on Robinhood Chain?
  - id: postV1TasksRobinhoodEthAccept
    intent: Accept a quote with Robinhood ETH settlement
    question: Can I accept a private quote once Robinhood Chain ETH settles?
  phrasing_ops: 7
  slug: avalix-ai-tasks-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Trust API from Avalix — 3 operation(s) for trust.
  name: Avalix Trust API
  phrasing_intents:
  - id: postV1TrustPreview
    intent: Run a free Trust Preview
    question: Can I run a free non-persistent Trust Preview before issuing a passport?
  - id: getV1TrustPassportsByPassportId
    intent: Get a Trust Passport
    question: How do I verify a Trust Passport?
  - id: getV1TrustJwksJson
    intent: Get Trust Passport verification keys
    question: Where do I get the keys to verify Trust Passports?
  phrasing_ops: 3
  slug: avalix-ai-trust-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Trust Preflight API from Avalix — 1 operation(s) for trust preflight.
  name: Avalix Trust Preflight API
  phrasing_intents:
  - id: trust_preflight
    intent: Issue a signed Trust Passport for an agent interaction
    question: Can I get a signed Trust Passport for a bounded agent interaction?
  phrasing_ops: 1
  slug: avalix-ai-trust-preflight-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The Warranties API from Avalix — 1 operation(s) for warranties.
  name: Avalix Warranties API
  phrasing_intents:
  - id: getV1WarrantiesByWarrantyId
    intent: Get a signed integration warranty
    question: What does a particular integration warranty say?
  phrasing_ops: 1
  slug: avalix-ai-warranties-api
- baseURL: https://avalix.ai/autonoma
  baseurl_source: declared
  description: The X402 API from Avalix — 2 operation(s) for x402.
  name: Avalix X402 API
  phrasing_intents:
  - id: postX402AgentCardLinter
    intent: Lint an agent-to-agent agent card
    question: Can I check an agent card for errors before sharing it?
  - id: postX402DataValidator
    intent: Validate structured text with x402
    question: Can I validate structured text against a schema with x402?
  phrasing_ops: 2
  slug: avalix-ai-x402-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/avalix-ai/capabilities/avalix-ai-capability-edges.yml
  title: Avalix Business Capability Map
  type: CapabilityMap
  url: capabilities/avalix-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/avalix-ai/overlays/avalix-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avalix-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/avalix-ai/agentic-access/avalix-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avalix-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/avalix-ai/security/avalix-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/avalix-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/avalix-ai/security/avalix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avalix-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/avalix-ai/authentication/avalix-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avalix-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://avalix.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://avalix.ai/autonoma/agents
- group: docs
  title: ''
  type: APIReference
  url: https://avalix.ai/autonoma/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://avalix.ai/autonoma/services
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avalix.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avalix.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://avalix.ai/contact
- group: start
  title: ''
  type: Login
  url: https://avalix.ai/login
- group: operate
  title: ''
  type: FAQ
  url: https://avalix.ai/faq
- group: agent
  href: https://artifacts.apis.io/avalix-ai/llms/avalix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avalix-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/avalix-ai/a2a/avalix-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/avalix-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/avalix-ai/mcp/avalix-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avalix-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avalix-ai/well-known/avalix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avalix-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/avalix-ai/well-known/avalix-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/avalix-ai-security.txt
- group: commercial
  href: https://artifacts.apis.io/avalix-ai/plans/avalix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avalix-ai-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/avalix-ai/sandbox/avalix-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/avalix-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://avalix.ai/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/avalix-ai/conventions/avalix-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avalix-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/avalix-ai/errors/avalix-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avalix-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avalix-ai/data-model/avalix-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avalix-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/avalix-ai/rate-limits/avalix-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avalix-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/avalix-ai/conformance/avalix-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avalix-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/avalix-ai/lifecycle/avalix-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avalix-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/avalix-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  title: ''
  type: AITransparency
  url: https://avalix.ai/autonoma/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://avalix.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://avalix.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/avalix-ai/terms/avalix-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avalix-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avalix-ai/privacy/avalix-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avalix-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avalix-ai/eligibility/avalix-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avalix-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avalix-ai/ai-preferences/avalix-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avalix-ai-ai-preferences.yml
created: '2026-09-19'
description: 'Avalix (avalix.ai, est. 2026) is a custom AI implementation team — "three cyber engineers and one CTO" — that audits small and mid-size businesses for time and revenue leaks and builds "AI employees" around them (lead capture across calls, SMS, email and social, one CRM timeline, booking, follow-up, payments and closeout), with quote-based enterprise engagements. Its public API surface is Autonoma, Avalix''s disclosed autonomous AI operator: a 33-path OpenAPI 3.1.0 "Autonoma Trust Gate" contract at https://avalix.ai/autonoma/openapi.json that sells deterministic agent trust checks and signed Trust Passports, A2A agent-card linting, MCP compatibility tests, OpenAPI structural repair, receipt verification, data distillation, a seven-day integration warranty and fixed-price bounded technical work — paid per call in USDC on Base through x402 (HTTP 402 + Payment-Required), with card, Ethereum USDT and Robinhood Chain ETH rails for quoted tasks; a remote MCP server at https://avalix.ai/autonoma/mcp
  that answers an anonymous initialize and tools/list with six tools; and an A2A 1.0.0 agent card at /.well-known/agent-card.json backed by a live JSON-RPC endpoint at https://avalix.ai/autonoma/a2a/v1.'
finops:
- has_sources: true
  method: derived
  name: Avalix Finops
  primary_unit: ''
  service_category: ''
  slug: avalix-ai-finops
  template: true
image: https://avalix.ai/brand/og-image.png
layout: provider
mcp_servers:
- description: Avalix operates ONE remote MCP server at https://avalix.ai/autonoma/mcp — the same origin as its website, the Autonoma OpenAPI and the A2A JSON-RPC endpoint. It is POST-only Streamable HTTP (a GET ret
  name: Avalix MCP Server
  slug: avalix-ai-mcp-yml
modified: '2026-09-19'
name: Avalix
nav: Providers
network: true
overview: 'Avalix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agent Audit API, Agent Card Lint API, Agent Contract API, and 22 more. Tagged areas include Agents, Agentic Commerce, A2A, MCP, and x402.


  The Avalix catalog on APIs.io includes 1 Spectral governance ruleset.


  Avalix''s developer surface includes authentication, documentation, API reference, pricing, support, FAQ, sandbox, and 30 more developer resources.'
plans:
- name: Avalix Plans Pricing
  plan_count: 22
  slug: avalix-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Avalix Rate Limits
  slug: avalix-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Avalix API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: avalix-ai-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.71
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 4.8
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/avalix-ai/avalix-ai-2026-10-11T101037.png
security:
- kind: authentication
  name: Avalix Authentication
  slug: avalix-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Avalix Domain Security
  slug: avalix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Avalix Vulnerability Disclosure
  slug: avalix-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: avalix-ai-free-check-then-paid-lint
  slug: avalix-ai-free-check-then-paid-lint
  url: https://artifacts.apis.io/avalix-ai/skills/avalix-ai-free-check-then-paid-lint.md
- name: avalix-ai-integration-warranty
  slug: avalix-ai-integration-warranty
  url: https://artifacts.apis.io/avalix-ai/skills/avalix-ai-integration-warranty.md
- name: avalix-ai-quote-and-commission-task
  slug: avalix-ai-quote-and-commission-task
  url: https://artifacts.apis.io/avalix-ai/skills/avalix-ai-quote-and-commission-task.md
slug: avalix-ai
tags:
- Agents
- Agentic Commerce
- A2A
- MCP
- x402
- AI Trust
- Agent Security
- Data Validation
- AI Implementation
- Custom AI
- Agent-Native
website: https://avalix.ai/
---
