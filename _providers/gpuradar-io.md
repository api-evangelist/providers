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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GPU Radar Agentic Access
  operation_count: 9
  slug: gpuradar-io-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: 'Remote MCP server over streamable HTTP that lets AI assistants look up live GPU offers, median prices, price history, price drops and game requirements. Tools mirror the REST endpoints; authenticated '
  name: GPU Radar MCP Connector
  slug: gpu-radar-mcp
- baseURL: https://gpuradar.io
  baseurl_source: declared
  description: The Account API from GPU Radar, for account.
  name: GPU Radar Account API
  slug: gpuradar-io-account-api
- baseURL: https://gpuradar.io
  baseurl_source: declared
  description: The Games API from GPU Radar, for games.
  name: GPU Radar Games API
  slug: gpuradar-io-games-api
- baseURL: https://gpuradar.io
  baseurl_source: declared
  description: The GPUs API from GPU Radar, for gpus.
  name: GPU Radar GPUs API
  slug: gpuradar-io-gpus-api
- baseURL: https://gpuradar.io
  baseurl_source: declared
  description: The Offers API from GPU Radar, for offers.
  name: GPU Radar Offers API
  slug: gpuradar-io-offers-api
artifact_total: 19
asyncapis:
- description: ''
  name: Gpuradar Io Webhooks
  slug: gpuradar-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/gpuradar-io/agentic-access/gpuradar-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gpuradar-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gpuradar-io/rate-limits/gpuradar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gpuradar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gpuradar-io/plans/gpuradar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gpuradar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/rules/gpuradar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gpuradar-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/json-ld/gpuradar-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gpuradar-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gpuradar-io/vocabulary/gpuradar-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpuradar-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gpuradar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/asyncapi/gpuradar-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gpuradar-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/data-model/gpuradar-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gpuradar-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/conventions/gpuradar-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gpuradar-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gpuradar-io/security/gpuradar-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gpuradar-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/lifecycle/gpuradar-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gpuradar-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/errors/gpuradar-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gpuradar-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gpuradar-io/conformance/gpuradar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpuradar-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpuradar-io/llms/gpuradar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpuradar-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gpuradar-io/mcp/gpuradar-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gpuradar-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gpuradar-io/mcp/gpuradar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gpuradar-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gpuradar-io/well-known/gpuradar-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gpuradar-io-security.txt
- group: auth
  href: https://artifacts.apis.io/gpuradar-io/well-known/gpuradar-io-prod-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gpuradar-io-prod-security.txt
- group: agent
  href: https://artifacts.apis.io/gpuradar-io/well-known/gpuradar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gpuradar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gpuradar-io/hosts/gpuradar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gpuradar-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gpuradar-io/integrations/gpuradar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gpuradar-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gpuradar-io/vendors/gpuradar-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gpuradar-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gpuradar-io/authentication/gpuradar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gpuradar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gpuradar-io/security/gpuradar-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gpuradar-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gpuradar-io/security/gpuradar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpuradar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpuradar.io/
- group: docs
  title: ''
  type: APIReference
  url: https://gpuradar.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://gpuradar.io/api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gpuradar.io/pricing
- group: start
  title: ''
  type: Login
  url: https://gpuradar.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpuradar.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpuradar.io/privacy
- group: design
  title: ''
  type: Webhooks
  url: https://gpuradar.io/api/webhooks
- group: operate
  title: ''
  type: Support
  url: https://gpuradar.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://gpuradar.io/faq
- group: company
  title: ''
  type: About
  url: https://gpuradar.io/about
- group: company
  title: ''
  type: Twitter
  url: https://x.com/gpuradar_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gpuradar.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://gpuradar.io/privacy
created: '2026-12-25'
description: GPU Radar tracks graphics card prices from shops in many countries, checked several times a day, showing the cheapest offer, the usual price (a 90-day median), price history and a price-per-performance value ranking for each card. It offers a read-only REST API (JSON, OpenAPI 3.1, Bearer keys on paid VIP and Trader plans), signed HMAC webhook price alerts, and a remote MCP connector over streamable HTTP so AI assistants such as Claude, Codex and Cursor can answer GPU buying questions from live prices. Run by Bartłomiej Szabłowski, a sole trader in Olsztyn, Poland.
image: https://gpuradar.io/og/home.png
json_schemas:
- name: OfferPage
  property_count: 5
  slug: gpuradar-io-offer-page
jsonld:
- class_count: 4
  name: Gpuradar Io Context
  property_count: 36
  slug: gpuradar-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at gpuradar.io over streamable HTTP requiring an API key; 9 tools listed.
  name: GPU Radar MCP Server
  slug: gpuradar
modified: '2026-12-25'
name: GPU Radar
nav: Providers
network: true
overview: 'GPU Radar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Games API, GPUs API, and 2 more. Tagged areas include GPU, Graphics Cards, Price Comparison, Price Tracking, and E-Commerce.


  The GPU Radar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GPU Radar''s developer surface includes authentication, API reference, documentation, pricing, support, FAQ, and 34 more developer resources.'
plans:
- name: GPU Radar Plans Pricing
  plan_count: 4
  slug: gpuradar-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: GPU Radar Rate Limits
  slug: gpuradar-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: GPU Radar API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 2
  slug: gpuradar-io-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 19.5
      score: 35.1
      weight: 0.15
    base: 55.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GPU Radar Authentication
  slug: gpuradar-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GPU Radar Domain Security
  slug: gpuradar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GPU Radar Vulnerability Disclosure
  slug: gpuradar-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: gpuradar-io-card-for-a-game
  slug: gpuradar-io-card-for-a-game
  url: https://artifacts.apis.io/gpuradar-io/skills/gpuradar-io-card-for-a-game.md
- name: gpuradar-io-find-best-value-gpu
  slug: gpuradar-io-find-best-value-gpu
  url: https://artifacts.apis.io/gpuradar-io/skills/gpuradar-io-find-best-value-gpu.md
- name: gpuradar-io-watch-price-drops
  slug: gpuradar-io-watch-price-drops
  url: https://artifacts.apis.io/gpuradar-io/skills/gpuradar-io-watch-price-drops.md
slug: gpuradar-io
tags:
- GPU
- Graphics Cards
- Price Comparison
- Price Tracking
- E-Commerce
- Hardware
- MCP
- Webhook
- Price Alerts
website: https://gpuradar.io/
---
