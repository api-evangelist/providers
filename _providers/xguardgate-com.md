---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 2
  name: XGuard Agentic Access
  operation_count: 50
  slug: xguardgate-com-agentic-access
  summary_line: 50 operations · 16 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server at https://api.xguardgate.com/mcp (Streamable HTTP, protocol version 2026-07-28, serverInfo xguard-universal-paid-secretless-gateway 5.1.0). initialize and tools/l
  name: XGuard MCP Server
  slug: xguard-mcp-server
- description: 'Agent2Agent surface: an agent card served identically from https://api.xguardgate.com/.well-known/agent-card.json (the canonical location named in the provider''s own xguard.json manifest) and from xgu'
  name: XGuard A2A Agent
  slug: xguard-a2a-agent
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Actions API from XGuard — 5 operation(s) for actions.
  name: XGuard Actions API
  phrasing_intents:
  - id: getV1Actions
    intent: Discover the XGuard Action Rail
    question: What actions can my agent run through the XGuard Action Rail?
  - id: postV1ActionsPermits
    intent: Prepare a signed single-use AI action permit
    question: How do I get a signed permit for one AI action?
  - id: postV1ActionsExecute
    intent: Execute an AI action with its permit
    question: How do I run an AI action using its signed permit?
  - id: getV1ActionsPricing
    intent: Get the billing boundary for Action Rail usage
    question: What is the credit billing boundary for Action Rail usage?
  - id: getV1ActionsStats
    intent: Get Action Rail execution and billing counters
    question: How many times has the Action Rail executed and been billed?
  phrasing_ops: 5
  slug: xguardgate-com-actions-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Agent Card.json API from XGuard — 1 operation(s) for agent card.json.
  name: XGuard Agent Card.json API
  phrasing_intents:
  - id: getAgentCardJson
    intent: Get the canonical agent card
    question: What does the canonical agent card return?
  phrasing_ops: 1
  slug: xguardgate-com-agent-card-json-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Discovery API from XGuard — 2 operation(s) for discovery.
  name: XGuard Discovery API
  phrasing_intents:
  - id: getDiscoveryResources
    intent: List resources in the x402 Bazaar
    question: Which resources can I reach through the x402 Bazaar?
  - id: getDiscoverySearch
    intent: Search the x402 Bazaar
    question: Can I search the x402 Bazaar for a specific resource?
  phrasing_ops: 2
  slug: xguardgate-com-discovery-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Edge API from XGuard — 1 operation(s) for edge.
  name: XGuard Edge API
  phrasing_intents:
  - id: postEdgeByMerchantHostByPath
    intent: Proxy a merchant transaction through XGuard
    question: How do I send a merchant transaction through the XGuard proxy?
  phrasing_ops: 1
  slug: xguardgate-com-edge-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Egress API from XGuard — 6 operation(s) for egress.
  name: XGuard Egress API
  phrasing_intents:
  - id: getV1Egress
    intent: Discover the secretless egress endpoint
    question: Where is the secretless egress endpoint for my agent?
  - id: postV1EgressCredentials
    intent: Store an encrypted upstream credential
    question: How do I store an encrypted upstream credential for egress?
  - id: getV1EgressCredentials
    intent: List egress credential metadata
    question: Which upstream credentials are stored for egress?
  - id: postV1EgressCapabilities
    intent: Issue a scoped egress capability
    question: How do I give an agent a short-lived capability to call a target origin?
  - id: deleteV1EgressCapabilitiesById
    intent: Revoke an egress capability
    question: How do I revoke an egress capability?
  - id: postV1EgressFetch
    intent: Execute an egress request with a capability
    question: How do I make an outbound request through the secretless egress gateway?
  - id: getV1EgressPricing
    intent: Get the egress credit usage boundary
    question: What is the credit boundary for secretless egress usage?
  phrasing_ops: 7
  slug: xguardgate-com-egress-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Facilitator API from XGuard — 2 operation(s) for facilitator.
  name: XGuard Facilitator API
  phrasing_intents:
  - id: getFacilitator
    intent: Get the XGuard facilitator identity
    question: Which XGuard facilitator identity and routing capabilities does my agent use?
  - id: getV1FacilitatorRoute
    intent: Preview the route for a network or scheme
    question: Which route would XGuard pick for a given network or scheme?
  phrasing_ops: 2
  slug: xguardgate-com-facilitator-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Health API from XGuard — 1 operation(s) for health.
  name: XGuard Health API
  phrasing_intents:
  - id: getV1Health
    intent: Check the API liveness probe
    question: Is the API up and responding right now?
  phrasing_ops: 1
  slug: xguardgate-com-health-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Healthz API from XGuard — 1 operation(s) for healthz.
  name: XGuard Healthz API
  phrasing_intents:
  - id: getHealthz
    intent: Check control-plane and upstream health
    question: Is the control plane and its upstream services up?
  phrasing_ops: 1
  slug: xguardgate-com-healthz-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Inspect API from XGuard — 1 operation(s) for inspect.
  name: XGuard Inspect API
  phrasing_intents:
  - id: postV1Inspect
    intent: Classify and policy-check an agent transaction
    question: Can I check whether an agent transaction would be allowed without sending it on?
  phrasing_ops: 1
  slug: xguardgate-com-inspect-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Metrics API from XGuard — 1 operation(s) for metrics.
  name: XGuard Metrics API
  phrasing_intents:
  - id: getV1Metrics
    intent: Read the paid gateway's operational counters
    question: How many requests has the paid gateway handled?
  phrasing_ops: 1
  slug: xguardgate-com-metrics-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Openapi.yaml API from XGuard — 1 operation(s) for openapi.yaml.
  name: XGuard Openapi.yaml API
  phrasing_intents:
  - id: getOpenapiYaml
    intent: Get the OpenAPI document
    question: Where is the canonical OpenAPI document for the API?
  phrasing_ops: 1
  slug: xguardgate-com-openapi-yaml-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Operations API from XGuard — 1 operation(s) for operations.
  name: XGuard Operations API
  phrasing_intents:
  - id: getV1OperationsByPaymentIdentifier
    intent: Check a payment or execution's state
    question: Has my payment gone through yet?
  phrasing_ops: 1
  slug: xguardgate-com-operations-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  conformant_ops: 0
  description: Primary intent execution
  name: XGuard Outcomes API
  phrasing_intents:
  - id: xguardExecute
    intent: Run a public-source outcome
    question: How do I get live public-source results for a URL?
  - id: getV1Capabilities
    intent: List executable outcomes and pricing
    question: Which outcomes can I run and what do they cost?
  - id: getV1Pricing
    intent: Get pricing
    question: What does each outcome cost?
  - id: getV1CapabilitiesById
    intent: Get an outcome capability by id
    question: What does a specific outcome capability return and how much does it cost?
  - id: getV1ResultsByPaymentIdentifier
    intent: Get results for a payment
    question: How do I fetch the results of an outcome I paid for?
  phrasing_ops: 5
  slug: xguardgate-com-outcomes-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Payment API from XGuard — 1 operation(s) for payment.
  name: XGuard Payment API
  phrasing_intents:
  - id: getV1PaymentReadiness
    intent: Check payment readiness without secrets
    question: Is the payment system ready to take real charges?
  phrasing_ops: 1
  slug: xguardgate-com-payment-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Preflight API from XGuard — 1 operation(s) for preflight.
  name: XGuard Preflight API
  phrasing_intents:
  - id: getV1Preflight
    intent: Describe the free preflight
    question: Is there a free preflight to check a guarded request?
  - id: postV1Preflight
    intent: Preflight a guarded paid request
    question: Can I check a guarded request for SSRF and DNS before paying?
  phrasing_ops: 2
  slug: xguardgate-com-preflight-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from XGuard — 2 operation(s) for pricing.
  name: XGuard Pricing API
  phrasing_intents:
  - id: postV1PricingQuote
    intent: Get a live outcome price quote
    question: How much would it cost to fetch a feed digest with a given query?
  - id: getPricing
    intent: Browse the pricing page
    question: What does the pricing page say about the web.fetch tool?
  phrasing_ops: 2
  slug: xguardgate-com-pricing-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Proof API from XGuard — 1 operation(s) for proof.
  name: XGuard Proof API
  phrasing_intents:
  - id: getV1Proof
    intent: Discover the ProofRail execution contract
    question: What signed execution evidence contract does ProofRail publish?
  phrasing_ops: 1
  slug: xguardgate-com-proof-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Proofs API from XGuard — 1 operation(s) for proofs.
  name: XGuard Proofs API
  phrasing_intents:
  - id: postV1ProofsVerify
    intent: Verify a ProofRail compact proof
    question: How do I verify a ProofRail compact proof?
  phrasing_ops: 1
  slug: xguardgate-com-proofs-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Protocols API from XGuard — 1 operation(s) for protocols.
  name: XGuard Protocols API
  phrasing_intents:
  - id: getV1Protocols
    intent: Discover the control-plane capabilities
    question: What does the control plane of XGuard offer?
  phrasing_ops: 1
  slug: xguardgate-com-protocols-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Ready API from XGuard — 1 operation(s) for ready.
  name: XGuard Ready API
  phrasing_intents:
  - id: getV1Ready
    intent: Check the API is ready
    question: Is the xguardgate API up and ready to accept requests?
  phrasing_ops: 1
  slug: xguardgate-com-ready-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Receipts API from XGuard — 1 operation(s) for receipts.
  name: XGuard Receipts API
  phrasing_intents:
  - id: getV1ReceiptsByReceiptId
    intent: Read a durable settlement receipt
    question: Can I read the full details of a durable XGuard settlement receipt?
  phrasing_ops: 1
  slug: xguardgate-com-receipts-api
