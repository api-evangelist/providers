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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: LVL LTD CO Agentic Access
  operation_count: 32
  slug: lvlltd-com-agentic-access
  summary_line: 32 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://lvlltd.com/api/mcp (alias /mcp; HTTP JSON-RPC, protocol version 2025-06-18, serverInfo lvlltd-skill-market 1.1.0). initialize and tools/list answer anon
  name: LVL LTD MCP Server
  slug: lvl-ltd-mcp-server
- description: 'Agent2Agent surface: an Ed25519-JWS-signed agent card (protocolVersion 1.0.0, JSONRPC transport, version 1.5.0, JWKS at /.well-known/jwks.json) served from both /.well-known/agent-card.json and the le'
  name: LVL LTD Skill Market A2A Agent
  slug: lvl-ltd-a2a-agent
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The A2a API from LVL LTD CO — 1 operation(s) for a2a.
  name: LVL LTD CO A2a API
  phrasing_intents:
  - id: getApiA2a
    intent: Get the agent card pointer
    question: Where is the agent card pointer endpoint?
  - id: postApiA2a
    intent: Send an A2A JSON-RPC call
    question: How do I call an agent over A2A JSON-RPC?
  phrasing_ops: 2
  slug: lvlltd-com-a2a-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Access API from LVL LTD CO — 1 operation(s) for access.
  name: LVL LTD CO Access API
  phrasing_intents:
  - id: getApiAccess
    intent: Resolve API access for a skill
    question: How do I get API access to a skill?
  phrasing_ops: 1
  slug: lvlltd-com-access-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  description: The Agent Identity API from LVL LTD CO — 1 operation(s) for agent identity.
  name: LVL LTD CO Agent Identity API
  phrasing_intents:
  - id: getApiAgentIdentity
    intent: Get an agent's ERC-8004 identity
    question: How do I get an agent's ERC-8004 identity and local reputation?
  phrasing_ops: 1
  slug: lvlltd-com-agent-identity-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Bundles API from LVL LTD CO — 1 operation(s) for bundles.
  name: LVL LTD CO Bundles API
  phrasing_intents:
  - id: getApiBundles
    intent: List composable skill stacks
    question: What skill stacks can I bundle together?
  phrasing_ops: 1
  slug: lvlltd-com-bundles-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog API from LVL LTD CO — 1 operation(s) for catalog.
  name: LVL LTD CO Catalog API
  phrasing_intents:
  - id: getApiCatalog
    intent: Search the skill catalog
    question: Which skills are available in the marketplace?
  phrasing_ops: 1
  slug: lvlltd-com-catalog-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog.json API from LVL LTD CO — 1 operation(s) for catalog.json.
  name: LVL LTD CO Catalog.json API
  phrasing_intents:
  - id: getCatalogJson
    intent: Get the full skill catalog
    question: What skills are available in the marketplace?
  phrasing_ops: 1
  slug: lvlltd-com-catalog-json-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Esp API from LVL LTD CO — 1 operation(s) for esp.
  name: LVL LTD CO Esp API
  phrasing_intents:
  - id: getApiEsp
    intent: Walk through the Evaluate → Settle → Prove protocol
    question: How do I evaluate a skill before paying for it?
  phrasing_ops: 1
  slug: lvlltd-com-esp-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Eval API from LVL LTD CO — 1 operation(s) for eval.
  name: LVL LTD CO Eval API
  phrasing_intents:
  - id: getApiEval
    intent: Get the ESP eval suite scores
    question: What does the ESP eval suite score for my agent?
  phrasing_ops: 1
  slug: lvlltd-com-eval-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from LVL LTD CO — 1 operation(s) for health.
  name: LVL LTD CO Health API
  phrasing_intents:
  - id: getApiHealth
    intent: Check the API liveness
    question: Is the API up and running right now?
  phrasing_ops: 1
  slug: lvlltd-com-health-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Intent API from LVL LTD CO — 1 operation(s) for intent.
  name: LVL LTD CO Intent API
  phrasing_intents:
  - id: getApiIntent
    intent: Rank skills for a natural language intent
    question: Which skills rank highest for a given natural language request?
  phrasing_ops: 1
  slug: lvlltd-com-intent-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Judges API from LVL LTD CO — 1 operation(s) for judges.
  name: LVL LTD CO Judges API
  phrasing_intents:
  - id: getApiJudges
    intent: List ESP judges
    question: Which skills are available for ESP judges?
  phrasing_ops: 1
  slug: lvlltd-com-judges-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Mandates API from LVL LTD CO — 1 operation(s) for mandates.
  name: LVL LTD CO Mandates API
  phrasing_intents:
  - id: getApiMandates
    intent: List AP2 mandates for a wallet
    question: Which AP2 mandates are set up on my wallet?
  - id: postApiMandates
    intent: Create or revoke an AP2 mandate
    question: How do I set up a standing AP2 mandate on a wallet?
  phrasing_ops: 2
  slug: lvlltd-com-mandates-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from LVL LTD CO — 1 operation(s) for mcp.
  name: LVL LTD CO MCP API
  phrasing_intents:
  - id: getApiMcp
    intent: Get MCP server info and tools
    question: What tools does the MCP server offer?
  - id: postApiMcp
    intent: Send an MCP JSON-RPC request
    question: How do I call an MCP tool over JSON-RPC?
  phrasing_ops: 2
  slug: lvlltd-com-mcp-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Meter API from LVL LTD CO — 1 operation(s) for meter.
  name: LVL LTD CO Meter API
  phrasing_intents:
  - id: getApiMeter
    intent: Check the meter budget and challenge
    question: What is my current meter budget and per-call challenge?
  - id: postApiMeter
    intent: Set a meter cap or record use
    question: How do I cap my metered usage?
  phrasing_ops: 2
  slug: lvlltd-com-meter-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  description: The Pay API from LVL LTD CO — 1 operation(s) for pay.
  name: LVL LTD CO Pay API
  phrasing_intents:
  - id: getApiPay
    intent: Challenge a skill with an x402 payment
    question: How do I get an x402 payment challenge for a skill?
  - id: postApiPay
    intent: Unlock a sealed pack with a USDC payment
    question: How do I unlock a sealed pack after paying in USDC?
  phrasing_ops: 2
  slug: lvlltd-com-pay-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Proof API from LVL LTD CO — 1 operation(s) for proof.
  name: LVL LTD CO Proof API
  phrasing_intents:
  - id: getApiProof
    intent: Read the confirmed unlock ledger
    question: Is there a confirmed ledger of unlock events I can read?
  phrasing_ops: 1
  slug: lvlltd-com-proof-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Ready API from LVL LTD CO — 1 operation(s) for ready.
  name: LVL LTD CO Ready API
  phrasing_intents:
  - id: getApiReady
    intent: Check API readiness
    question: Is the API up and ready to use?
  phrasing_ops: 1
  slug: lvlltd-com-ready-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  description: The Revenue API from LVL LTD CO — 1 operation(s) for revenue.
  name: LVL LTD CO Revenue API
  phrasing_intents:
  - id: getApiRevenue
    intent: Get confirmed revenue rollup
    question: What revenue has been confirmed so far?
  phrasing_ops: 1
  slug: lvlltd-com-revenue-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Security API from LVL LTD CO — 1 operation(s) for security.
  name: LVL LTD CO Security API
  phrasing_intents:
  - id: getApiSecurity
    intent: Get API security scan results
    question: What does the API security scan report say?
  phrasing_ops: 1
  slug: lvlltd-com-security-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Shop API from LVL LTD CO — 1 operation(s) for shop.
  name: LVL LTD CO Shop API
  phrasing_intents:
  - id: getApiShop
    intent: Open the unified agent shop entry
    question: Where is the unified entry point for the agent shop?
  phrasing_ops: 1
  slug: lvlltd-com-shop-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Signals API from LVL LTD CO — 1 operation(s) for signals.
  name: LVL LTD CO Signals API
  phrasing_intents:
  - id: getApiSignals
    intent: List confirmed demand signals
    question: What confirmed demand signals are currently active?
  phrasing_ops: 1
  slug: lvlltd-com-signals-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Skills API from LVL LTD CO — 2 operation(s) for skills.
  name: LVL LTD CO Skills API
  phrasing_intents:
  - id: getSkillsByIdOutlineJson
    intent: Get a skill's outline
    question: What does a skill cover, in brief?
  - id: getSkillsByIdSampleMd
    intent: Get a skill's sample
    question: Can I read a sample of a skill?
  phrasing_ops: 2
  slug: lvlltd-com-skills-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Subscribe API from LVL LTD CO — 1 operation(s) for subscribe.
  name: LVL LTD CO Subscribe API
  phrasing_intents:
  - id: getApiSubscribe
    intent: List recurring plans
    question: What recurring plans are available to subscribe to?
  - id: postApiSubscribe
    intent: Start, renew or cancel a subscription
    question: How do I subscribe to a recurring plan?
  phrasing_ops: 2
  slug: lvlltd-com-subscribe-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Trust API from LVL LTD CO — 1 operation(s) for trust.
  name: LVL LTD CO Trust API
  phrasing_intents:
  - id: getApiTrust
    intent: Get trust scorecards
    question: How trustworthy is a skill provider according to the trust scorecards?
  phrasing_ops: 1
  slug: lvlltd-com-trust-api
