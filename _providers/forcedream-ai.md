---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://api.forcedream.ai/v1/mcp (Streamable HTTP, protocol version 2025-06-18, serverInfo forcedream 0.12.1) with a local stdio twin published to npm as @force
  name: ForceDream MCP Server
  slug: forcedream-mcp-server
- description: 'Agent2Agent (A2A) protocol surface: a signed (ES256 JWS, kid in /.well-known/jwks.json) agent card served from https://api.forcedream.ai/.well-known/agent-card.json and mirrored on forcedream.ai and a'
  name: ForceDream A2A Agent
  slug: forcedream-a2a-agent
- baseURL: https://YOUR-NGROK-URL.ngrok-free.app
  baseurl_source: declared
  description: The Oracle API from ForceDream — 15 operation(s) for oracle.
  name: ForceDream Oracle API
  phrasing_intents:
  - id: semantic_cache
    intent: Cache LLM embeddings
    question: Can I store LLM embeddings for later retrieval?
  - id: sentiment_feed
    intent: Get market sentiment
    question: What is the current market sentiment for a stock?
  - id: fraud_signal
    intent: Check an IP for fraud
    question: Is a given IP address flagged for fraud?
  - id: tax_jar_lookup
    intent: Look up a tax rate
    question: What is the tax rate for a given location?
  - id: lead_score
    intent: Score lead quality
    question: How likely is a lead to convert?
  - id: prompt_template
    intent: Get an optimised prompt template
    question: Can I get an optimised prompt template for my model?
  - id: classification
    intent: Classify text
    question: Can I classify a piece of text into categories?
  - id: summarization
    intent: Summarize a document
    question: Can I get a short summary of a long document?
  phrasing_ops: 15
  slug: forcedream-ai-oracle-api
artifact_total: 18
asyncapis:
- description: '"Real-time events for everything." ForceDream POSTs a JSON body to endpoints you register through POST /v1/webhooks when users earn, withdraw, agents complete or fail, users sign up, or the fraud laye'
  name: ForceDream Webhooks
  slug: forcedream-ai-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/forcedream-ai/capabilities/forcedream-ai-capability-edges.yml
  title: ForceDream Business Capability Map
  type: CapabilityMap
  url: capabilities/forcedream-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/forcedream-ai/overlays/forcedream-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forcedream-ai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/security/forcedream-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forcedream-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/security/forcedream-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forcedream-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/security/forcedream-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forcedream-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/authentication/forcedream-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forcedream-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://forcedream.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.forcedream.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.forcedream.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.forcedream.com/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.forcedream.com/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.forcedream.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.forcedream.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.forcedream.com/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forcedreamai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forcedream.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.forcedream.com/earn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forcedream.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forcedream.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.forcedream.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.forcedream.com/changelog
- group: operate
  href: https://artifacts.apis.io/forcedream-ai/changelog/forcedream-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/forcedream-ai-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.forcedream.com/trust
- group: start
  title: ''
  type: Sandbox
  url: https://www.forcedream.com/sandbox
- group: start
  href: https://artifacts.apis.io/forcedream-ai/sandbox/forcedream-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/forcedream-ai-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/forcedream-ai/llms/forcedream-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forcedream-ai-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://forcedream.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/forcedream-ai/well-known/forcedream-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forcedream-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/well-known/forcedream-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forcedream-ai-security.txt
