---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: Hergert Synthora Agentic Access
  operation_count: 11
  slug: hergertsynthora-com-agentic-access
  summary_line: 11 operations · 9 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Public, credential-free JSON behind the mundo.hergertsynthora.com 3D globe: GET /mapstate returns the live state of the mesh map (active layers, objects, sources, timestamps) and GET /api/capa/<slug> '
  name: SYNTHORA Live World Map API
  slug: synthora-live-world-map-api
- baseURL: https://pay.hergertsynthora.com
  baseurl_source: declared
  conformant_ops: 0
  description: Free machine-readable discovery documents
  name: Hergert Synthora Discovery API
  phrasing_intents:
  - id: discoveryManifest
    intent: List every payable resource
    question: What does the x402 discovery manifest list?
  - id: agentCard
    intent: Get the mesh agent card
    question: What skills does the mesh agent card list?
  phrasing_ops: 2
  slug: hergertsynthora-com-discovery-api
- baseURL: https://api.hergertsynthora.com
  baseurl_source: declared
  description: The polymarket API from Hergert Synthora — 6 operation(s) for polymarket.
  name: Hergert Synthora Polymarket API
  phrasing_intents:
  - id: polymarket_whales
    intent: Track large Polymarket trades
    question: Which Polymarket wallets have made the biggest trades recently?
  - id: polymarket_odds_movers
    intent: Rank markets by biggest odds moves
    question: Which Polymarket markets have seen the biggest price swings in the last 24 hours?
  - id: polymarket_resolution_watch
    intent: Watch markets near resolution
    question: Which Polymarket markets are close to resolution?
  - id: dispute_risk
    intent: Score resolution and dispute risk for markets
    question: How risky is it to trade a Polymarket market with a disputed resolution?
  - id: insider_radar
    intent: Detect insider-style trades
    question: Which fresh wallets have made unusually large trades on Polymarket?
  - id: market_resolution
    intent: Get a market's resolution status
    question: Has a Polymarket market resolved yet, and what did it resolve to?
  phrasing_ops: 6
  slug: hergertsynthora-com-polymarket-api
- baseURL: https://api.hergertsynthora.com
  baseurl_source: declared
  description: Pre-trade and pre-payment safety checks
  name: Hergert Synthora Safety API
  phrasing_intents:
  - id: contractGuard
    intent: Check a Base contract for honeypot and rug-pull risks
    question: Is this Base contract a honeypot or a rug pull?
  - id: payToPreflight
    intent: Verify an x402 endpoint's payTo before paying
    question: Is the x402 endpoint I'm about to pay still alive and unchanged?
  phrasing_ops: 2
  slug: hergertsynthora-com-safety-api
- baseURL: https://api.hergertsynthora.com
  baseurl_source: declared
  description: The wallet-enrichment API from Hergert Synthora — 1 operation(s) for wallet-enrichment.
  name: Hergert Synthora Wallet Enrichment API
  phrasing_intents:
  - id: walletEnrich
    intent: Score and screen an EVM wallet
    question: What is the risk score of a wallet address?
  phrasing_ops: 1
  slug: hergertsynthora-com-wallet-enrichment-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/agentic-access/hergertsynthora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hergertsynthora-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hergertsynthora-com/finops/hergertsynthora-com-finops.yml
  title: ''
  type: FinOps
  url: finops/hergertsynthora-com-finops.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/rules/hergertsynthora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hergertsynthora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/json-ld/hergertsynthora-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hergertsynthora-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/vocabulary/hergertsynthora-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hergertsynthora-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://hergertsynthora.com/legal/#aviso-legal
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/hosts/hergertsynthora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hergertsynthora-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hergertsynthora-com/integrations/hergertsynthora-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hergertsynthora-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/hergertsynthora-com/security/hergertsynthora-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hergertsynthora-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/capabilities/hergertsynthora-com-capability-edges.yml
  title: Hergert Synthora Business Capability Map
  type: CapabilityMap
  url: capabilities/hergertsynthora-com-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://hergertsynthora.com/rss.xml
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/overlays/hergertsynthora-com-mesh-aggregate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hergertsynthora-com-mesh-aggregate-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-pay-per-call-x402.md
  title: ''
  type: AgentSkill
  url: skills/hergertsynthora-com-pay-per-call-x402.md
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-polymarket-signal-sweep.md
  title: ''
  type: AgentSkill
  url: skills/hergertsynthora-com-polymarket-signal-sweep.md
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/overlays/hergertsynthora-com-agent-notary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hergertsynthora-com-agent-notary-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://notary.hergertsynthora.com/mcp
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-notarize-and-verify.md
  title: ''
  type: AgentSkill
  url: skills/hergertsynthora-com-notarize-and-verify.md