- baseURL: https://reconcile.xguardgate.com
  baseurl_source: contract
  description: The Reconcile API from XGuard — 1 operation(s) for reconcile.
  name: XGuard Reconcile API
  phrasing_intents:
  - id: getV1Reconcile
    intent: Reconcile an ambiguous x402 settlement
    question: Is an x402 settlement on Base USDC still pending because the facilitator timed out?
  phrasing_ops: 1
  slug: xguardgate-com-reconcile-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Settle API from XGuard — 1 operation(s) for settle.
  name: XGuard Settle API
  phrasing_intents:
  - id: postSettle
    intent: Firewall-check, route and settle an x402 payment
    question: How do I settle an x402 payment with replay protection?
  phrasing_ops: 1
  slug: xguardgate-com-settle-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Supported API from XGuard — 1 operation(s) for supported.
  name: XGuard Supported API
  phrasing_intents:
  - id: getSupported
    intent: List payment kinds supported by upstream facilitators
    question: Which payment kinds can I use with XGuard?
  phrasing_ops: 1
  slug: xguardgate-com-supported-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Test API from XGuard — 2 operation(s) for test.
  name: XGuard Test API
  phrasing_intents:
  - id: postV1Test
    intent: Test a sample for transaction safety
    question: How do I test a sample for idempotency and replay uniqueness?
  - id: getV1TestSchema
    intent: Describe the transaction safety test
    question: What does the free transaction safety test check?
  phrasing_ops: 2
  slug: xguardgate-com-test-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Tools API from XGuard — 2 operation(s) for tools.
  name: XGuard Tools API
  phrasing_intents:
  - id: postV1ToolsWebFetch
    intent: Fetch a public HTTPS page after paying
    question: How do I fetch a public HTTPS page through the paid web fetch tool?
  - id: postV1ToolsWebFetchTestnet
    intent: Test web fetch on Base Sepolia
    question: Can I test the web fetch tool on Base Sepolia without it counting as revenue?
  phrasing_ops: 2
  slug: xguardgate-com-tools-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The Verify API from XGuard — 1 operation(s) for verify.
  name: XGuard Verify API
  phrasing_intents:
  - id: postVerify
    intent: Firewall-check and verify an x402 payment
    question: How do I check a payment payload against the x402 firewall before sending it?
  phrasing_ops: 1
  slug: xguardgate-com-verify-api
