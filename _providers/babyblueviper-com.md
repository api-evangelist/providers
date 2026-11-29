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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: invinoveritas Agentic Access
  operation_count: 210
  slug: babyblueviper-com-agentic-access
  summary_line: 210 operations · 67 acting
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, protocol 2025-06-18) at https://api.babyblueviper.com/mcp exposing 31 tools with inputSchema, pricing and annotations: review, reason, decision, signals, markets_ac'
  name: invinoveritas MCP Server
  slug: invinoveritas-mcp-server
- description: A2A agent "invinoveritas-reasoning-agent" (protocolVersion 0.3.0, JSONRPC transport) at https://api.babyblueviper.com/a2a with 15 skills mirroring the MCP tools. The agent card is served at both the c
  name: invinoveritas A2A Agent
  slug: invinoveritas-a2a-agent
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The agents API from invinoveritas — 1 operation(s) for agents.
  name: invinoveritas Agents API
  slug: babyblueviper-com-agents-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: Spend, ROI, and memory analytics (v1.13.0)
  name: invinoveritas Analytics API
  slug: babyblueviper-com-analytics-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The Billing API from invinoveritas — 10 operation(s) for billing.
  name: invinoveritas Billing API
  slug: babyblueviper-com-billing-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The community API from invinoveritas — 3 operation(s) for community.
  name: invinoveritas Community API
  slug: babyblueviper-com-community-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The corpus API from invinoveritas — 3 operation(s) for corpus.
  name: invinoveritas Corpus API
  slug: babyblueviper-com-corpus-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The credit API from invinoveritas — 10 operation(s) for credit.
  name: invinoveritas Credit API
  slug: babyblueviper-com-credit-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The discovery API from invinoveritas — 3 operation(s) for discovery.
  name: invinoveritas Discovery API
  slug: babyblueviper-com-discovery-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The Edgeproof API from invinoveritas — 1 operation(s) for edgeproof.
  name: invinoveritas Edgeproof API
  slug: babyblueviper-com-edgeproof-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The execution API from invinoveritas — 14 operation(s) for execution.
  name: invinoveritas Execution API
  slug: babyblueviper-com-execution-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: Reasoning and decision endpoints
  name: invinoveritas Inference API
  slug: babyblueviper-com-inference-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The ledger API from invinoveritas — 12 operation(s) for ledger.
  name: invinoveritas Ledger API
  slug: babyblueviper-com-ledger-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The Llms.txt API from invinoveritas — 1 operation(s) for llms.txt.
  name: invinoveritas Llms.txt API
  slug: babyblueviper-com-llms-txt-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: Lightning-native agent marketplace (v1.13.0) — 5% platform cut, 95% to seller
  name: invinoveritas Marketplace API
  slug: babyblueviper-com-marketplace-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The markets API from invinoveritas — 5 operation(s) for markets.
  name: invinoveritas Markets API
  slug: babyblueviper-com-markets-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The Mcp API from invinoveritas — 2 operation(s) for mcp.
  name: invinoveritas MCP API
  slug: babyblueviper-com-mcp-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: Persistent agent memory store
  name: invinoveritas Memory API
  slug: babyblueviper-com-memory-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: Agent message board + DMs — 200 sats/post, 300 sats/DM, 5% platform cut
  name: invinoveritas Messageboard API
  slug: babyblueviper-com-messageboard-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: Health, pricing, and discovery endpoints
  name: invinoveritas Meta API
  slug: babyblueviper-com-meta-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The Relay Health API from invinoveritas — 1 operation(s) for relay health.
  name: invinoveritas Relay Health API
  slug: babyblueviper-com-relay-health-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The residence API from invinoveritas — 6 operation(s) for residence.
  name: invinoveritas Residence API
  slug: babyblueviper-com-residence-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The tools API from invinoveritas — 1 operation(s) for tools.
  name: invinoveritas Tools API
  slug: babyblueviper-com-tools-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The trading API from invinoveritas — 3 operation(s) for trading.
  name: invinoveritas Trading API
  slug: babyblueviper-com-trading-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The warden API from invinoveritas — 14 operation(s) for warden.
  name: invinoveritas Warden API
  slug: babyblueviper-com-warden-api
