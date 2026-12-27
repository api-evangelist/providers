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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Prowl Agentic Access
  operation_count: 10
  slug: prowl-chat-agentic-access
  summary_line: 10 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://prowl.chat
  baseurl_source: declared
  description: The Keys API from Prowl — 2 operation(s) for keys.
  name: Prowl Keys API
  slug: prowl-chat-keys-api
- baseURL: https://prowl.chat
  baseurl_source: declared
  description: The Tools API from Prowl — 3 operation(s) for tools.
  name: Prowl Tools API
  slug: prowl-chat-tools-api
- baseURL: https://prowl.chat
  baseurl_source: declared
  description: The Usage API from Prowl — 2 operation(s) for usage.
  name: Prowl Usage API
  slug: prowl-chat-usage-api
- baseURL: https://prowl.chat
  baseurl_source: declared
  description: The Wallet API from Prowl — 2 operation(s) for wallet.
  name: Prowl Wallet API
  slug: prowl-chat-wallet-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/prowl-chat/capabilities/prowl-chat-capability-edges.yml
  title: Prowl Business Capability Map
  type: CapabilityMap
  url: capabilities/prowl-chat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prowl-chat/agentic-access/prowl-chat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prowl-chat-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prowl-chat/rate-limits/prowl-chat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prowl-chat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prowl-chat/plans/prowl-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prowl-chat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prowl-chat/rules/prowl-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/prowl-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/prowl-chat/json-ld/prowl-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prowl-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/prowl-chat/vocabulary/prowl-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prowl-chat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prowl-chat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prowl-chat/data-model/prowl-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prowl-chat-data-model.yml
- group: build
  href: https://artifacts.apis.io/prowl-chat/cli/prowl-chat-cli.yml
  title: ''
  type: CLI
  url: cli/prowl-chat-cli.yml
- group: auth
  href: https://artifacts.apis.io/prowl-chat/authentication/prowl-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prowl-chat-authentication.yml
- group: design
  href: https://artifacts.apis.io/prowl-chat/errors/prowl-chat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prowl-chat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prowl-chat/conformance/prowl-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prowl-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prowl-chat/llms/prowl-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prowl-chat-llms.txt
- group: other
  href: https://artifacts.apis.io/prowl-chat/a2a/prowl-chat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prowl-chat-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prowl-chat/well-known/prowl-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prowl-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/prowl-chat/hosts/prowl-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prowl-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/prowl-chat/vendors/prowl-chat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prowl-chat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prowl.chat/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prowl.chat/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://prowl.chat/pricing/
- group: start
  title: ''
  type: Login
  url: https://prowl.chat/login/
- group: docs
  title: ''
  type: Documentation
  url: https://prowl.chat/docs/
- group: company
  title: ''
  type: Blog
  url: https://prowl.chat/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://prowl.chat/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://prowl.chat/api-reference
- group: auth
  href: https://artifacts.apis.io/prowl-chat/security/prowl-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prowl-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prowl.chat/
created: '2026-11-22'
description: Prowl provides real‑world market data for AI agents via an MCP server. It aggregates tools across search, ads, SEO, app stores, reviews, social, trends, finance and more, delivering single‑number answers or orchestrated multi‑tool reports with coverage disclosures. The service includes a built-in Prowl Agent and extensive documentation for developers.
image: https://prowl.chat/static/images/og-image.jpg
json_schemas:
- name: ApiKeyCreatedResponse
  property_count: 9
  slug: prowl-chat-api-key-created-response
- name: CreateMCPKeyRequest
  property_count: 6
  slug: prowl-chat-create-mcpkey-request
- name: PricingResponse
  property_count: 4
  slug: prowl-chat-pricing-response
- name: ToolHealthResponse
  property_count: 2
  slug: prowl-chat-tool-health-response
- name: UsageSummaryResponse
  property_count: 9
  slug: prowl-chat-usage-summary-response
- name: WalletBalances
  property_count: 4
  slug: prowl-chat-wallet-balances
jsonld:
- class_count: 18
  name: Prowl Chat Context
  property_count: 57
  slug: prowl-chat-context
layout: provider
modified: '2026-11-22'
name: Prowl
nav: Providers
network: true
overview: 'Prowl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Keys API, Tools API, Usage API, and 1 more. Tagged areas include Company, Artificial Intelligence, Market Data, MCP, and Real-World.


  The Prowl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prowl''s developer surface includes CLI, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: Prowl Plans Pricing
  plan_count: 4
  slug: prowl-chat-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 7
  name: Prowl Rate Limits
  slug: prowl-chat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Prowl API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 5
    warn: 3
  slug: prowl-chat-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 57.4
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prowl Authentication
  slug: prowl-chat-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prowl Domain Security
  slug: prowl-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prowl-chat
tags:
- Company
- Artificial Intelligence
- Market Data
- MCP
- Real-World
website: https://prowl.chat/
---