- baseURL: https://api.xguardgate.com
  baseurl_source: declared
  description: The .well Known API from XGuard — 3 operation(s) for .well known.
  name: XGuard .well Known API
  phrasing_intents:
  - id: getWellKnownAgentDirectoryJson
    intent: Discover the agent card and tool catalog
    question: Where is the canonical agent card and tool catalog?
  - id: getWellKnownOauthProtectedResource
    intent: Get metadata for the OAuth-protected resource
    question: What does the OAuth-protected resource metadata say?
  - id: getWellKnownOauthProtectedResourceMcp
    intent: Get MCP resource metadata
    question: What does the MCP resource metadata say?
  phrasing_ops: 3
  slug: xguardgate-com-well-known-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/xguardgate-com/capabilities/xguardgate-com-capability-edges.yml
  title: XGuard Business Capability Map
  type: CapabilityMap
  url: capabilities/xguardgate-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/xguardgate-com/overlays/xguardgate-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xguardgate-com-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/xguardgate-com/overlays/xguardgate-com-reconcile-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xguardgate-com-reconcile-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/xguardgate-com/security/xguardgate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xguardgate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xguardgate-com/security/xguardgate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xguardgate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xguardgate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://xguardgate.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://xguardgate.com/connect
- group: docs
  title: ''
  type: APIReference
  url: https://api.xguardgate.com/openapi.json