- baseURL: https://lvlltd.com/api/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from LVL LTD CO — 1 operation(s) for .well known.
  name: LVL LTD CO .well Known API
  phrasing_intents:
  - id: getWellKnownAgentJson
    intent: Get the signed A2A agent card
    question: Where is the signed agent card for an agent-to-agent connection?
  phrasing_ops: 1
  slug: lvlltd-com-well-known-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/lvlltd-com/capabilities/lvlltd-com-capability-edges.yml
  title: LVL LTD CO Business Capability Map
  type: CapabilityMap
  url: capabilities/lvlltd-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lvlltd-com/overlays/lvlltd-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lvlltd-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lvlltd-com/agentic-access/lvlltd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lvlltd-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lvlltd-com/security/lvlltd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lvlltd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lvlltd-com/security/lvlltd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lvlltd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lvlltd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lvlltd.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://lvlltd.com/docs/REFERENCE.md
- group: start
  title: ''
  type: GettingStarted
  url: https://lvlltd.com/how-to/agent-setup/
- group: operate
  title: ''
  type: Support
  url: https://lvlltd.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omgawdmadeit1
- group: commercial
  title: ''
  type: Pricing
  url: https://lvlltd.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lvlltd.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lvlltd.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://lvlltd.com/security/
- group: other
  href: https://artifacts.apis.io/lvlltd-com/a2a/lvlltd-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lvlltd-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lvlltd-com/mcp/lvlltd-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lvlltd-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lvlltd-com/well-known/lvlltd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lvlltd-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lvlltd-com/well-known/lvlltd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lvlltd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lvlltd-com/llms/lvlltd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lvlltd-com-llms.txt