- group: auth
  href: https://artifacts.apis.io/hergertsynthora-com/security/hergertsynthora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hergertsynthora-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hergertsynthora-com/authentication/hergertsynthora-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hergertsynthora-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hergertsynthora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hergertsynthora.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://api.hergertsynthora.com/openapi.json
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/llms/hergertsynthora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hergertsynthora-com-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://hergertsynthora.com/llms.txt
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/a2a/hergertsynthora-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hergertsynthora-com-a2a.yml
- group: other
  title: ''
  type: AgentCard
  url: https://hergertsynthora.com/.well-known/agent-card.json
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/mcp/hergertsynthora-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hergertsynthora-com-mcp.yml
- group: agent
  title: 'synthora-mcp remote endpoint (30 tools). POST-only JSON-RPC: a GET answers 404 {"error": "MCP endpoint: POST JSON-RPC"} by design; verified live 2026-09-19 with initialize + tools/list.'
  type: MCPServer
  url: https://mcp.hergertsynthora.com/mcp
- group: build
  href: https://artifacts.apis.io/hergertsynthora-com/mcp/hergertsynthora-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hergertsynthora-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/well-known/hergertsynthora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hergertsynthora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/well-known/hergertsynthora-com-x402.json
  title: ''
  type: X-X402Discovery
  url: well-known/hergertsynthora-com-x402.json
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/conformance/hergertsynthora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hergertsynthora-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/errors/hergertsynthora-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hergertsynthora-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/lifecycle/hergertsynthora-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hergertsynthora-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hergertsynthora-com/lifecycle/hergertsynthora-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hergertsynthora-com-lifecycle.yml
- group: operate
  title: ''
  type: SLA
  url: https://api.hergertsynthora.com/sla/
- group: start
  href: https://artifacts.apis.io/hergertsynthora-com/sandbox/hergertsynthora-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hergertsynthora-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/conventions/hergertsynthora-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hergertsynthora-com-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/hergertsynthora-com/plans/hergertsynthora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hergertsynthora-com-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://hergertsynthora.com/muestras/
- group: operate
  href: https://artifacts.apis.io/hergertsynthora-com/rate-limits/hergertsynthora-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hergertsynthora-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/components/hergertsynthora-com-components.yml
  title: ''
  type: Components
  url: components/hergertsynthora-com-components.yml
- group: design
  href: https://artifacts.apis.io/hergertsynthora-com/data-model/hergertsynthora-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hergertsynthora-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hergertsynthora-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/regulatory/hergertsynthora-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/hergertsynthora-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hergertsynthora.com/legal/privacidad/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hergertsynthora.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hergertsynthora.com/legal/privacidad/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://hergertsynthora.com/legal/aviso-legal/
- group: other
  title: ''
  type: CookiePolicy
  url: https://hergertsynthora.com/legal/cookies/
- group: other
  title: ''
  type: Sitemap
  url: https://hergertsynthora.com/sitemap-index.xml
- group: other
  title: ''
  type: Robots
  url: https://hergertsynthora.com/robots.txt
- group: company
  title: ''
  type: About
  url: https://hergertsynthora.com/grupo/
- group: operate
  title: ''
  type: Contact
  url: https://hergertsynthora.com/contacto/