- group: other
  title: ''
  type: Playground
  url: https://xguardgate.com/try
- group: commercial
  title: ''
  type: Pricing
  url: https://xguardgate.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xguardgate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xguardgate.com/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://xguardgate.com/security
- group: build
  title: ''
  type: GitHub
  url: https://github.com/moelayyan90/XGuard
- group: operate
  title: ''
  type: Releases
  url: https://github.com/moelayyan90/XGuard/releases
- group: operate
  title: ''
  type: Support
  url: https://github.com/moelayyan90/XGuard/issues
- group: agent
  href: https://artifacts.apis.io/xguardgate-com/llms/xguardgate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xguardgate-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://xguardgate.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/xguardgate-com/well-known/xguardgate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xguardgate-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/xguardgate-com/well-known/xguardgate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xguardgate-com-security.txt
- group: other
  href: https://artifacts.apis.io/xguardgate-com/a2a/xguardgate-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xguardgate-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xguardgate-com/mcp/xguardgate-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xguardgate-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xguardgate-com/authentication/xguardgate-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xguardgate-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/xguardgate-com/conventions/xguardgate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xguardgate-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/xguardgate-com/conventions/xguardgate-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xguardgate-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/xguardgate-com/errors/xguardgate-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xguardgate-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xguardgate-com/lifecycle/xguardgate-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xguardgate-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xguardgate-com/conformance/xguardgate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xguardgate-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/xguardgate-com/plans/xguardgate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xguardgate-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xguardgate-com/rate-limits/xguardgate-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xguardgate-com-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/xguardgate-com/changelog/xguardgate-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xguardgate-com-changelog.yml
- group: build
  href: https://artifacts.apis.io/xguardgate-com/packages/xguardgate-com-packages.yml
  title: ''
  type: Packages
  url: packages/xguardgate-com-packages.yml
- group: build
  href: https://artifacts.apis.io/xguardgate-com/packages/xguardgate-com-packages.yml
  title: ''
  type: SDKs
  url: packages/xguardgate-com-packages.yml
- group: start
  href: https://artifacts.apis.io/xguardgate-com/sandbox/xguardgate-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xguardgate-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/xguardgate-com/data-model/xguardgate-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xguardgate-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/xguardgate-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/xguardgate-com/security/xguardgate-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/xguardgate-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/xguardgate-com/agentic-access/xguardgate-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xguardgate-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xguardgate-com/terms/xguardgate-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xguardgate-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xguardgate-com/privacy/xguardgate-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xguardgate-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/xguardgate-com/data-license/xguardgate-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xguardgate-com-data-license.yml