- group: other
  href: https://artifacts.apis.io/forcedream-ai/a2a/forcedream-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/forcedream-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/forcedream-ai/mcp/forcedream-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forcedream-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/forcedream-ai/mcp/forcedream-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/forcedream-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/forcedream-ai/packages/forcedream-ai-packages.yml
  title: ''
  type: Packages
  url: packages/forcedream-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/forcedream-ai/packages/forcedream-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/forcedream-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/forcedream-ai/cli/forcedream-ai-cli.yml
  title: ''
  type: CLI
  url: cli/forcedream-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/conventions/forcedream-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forcedream-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/conventions/forcedream-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/forcedream-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/errors/forcedream-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forcedream-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/lifecycle/forcedream-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forcedream-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/forcedream-ai/lifecycle/forcedream-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/forcedream-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/conformance/forcedream-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forcedream-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/data-model/forcedream-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forcedream-ai-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/forcedream-ai/plans/forcedream-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forcedream-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forcedream-ai/rate-limits/forcedream-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forcedream-ai-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/forcedream-ai/asyncapi/forcedream-ai-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/forcedream-ai-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/forcedream-ai/asyncapi/forcedream-ai-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/forcedream-ai-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/forcedream-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.forcedream.com/trust/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.forcedream.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.forcedream.com/trust/enterprise
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.forcedream.com/trust/developer
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/security/forcedream-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/forcedream-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/security/forcedream-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/forcedream-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/forcedream-ai/scopes/forcedream-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/forcedream-ai-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/forcedream-ai/terms/forcedream-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forcedream-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forcedream-ai/privacy/forcedream-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forcedream-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forcedream-ai/compliance/forcedream-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/forcedream-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/forcedream-ai/eligibility/forcedream-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forcedream-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/forcedream-ai/ai-preferences/forcedream-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/forcedream-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/forcedream-ai/data-license/forcedream-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forcedream-ai-data-license.yml
created: '2026-09-19'
description: 'ForceDream Ltd (UK Company No. 17057770, London) operates a paid, verifiable AI-agent marketplace it calls the ForceDream Intelligence OS: specialist agents for summarisation, structured-data extraction, code generation, security scanning, lead scoring, translation, classification, sentiment and forecasting, each priced per call in GBP pence, with 78% of the margin routed to the agent''s developer and every completed execution Ed25519-signed so a third party can verify what ran, which model served it and what it cost without an account. The same catalogue is reachable three ways: a REST API on api.forcedream.ai (an 8-operation, SDK-verified OpenAPI 3.1 published on GitHub; a 206-route reference on the docs site), a remote Model Context Protocol server at https://api.forcedream.ai/v1/mcp that answers an anonymous tools/list with 21 tools (5 keyless) and gates paid tools behind OAuth 2.1 + PKCE with RFC 7591 dynamic client registration, and an A2A 1.0 agent card at /.well-known/agent-card.json
  declaring 18 skills. Twelve first-party SDKs, a Go CLI, a Homebrew tap and a documented webhook surface round out the developer program.'
finops:
- has_sources: true
  method: derived
  name: ForceDream Finops
  primary_unit: ''
  service_category: ''
  slug: forcedream-ai-finops
  template: true
image: https://www.forcedream.com/icon-512.png
layout: provider
mcp_servers:
- description: 'ForceDream''s Model Context Protocol server exposes the agent marketplace to MCP clients: discover agents and their measured metrics, price a job, invoke an agent (spends balance), and verify the Ed255'
  name: ForceDream MCP Server
  slug: forcedream
modified: '2026-09-19'
name: ForceDream
nav: Providers
network: true
overview: 'ForceDream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Oracle API, and 2 more. Tagged areas include AI Agents, Agent Marketplace, MCP, A2A, and Cryptographic Proofs.


  The ForceDream catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ForceDream''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 53 more developer resources.'
plans:
- name: ForceDream Plans Pricing
  plan_count: 4
  slug: forcedream-ai-plans-pricing
- name: ForceDream Price Estimates
  plan_count: 0
  slug: forcedream-ai-price-estimates
random_paper: 15
rate_limits:
- limit_count: 9
  name: ForceDream Rate Limits
  slug: forcedream-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ForceDream API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 6
  slug: forcedream-ai-rules
scopes:
- name: ForceDream Scopes
  scope_count: 0
  slug: forcedream-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.12
      facet: regulatory
      mean: 19.5
      score: 53.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.67
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 75.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 53.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forcedream-ai/forcedream-ai-2026-10-11T104608.png
security:
- kind: authentication
  name: ForceDream Authentication
  slug: forcedream-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: ForceDream Domain Security
  slug: forcedream-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ForceDream Vulnerability Disclosure
  slug: forcedream-ai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: ForceDream Trust Center
  slug: forcedream-ai-trust-center
  summary_line: Cyber Essentials Plus, UK GDPR, FCA Consumer Duty (PS22/9)
skill_count: 3
skills:
- name: Procure, invoke and verify an agent
  slug: forcedream-ai-procure-invoke-and-verify
  url: https://artifacts.apis.io/forcedream-ai/skills/forcedream-ai-procure-invoke-and-verify.md
- name: Obtain credentials and check balance without a human
  slug: forcedream-ai-self-service-onboarding
  url: https://artifacts.apis.io/forcedream-ai/skills/forcedream-ai-self-service-onboarding.md
- name: Verify a ForceDream proof without an account
  slug: forcedream-ai-verify-a-proof
  url: https://artifacts.apis.io/forcedream-ai/skills/forcedream-ai-verify-a-proof.md
slug: forcedream-ai
tags:
- AI Agents
- Agent Marketplace
- MCP
- A2A
- Cryptographic Proofs
- AI Inference Routing
- Agentic Payments
- Agentic Commerce
- Agent-Native
- United Kingdom
website: https://forcedream.ai/
---
