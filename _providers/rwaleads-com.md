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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RWA Leads Agentic Access
  operation_count: 2
  slug: rwaleads-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing search_signals and get_signal_brief; free preview without a key, full results with a Pro account key.
  name: RWA Leads MCP Server
  slug: rwaleads-com-mcp-server
- description: Token-gated, CORS-enabled JSON resources for ranked leads, scored intent signals, entities and RWA events, authenticated with an account bearer key.
  name: RWA Leads JSON API
  slug: rwaleads-com-json-api
- baseURL: https://rwaleads.com
  baseurl_source: declared
  description: The Signals API from RWA Leads, for signals.
  name: RWA Leads Signals API
  slug: rwaleads-com-signals-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/rwaleads-com/agentic-access/rwaleads-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rwaleads-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rwaleads-com/rate-limits/rwaleads-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rwaleads-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rwaleads-com/plans/rwaleads-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rwaleads-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rwaleads-com/rules/rwaleads-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rwaleads-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rwaleads-com/vocabulary/rwaleads-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rwaleads-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rwaleads-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rwaleads-com/conventions/rwaleads-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rwaleads-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/rwaleads-com/sandbox/rwaleads-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rwaleads-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/rwaleads-com/authentication/rwaleads-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rwaleads-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rwaleads-com/errors/rwaleads-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rwaleads-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rwaleads-com/conformance/rwaleads-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rwaleads-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rwaleads-com/llms/rwaleads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rwaleads-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rwaleads-com/a2a/rwaleads-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rwaleads-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/rwaleads-com/mcp/rwaleads-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rwaleads-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rwaleads-com/mcp/rwaleads-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rwaleads-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rwaleads-com/well-known/rwaleads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rwaleads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rwaleads-com/hosts/rwaleads-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rwaleads-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/rwaleads-com/integrations/rwaleads-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rwaleads-com-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://rwaleads.com/
- group: auth
  href: https://artifacts.apis.io/rwaleads-com/security/rwaleads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rwaleads-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://rwaleads.com/agents
- group: docs
  title: ''
  type: APIReference
  url: https://rwaleads.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://rwaleads.com/setup
- group: operate
  title: ''
  type: Support
  url: https://rwaleads.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://rwaleads.com/pricing
- group: start
  title: ''
  type: Login
  url: https://rwaleads.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rwaleads.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rwaleads.com/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rwaleads.com/legal/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://rwaleads.com/legal/terms
created: '2026-12-23'
description: RWA Leads is a Swiss-first tracker and scored daily feed of real-world-asset (RWA), tokenization and family-office intent signals, re-scored nightly with an explainable 0-100 intent score, the factors behind it and a public source URL for every signal. It exposes the feed to AI agents through a free remote MCP server, an A2A agent card, pay-per-call x402 endpoints (USDC on Base) described by a published OpenAPI, and a bearer-token JSON API for Pro accounts.
image: https://rwaleads.com/opengraph-image?938ab0785444229e
layout: provider
mcp_servers:
- description: Remote MCP server at rwaleads.com over streamable HTTP; 4 tools listed.
  name: RWA Leads MCP Server
  slug: rwa-leads
modified: '2026-12-23'
name: RWA Leads
nav: Providers
network: true
overview: 'RWA Leads publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Signals API, and 2 more. Tagged areas include Company, Real World Assets, Tokenization, Lead Generation, and Financial Data.


  The RWA Leads catalog on APIs.io includes 1 Spectral governance ruleset.


  RWA Leads'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, pricing, and 23 more developer resources.'
plans:
- name: RWA Leads Plans Pricing
  plan_count: 3
  slug: rwaleads-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: RWA Leads Rate Limits
  slug: rwaleads-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: RWA Leads API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: rwaleads-com-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 50.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 56.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: RWA Leads Authentication
  slug: rwaleads-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: RWA Leads Domain Security
  slug: rwaleads-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: find-rwa-intent-signals
  slug: rwaleads-com-find-rwa-intent-signals
  url: https://artifacts.apis.io/rwaleads-com/skills/rwaleads-com-find-rwa-intent-signals.md
slug: rwaleads-com
tags:
- Company
- Real World Assets
- Tokenization
- Lead Generation
- Financial Data
- MCP
- x402
- Market Intelligence
website: https://rwaleads.com/
---