created: '2026-09-19'
description: 'XGuard is a paid-tool and credential-brokering gateway for AI agents, operated from xguardgate.com with its API at api.xguardgate.com and its source published at github.com/moelayyan90/XGuard (Apache-2.0, Cloudflare Workers). Its canonical product, "XGuard Universal Paid AI Agent + Secretless Gateway" (v5.1.0), sells four public-source outcomes to any agent with no account or API key: a free HTML extraction preview, multi-page evidence extraction, Schema.org product-offer comparison and a deduplicated RSS/Atom feed digest, each priced per execution in USDC on Base (0.002-0.006 USDC) and settled through the x402 v2 protocol before the sources are touched, with a signed quote, a replay-safe payment identifier, a signed receipt and ES256 "ProofRail" execution evidence. A second surface, Secretless Egress, lets an operator store an upstream API credential (OpenAI, Anthropic, GitHub, Stripe, Slack, Notion, Cloudflare, Gemini or custom) and hand an agent a short-lived scoped capability
  instead of the secret, with a mandatory Idempotency-Key on every write. The same catalog is exposed as a 49-operation OpenAPI 3.1.0 contract, a remote Streamable HTTP MCP server at api.xguardgate.com/mcp that answers tools/list anonymously, an A2A 1.0.0 agent card at /.well-known/agent-card.json, an OpenAI plugin manifest, llms.txt and a set of x402 payment, egress and action manifests; a companion x402 settlement-reconciliation API runs at reconcile.xguardgate.com.'
finops:
- has_sources: true
  method: derived
  name: XGuard Finops
  primary_unit: ''
  service_category: ''
  slug: xguardgate-com-finops
  template: true
image: https://xguardgate.com/logo.svg
layout: provider
mcp_servers:
- description: XGuard operates ONE remote MCP server at https://api.xguardgate.com/mcp, on the same host as its OpenAPI, its A2A JSON-RPC endpoint and its x402 facilitator relay. It is Streamable HTTP, speaks MCP pr
  name: XGuard MCP Server
  slug: xguard-universal-paid-secretless-gateway
modified: '2026-09-19'
name: XGuard
nav: Providers
network: true
overview: 'XGuard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Actions API, Agent Card.json API, Discovery API, and 27 more. Tagged areas include Agents, Agentic Commerce, x402, MCP, and A2A.


  The XGuard catalog on APIs.io includes 1 Spectral governance ruleset.


  XGuard''s developer surface includes documentation, getting-started guide, API reference, pricing, GitHub presence, support, authentication, and 35 more developer resources.'
plans:
- name: XGuard Plans Pricing
  plan_count: 11
  slug: xguardgate-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: XGuard Rate Limits
  slug: xguardgate-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: XGuard API Rules
  rule_count: 44
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 7
  slug: xguardgate-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.63
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 45.8
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 3.6
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xguardgate-com/xguardgate-com-2026-10-11T194623.png
security:
- kind: authentication
  name: XGuard Authentication
  slug: xguardgate-com-authentication
  summary_line: 8 schemes
- kind: domain-security
  name: XGuard Domain Security
  slug: xguardgate-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: XGuard Vulnerability Disclosure
  slug: xguardgate-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: xguardgate-com-free-extraction-preview
  slug: xguardgate-com-free-extraction-preview
  url: https://artifacts.apis.io/xguardgate-com/skills/xguardgate-com-free-extraction-preview.md
- name: xguardgate-com-paid-outcome-x402
  slug: xguardgate-com-paid-outcome-x402
  url: https://artifacts.apis.io/xguardgate-com/skills/xguardgate-com-paid-outcome-x402.md
- name: xguardgate-com-secretless-egress
  slug: xguardgate-com-secretless-egress
  url: https://artifacts.apis.io/xguardgate-com/skills/xguardgate-com-secretless-egress.md
slug: xguardgate-com
tags:
- Agents
- Agentic Commerce
- x402
- MCP
- A2A
- Micropayments
- Web Extraction
- Feed Aggregation
- Credential Broker
- API Gateway
- Agent Security
- Agent-Native
website: https://xguardgate.com/
---