- group: build
  href: https://artifacts.apis.io/lvlltd-com/packages/lvlltd-com-packages.yml
  title: ''
  type: Packages
  url: packages/lvlltd-com-packages.yml
- group: build
  href: https://artifacts.apis.io/lvlltd-com/packages/lvlltd-com-packages.yml
  title: ''
  type: SDKs
  url: packages/lvlltd-com-packages.yml
- group: design
  href: https://artifacts.apis.io/lvlltd-com/conventions/lvlltd-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lvlltd-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lvlltd-com/conventions/lvlltd-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lvlltd-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lvlltd-com/errors/lvlltd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lvlltd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lvlltd-com/lifecycle/lvlltd-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lvlltd-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lvlltd-com/conformance/lvlltd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lvlltd-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/lvlltd-com/rate-limits/lvlltd-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lvlltd-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lvlltd-com/plans/lvlltd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lvlltd-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lvlltd-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lvlltd-com/data-model/lvlltd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lvlltd-com-data-model.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://lvlltd.com/docs/AGENT-RAILS-2026.md
- group: operate
  title: ''
  type: StatusPage
  url: https://lvlltd.com/monitors/
- group: auth
  href: https://artifacts.apis.io/lvlltd-com/authentication/lvlltd-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lvlltd-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lvlltd-com/scopes/lvlltd-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lvlltd-com-scopes.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lvlltd.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://lvlltd.com/privacy/