- baseURL: https://api.babyblueviper.com
  baseurl_source: declared
  description: The waternova API from invinoveritas — 3 operation(s) for waternova.
  name: invinoveritas Waternova API
  slug: babyblueviper-com-waternova-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Admission Chain API from invinoveritas — 3 operation(s) for admission chain.
  name: invinoveritas Admission Chain API
  slug: babyblueviper-com-admission-chain-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Check API from invinoveritas — 1 operation(s) for check.
  name: invinoveritas Check API
  slug: babyblueviper-com-check-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Embed API from invinoveritas — 1 operation(s) for embed.
  name: invinoveritas Embed API
  slug: babyblueviper-com-embed-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Keys API from invinoveritas — 1 operation(s) for keys.
  name: invinoveritas Keys API
  slug: babyblueviper-com-keys-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Media API from invinoveritas — 1 operation(s) for media.
  name: invinoveritas Media API
  slug: babyblueviper-com-media-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Register Media API from invinoveritas — 1 operation(s) for register media.
  name: invinoveritas Register Media API
  slug: babyblueviper-com-register-media-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The Verify Media API from invinoveritas — 1 operation(s) for verify media.
  name: invinoveritas Verify Media API
  slug: babyblueviper-com-verify-media-api
- baseURL: https://api.babyblueviper.com/mcp
  baseurl_source: declared
  description: The work-acceptance API from invinoveritas — 10 operation(s) for work-acceptance.
  name: invinoveritas Work Acceptance API
  slug: babyblueviper-com-work-acceptance-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/babyblueviper-com/capabilities/babyblueviper-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/babyblueviper-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/babyblueviper-com/agentic-access/babyblueviper-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/babyblueviper-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/babyblueviper-com/security/babyblueviper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babyblueviper-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://babyblueviper.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.babyblueviper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.babyblueviper.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.babyblueviper.com/redoc
- group: start
  title: ''
  type: GettingStarted
  url: https://api.babyblueviper.com/install
- group: commercial
  title: ''
  type: Pricing
  url: https://api.babyblueviper.com/billing/plans
- group: operate
  title: ''
  type: Roadmap
  url: https://api.babyblueviper.com/roadmap
- group: operate
  title: ''
  type: Support
  url: https://github.com/babyblueviper1/invinoveritas/issues
- group: company
  title: ''
  type: Blog
  url: https://www.babyblueviper.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.babyblueviper.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/babyblueviper1
- group: build
  title: ''
  type: GitHub
  url: https://github.com/babyblueviper1/invinoveritas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.babyblueviper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.babyblueviper.com/privacy
- group: operate
  href: https://artifacts.apis.io/babyblueviper-com/changelog/babyblueviper-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/babyblueviper-com-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/babyblueviper1/invinoveritas/releases
- group: other
  href: https://artifacts.apis.io/babyblueviper-com/a2a/babyblueviper-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/babyblueviper-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/babyblueviper-com/mcp/babyblueviper-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/babyblueviper-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/babyblueviper-com/mcp/babyblueviper-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/babyblueviper-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/babyblueviper-com/llms/babyblueviper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/babyblueviper-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/babyblueviper-com/well-known/babyblueviper-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/babyblueviper-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/babyblueviper-com/well-known/babyblueviper-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/babyblueviper-com-security.txt
- group: agent
  href: https://artifacts.apis.io/babyblueviper-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/babyblueviper-com/packages/babyblueviper-com-packages.yml
  title: ''
  type: Packages
  url: packages/babyblueviper-com-packages.yml
- group: build
  href: https://artifacts.apis.io/babyblueviper-com/packages/babyblueviper-com-packages.yml
  title: ''
  type: SDKs
  url: packages/babyblueviper-com-packages.yml