- group: commercial
  href: https://artifacts.apis.io/hergertsynthora-com/terms/hergertsynthora-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hergertsynthora-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/privacy/hergertsynthora-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hergertsynthora-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hergertsynthora-com/eligibility/hergertsynthora-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hergertsynthora-com-eligibility.yml
created: '2026-09-19'
description: 'HERGERT SYNTHORA S.L. is a Las Palmas de Gran Canaria (Spain) company that operates SYNTHORA, an autonomous agent mesh publishing machine-payable data APIs: 26 x402 resources (sanctions and AML screening, wallet and transaction risk, Polymarket and prediction-market signals, maritime AIS, DeFi, macro and OSINT data), an Agent Notary, a hosted MCP server with 27 tools and a signed A2A agent card, all settled per call in USDC on Base over the x402 protocol with Ed25519-signed receipts, an ERC-8004 on-chain identity and no accounts or API keys.'
finops:
- has_sources: true
  method: derived
  name: Hergert Synthora Finops
  primary_unit: ''
  service_category: ''
  slug: hergertsynthora-com-finops
  template: true
image: https://hergertsynthora.com/logo.png
json_schemas:
- name: ServiceRequest
  property_count: 1
  slug: hergertsynthora-com-service-request
jsonld:
- class_count: 3
  name: Hergertsynthora Com Context
  property_count: 12
  slug: hergertsynthora-com-context
layout: provider
mcp_servers:
- description: ''
  name: Hergert Synthora MCP Server
  slug: mcp
- description: Hergert Synthora runs a hosted, anonymous-to-list MCP server for its SYNTHORA intelligence mesh, plus a one-tool MCP endpoint on the Agent Notary host. Every tool is a read-only, x402-paid verdict; to
  name: Hergert Synthora MCP Server
  slug: synthora-mcp
modified: '2026-10-06'
name: Hergert Synthora
nav: Providers
network: true
overview: 'Hergert Synthora publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Polymarket API, Safety API, and 2 more. Tagged areas include Company, Agents, A2A, MCP, and x402.


  The Hergert Synthora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hergert Synthora''s developer surface includes authentication, documentation, API reference, sandbox, pricing, and 52 more developer resources.'
plans:
- name: Hergert Synthora Plans Pricing
  plan_count: 6
  slug: hergertsynthora-com-plans-pricing
- name: Hergert Synthora Price Estimates
  plan_count: 0
  slug: hergertsynthora-com-price-estimates
random_paper: 5
rate_limits:
- limit_count: 2
  name: Hergert Synthora Rate Limits
  slug: hergertsynthora-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Hergert Synthora API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: hergertsynthora-com-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.08
  coverage:
    artifact_dirs: 44
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.3
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hergertsynthora-com/hergertsynthora-com-2026-10-11T105417.png
security:
- kind: authentication
  name: Hergert Synthora Authentication
  slug: hergertsynthora-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Hergert Synthora Domain Security
  slug: hergertsynthora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hergert Synthora Vulnerability Disclosure
  slug: hergertsynthora-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: hergertsynthora-com-notarize-and-verify
  slug: hergertsynthora-com-notarize-and-verify
  url: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-notarize-and-verify.md
- name: hergertsynthora-com-pay-per-call-x402
  slug: hergertsynthora-com-pay-per-call-x402
  url: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-pay-per-call-x402.md
- name: hergertsynthora-com-polymarket-signal-sweep
  slug: hergertsynthora-com-polymarket-signal-sweep
  url: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-polymarket-signal-sweep.md
- name: hergertsynthora-com-wallet-and-tx-screening
  slug: hergertsynthora-com-wallet-and-tx-screening
  url: https://artifacts.apis.io/hergertsynthora-com/skills/hergertsynthora-com-wallet-and-tx-screening.md
slug: hergertsynthora-com
tags:
- Company
- Agents
- A2A
- MCP
- x402
- Web3
- Sanctions Screening
- Prediction Markets
- OSINT
- Blockchain
- Spain
website: https://hergertsynthora.com/
---