- group: other
  href: https://artifacts.apis.io/lvlltd-com/well-known/lvlltd-com-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/lvlltd-com-robots.txt
- group: commercial
  href: https://artifacts.apis.io/lvlltd-com/terms/lvlltd-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lvlltd-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lvlltd-com/privacy/lvlltd-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lvlltd-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lvlltd-com/eligibility/lvlltd-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lvlltd-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lvlltd-com/ai-preferences/lvlltd-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lvlltd-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lvlltd-com/data-license/lvlltd-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lvlltd-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lvlltd.com/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'LVL LTD CO is a sole-operator product lab in Cleveland, Georgia (operator Joseph Lamar Taylor; trade name, LLC registration stated as pending) that runs lvlltd.com, an agent-native marketplace of 250 sealed AI-agent skill packs priced in USDC on Base (chain 8453) and settled over the x402 HTTP 402 protocol. Every skill has a free outline and sample; payment is proven by posting a Base transaction hash (or an EIP-3009 PAYMENT-SIGNATURE) back to /api/pay, and the public /api/proof ledger is the only success signal the operator will stand behind. The same catalog is exposed four ways: a 32-operation OpenAPI 3.1.0 REST contract at /openapi.json, a remote MCP server at /api/mcp that answers an anonymous tools/list with 59 tools, an Ed25519-JWS-signed A2A 1.0.0 agent card at /.well-known/agent-card.json with a JSON-RPC endpoint at /api/a2a, and a full agent map in /llms.txt. Optional AP2 spend mandates, ERC-8004 identity lookups, recurring catalog-access plans and a Coinbase CDP
  facilitator path sit on top of the one-time unlock model.'
finops:
- has_sources: true
  method: derived
  name: LVL LTD CO Finops
  primary_unit: 90 replies
  service_category: ''
  slug: lvlltd-com-finops
  template: false
image: https://lvlltd.com/og-imagine.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at lvlltd.com over HTTP; 59 tools listed.
  name: LVL LTD CO MCP Server
  slug: lvlltd-skill-market
modified: '2026-09-19'
name: LVL LTD CO
nav: Providers
network: true
overview: 'LVL LTD CO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including A2a API, Access API, Agent Identity API, and 24 more. Tagged areas include Agents, Agentic Commerce, Agent Skills, A2A, and MCP.


  The LVL LTD CO catalog on APIs.io includes 1 Spectral governance ruleset.


  LVL LTD CO''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, and 38 more developer resources.'
plans:
- name: LVL LTD CO Plans Pricing
  plan_count: 4
  slug: lvlltd-com-plans-pricing
- name: LVL LTD CO Price Estimates
  plan_count: 0
  slug: lvlltd-com-price-estimates
random_paper: 22
rate_limits:
- limit_count: 1
  name: LVL LTD CO Rate Limits
  slug: lvlltd-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: LVL LTD CO API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 3
  slug: lvlltd-com-rules
scopes:
- name: LVL LTD CO Scopes
  scope_count: 4
  slug: lvlltd-com-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.2
      facet: regulatory
      mean: 15.1
      score: 49.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.83
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 31.8
    contract_quality: 52.5
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lvlltd-com/lvlltd-com-2026-10-11T110618.png
security:
- kind: authentication
  name: LVL LTD CO Authentication
  slug: lvlltd-com-authentication
  summary_line: none/x402-payment-proof · 5 schemes
- kind: domain-security
  name: LVL LTD CO Domain Security
  slug: lvlltd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LVL LTD CO Vulnerability Disclosure
  slug: lvlltd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: ESP evaluate, settle and prove a skill purchase
  slug: lvlltd-com-esp-evaluate-settle-prove
  url: https://artifacts.apis.io/lvlltd-com/skills/lvlltd-com-esp-evaluate-settle-prove.md
- name: lvlltd-x402-shop
  slug: lvlltd-com-x402-shop
  url: https://artifacts.apis.io/lvlltd-com/skills/lvlltd-com-x402-shop.md
slug: lvlltd-com
tags:
- Agents
- Agentic Commerce
- Agent Skills
- A2A
- MCP
- x402
- Micropayments
- Stablecoins
- Marketplace
- Agent-Native
- United States
website: https://lvlltd.com/
---