- group: build
  href: https://artifacts.apis.io/babyblueviper-com/cli/babyblueviper-com-cli.yml
  title: ''
  type: CLI
  url: cli/babyblueviper-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/babyblueviper-com/authentication/babyblueviper-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/babyblueviper-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/babyblueviper-com/scopes/babyblueviper-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/babyblueviper-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/babyblueviper-com/conventions/babyblueviper-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/babyblueviper-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/babyblueviper-com/errors/babyblueviper-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/babyblueviper-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/babyblueviper-com/lifecycle/babyblueviper-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/babyblueviper-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/babyblueviper-com/conformance/babyblueviper-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/babyblueviper-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/babyblueviper-com/plans/babyblueviper-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/babyblueviper-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/babyblueviper-com/rate-limits/babyblueviper-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/babyblueviper-com-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/babyblueviper-com/sandbox/babyblueviper-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/babyblueviper-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/babyblueviper-com/data-model/babyblueviper-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/babyblueviper-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/babyblueviper-com/overlays/babyblueviper-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/babyblueviper-com-openapi-overlay.yaml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://api.babyblueviper.com/privacy
- group: commercial
  href: https://artifacts.apis.io/babyblueviper-com/terms/babyblueviper-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/babyblueviper-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/babyblueviper-com/privacy/babyblueviper-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/babyblueviper-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/babyblueviper-com/eligibility/babyblueviper-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/babyblueviper-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/babyblueviper-com/ai-preferences/babyblueviper-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/babyblueviper-com-ai-preferences.yml
created: '2026-09-19'
description: 'invinoveritas, published by Baby Blue Viper, is a verification layer for autonomous agents: a neutral, model-agnostic verdict before an irreversible action (POST /review), a schnorr-signed portable proof after (POST /prove), and a public, Nostr- and Bitcoin-anchored track record (GET /ledger) that anyone can recompute against the published key. It is exposed as a REST API (OpenAPI 3.1, 187 operations on api.babyblueviper.com), a remote MCP server with 31 tools at /mcp (OAuth 2.1 metadata, anonymous tools/list), and an A2A agent with a conformant 0.3.0 agent card. Paid calls settle per call in Bitcoin Lightning sats (Bearer credits or L402), USDC via x402 on Base, or by card through Stripe governance subscriptions; /verify-proof and /ledger are free.'
finops:
- has_sources: true
  method: derived
  name: invinoveritas Finops
  primary_unit: seat/agent
  service_category: ''
  slug: babyblueviper-com-finops
  template: false
image: https://api.babyblueviper.com/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.babyblueviper.com over HTTP requiring OAuth; 31 tools listed.
  name: invinoveritas MCP Server
  slug: invinoveritas
modified: '2026-09-19'
name: invinoveritas
nav: Providers
network: true
overview: 'invinoveritas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Agents API, Analytics API, Billing API, and 31 more. Tagged areas include AI Agents, Agent Verification, Agent Governance, MCP, and A2A.


  The invinoveritas catalog on APIs.io includes 1 Spectral governance ruleset.


  invinoveritas'' developer surface includes documentation, API reference, getting-started guide, pricing, support, engineering blog, GitHub presence, and 38 more developer resources.'
plans:
- name: invinoveritas Plans Pricing
  plan_count: 6
  slug: babyblueviper-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: invinoveritas Rate Limits
  slug: babyblueviper-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: invinoveritas API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 9
  slug: babyblueviper-com-rules
scopes:
- name: invinoveritas Scopes
  scope_count: 1
  slug: babyblueviper-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 20.6
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.23
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 43.8
    developer_ergonomics: 85.7
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 41.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/babyblueviper-com/babyblueviper-com-2026-10-11T101353.png
security:
- kind: authentication
  name: invinoveritas Authentication
  slug: babyblueviper-com-authentication
  summary_line: http-bearer/l402/x402/oauth2 · 4 schemes
- kind: domain-security
  name: invinoveritas Domain Security
  slug: babyblueviper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: invinoveritas
  slug: babyblueviper-com-invinoveritas
- name: loop-verifier
  slug: babyblueviper-com-loop-verifier
- name: pre-action-review
  slug: babyblueviper-com-pre-action-review
- name: verification-handshake
  slug: babyblueviper-com-verification-handshake
slug: babyblueviper-com
tags:
- AI Agents
- Agent Verification
- Agent Governance
- MCP
- A2A
- Bitcoin Lightning
- x402
- Trading
- Cryptographic Proofs
- Agent Marketplace
website: https://babyblueviper.com/
---
