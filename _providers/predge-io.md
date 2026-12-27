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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Predge Agentic Access
  operation_count: 31
  slug: predge-io-agentic-access
  summary_line: 31 operations · 5 acting
api_count: 2
apis:
- baseURL: https://api.predge.io
  baseurl_source: declared
  description: The polymarket API from Predge, for polymarket.
  name: Predge Polymarket API
  slug: predge-io-polymarket-api
- baseURL: https://api.predge.io
  baseurl_source: declared
  description: The prediction-markets API from Predge, for prediction-markets.
  name: Predge Prediction Markets API
  slug: predge-io-prediction-markets-api
- baseURL: https://api.predge.io
  baseurl_source: declared
  description: The settlement-risk API from Predge, for settlement-risk.
  name: Predge Settlement Risk API
  slug: predge-io-settlement-risk-api
- baseURL: https://api.predge.io
  baseurl_source: declared
  description: The sports API from Predge, for sports.
  name: Predge Sports API
  slug: predge-io-sports-api
- baseURL: https://api.predge.io
  baseurl_source: declared
  description: The verdict API from Predge, for verdict.
  name: Predge Verdict API
  slug: predge-io-verdict-api
artifact_total: 18
asyncapis:
- description: ''
  name: Predge Io Webhooks
  slug: predge-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/predge-io/agentic-access/predge-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/predge-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/predge-io/rate-limits/predge-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/predge-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/predge-io/plans/predge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/predge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/predge-io/rules/predge-io-rules.yml
  title: ''
  type: Spectral
  url: rules/predge-io-rules.yml
- group: design
  href: https://artifacts.apis.io/predge-io/vocabulary/predge-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/predge-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/predge-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/predge-io/asyncapi/predge-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/predge-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/predge-io/conventions/predge-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/predge-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/predge-io/scopes/predge-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/predge-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/predge-io/lifecycle/predge-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/predge-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/predge-io/errors/predge-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/predge-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/predge-io/errors/predge-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/predge-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/predge-io/conformance/predge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/predge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/predge-io/llms/predge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/predge-io-llms.txt
- group: other
  href: https://artifacts.apis.io/predge-io/a2a/predge-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/predge-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/predge-io/mcp/predge-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/predge-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/predge-io/mcp/predge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/predge-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/predge-io/well-known/predge-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/predge-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/predge-io/hosts/predge-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/predge-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/predge-io/integrations/predge-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/predge-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/predge-io/vendors/predge-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/predge-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/predge-io/packages/predge-io-packages.yml
  title: ''
  type: SDKs
  url: packages/predge-io-packages.yml
- group: build
  href: https://artifacts.apis.io/predge-io/packages/predge-io-packages.yml
  title: ''
  type: Packages
  url: packages/predge-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/predge-io/authentication/predge-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/predge-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/predge-io/security/predge-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/predge-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/predge-io/security/predge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://predge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://predge.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.predge.io/app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.predge.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://predge.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/predgeAI
- group: start
  title: ''
  type: Login
  url: https://app.predge.io
- group: start
  title: ''
  type: SignUp
  url: https://predge.io/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://predge.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://predge.io/privacy
- group: other
  title: ''
  type: X402
  url: https://api.predge.io/.well-known/x402
- group: other
  title: ''
  type: Subprocessors
  url: https://predge.io/trust
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://predge.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://predge.io/privacy
created: '2026-12-25'
description: 'Predge is a trust and dispute layer for AI-agent payments: it answers whether a paid agent job was delivered with an ed25519-signed verdict that anyone can verify offline, plus a refund recommendation the merchant executes. It also sells Polymarket whale, wallet and smart-money data, signed settlement-risk records read from UMA''s Optimistic Oracle, and signed outcome attestations, priced per call in USDC over the x402 payment protocol (Base, Solana, Arc, Monad, Algorand), with a hosted OAuth-protected MCP server, a local npm MCP server, and on-chain verdict and escrow contracts on several EVM chains.'
image: https://predge.io/opengraph-image?99460f907f820d2a
layout: provider
mcp_servers:
- description: Remote MCP server at app.predge.io requiring OAuth; 20 tools listed.
  name: Predge MCP
  slug: predge-mcp
modified: '2026-12-25'
name: Predge
nav: Providers
network: true
overview: 'Predge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Polymarket API, Prediction Markets API, Settlement Risk API, and 2 more. Tagged areas include Company, AI Agents, Payments, x402, and Prediction Markets.


  The Predge catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Predge''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Predge Plans Pricing
  plan_count: 32
  slug: predge-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 8
  name: Predge Rate Limits
  slug: predge-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Predge API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: predge-io-rules
scopes:
- name: Predge Scopes
  scope_count: 1
  slug: predge-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 19.5
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Predge Authentication
  slug: predge-io-authentication
  summary_line: apiKey/x402/oauth2/http-bearer · 4 schemes
- kind: domain-security
  name: Predge Domain Security
  slug: predge-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Predge Trust Center
  slug: predge-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: predge-io-check-settlement-risk
  slug: predge-io-check-settlement-risk
  url: https://artifacts.apis.io/predge-io/skills/predge-io-check-settlement-risk.md
- name: predge-io-follow-smart-money
  slug: predge-io-follow-smart-money
  url: https://artifacts.apis.io/predge-io/skills/predge-io-follow-smart-money.md
- name: predge-io-request-delivery-verdict
  slug: predge-io-request-delivery-verdict
  url: https://artifacts.apis.io/predge-io/skills/predge-io-request-delivery-verdict.md
slug: predge-io
tags:
- Company
- AI Agents
- Payments
- x402
- Prediction Markets
- Polymarket
- Attestation
- Disputes
- Blockchain
- MCP
website: https://predge.io/
---
