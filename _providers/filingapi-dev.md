---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: FilingAPI Agentic Access
  operation_count: 36
  slug: filingapi-dev-agentic-access
  summary_line: 36 operations · 8 acting
api_count: 1
apis:
- description: The Admin API from FilingAPI — 7 operation(s) for admin.
  name: FilingAPI Admin API
  slug: filingapi-dev-admin-api
- description: The Calendar API from FilingAPI — 3 operation(s) for calendar.
  name: FilingAPI Calendar API
  slug: filingapi-dev-calendar-api
- description: The Checkout API from FilingAPI — 2 operation(s) for checkout.
  name: FilingAPI Checkout API
  slug: filingapi-dev-checkout-api
- description: The Company API from FilingAPI — 1 operation(s) for company.
  name: FilingAPI Company API
  slug: filingapi-dev-company-api
- description: The Earnings & Filings API API from FilingAPI — 1 operation(s) for earnings & filings api.
  name: FilingAPI Earnings & Filings API
  slug: filingapi-dev-earnings-filings-api-api
- description: The Favicon.ico API from FilingAPI — 1 operation(s) for favicon.ico.
  name: FilingAPI Favicon.ico API
  slug: filingapi-dev-favicon-ico-api
- description: The Filings API from FilingAPI — 4 operation(s) for filings.
  name: FilingAPI Filings API
  slug: filingapi-dev-filings-api
- description: The Health API from FilingAPI — 1 operation(s) for health.
  name: FilingAPI Health API
  slug: filingapi-dev-health-api
- description: The Insiders API from FilingAPI — 2 operation(s) for insiders.
  name: FilingAPI Insiders API
  slug: filingapi-dev-insiders-api
- description: The Mcp API from FilingAPI — 1 operation(s) for mcp.
  name: FilingAPI MCP API
  slug: filingapi-dev-mcp-api
- description: The Model API from FilingAPI — 1 operation(s) for model.
  name: FilingAPI Model API
  slug: filingapi-dev-model-api
- description: The Sectors API from FilingAPI — 4 operation(s) for sectors.
  name: FilingAPI Sectors API
  slug: filingapi-dev-sectors-api
- description: The Signals API from FilingAPI — 1 operation(s) for signals.
  name: FilingAPI Signals API
  slug: filingapi-dev-signals-api
- description: The Signup API from FilingAPI — 1 operation(s) for signup.
  name: FilingAPI Signup API
  slug: filingapi-dev-signup-api
- description: The Transcripts API from FilingAPI — 2 operation(s) for transcripts.
  name: FilingAPI Transcripts API
  slug: filingapi-dev-transcripts-api
- description: The Verify API from FilingAPI — 1 operation(s) for verify.
  name: FilingAPI Verify API
  slug: filingapi-dev-verify-api
- description: The Webhooks API from FilingAPI — 1 operation(s) for webhooks.
  name: FilingAPI Webhooks API
  slug: filingapi-dev-webhooks-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/filingapi-dev/capabilities/filingapi-dev-capability-edges.yml
  title: FilingAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/filingapi-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/filingapi-dev/agentic-access/filingapi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filingapi-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filingapi-dev/rate-limits/filingapi-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filingapi-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filingapi-dev/plans/filingapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filingapi-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/rules/filingapi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/filingapi-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/json-ld/filingapi-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filingapi-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/filingapi-dev/vocabulary/filingapi-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filingapi-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filingapi-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/data-model/filingapi-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filingapi-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/conventions/filingapi-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filingapi-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filingapi-dev/authentication/filingapi-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filingapi-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/filingapi-dev/lifecycle/filingapi-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/filingapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/lifecycle/filingapi-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filingapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/errors/filingapi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filingapi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filingapi-dev/conformance/filingapi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filingapi-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/filingapi-dev/overlays/filingapi-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/filingapi-dev-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/filingapi-dev/mcp/filingapi-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/filingapi-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filingapi-dev/mcp/filingapi-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filingapi-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/filingapi-dev/hosts/filingapi-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filingapi-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/filingapi-dev/security/filingapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filingapi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filingapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://filingapi.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://filingapi.dev/docs
created: '2026-11-07'
description: FilingAPI is a financial data API built for quants, algorithmic traders, and financial analysts, providing structured access to SEC 8-K filings, earnings call transcripts, an earnings calendar, guidance change detection, GICS sector filtering, a macro economic calendar with ARIMA-based consensus forecasts, and AI sentiment signals scored with Claude Haiku. The provider offers both a REST API and a hosted MCP server exposing a documented set of tools for Claude Code, Claude Desktop, Cursor, and other MCP clients, with 8-K ingestion polled from EDGAR RSS within five minutes of SEC publication.
image: https://filingapi.dev/favicon.ico
json_schemas:
- name: RedditPostIn
  property_count: 6
  slug: filingapi-dev-reddit-post-in
- name: TodoIn
  property_count: 2
  slug: filingapi-dev-todo-in
jsonld:
- class_count: 4
  name: Filingapi Dev Context
  property_count: 13
  slug: filingapi-dev-context
layout: provider
mcp_servers:
- description: 'Provider-hosted remote MCP server for FilingAPI. Exposes SEC 8-K filings,

    earnings call transcripts, earnings calendar, guidance change detection,

    sector browsing, company info, and AI sentiment signa'
  name: FilingAPI MCP Server
  slug: filingapi-mcp-server
modified: '2026-11-07'
name: FilingAPI
nav: Providers
network: true
overview: 'FilingAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Admin API, Calendar API, Checkout API, and 14 more. Tagged areas include Financial Data, SEC Filings, Earnings, Macroeconomic, and Sentiment Analysis.


  The FilingAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FilingAPI''s developer surface includes authentication, documentation, API reference, and 20 more developer resources.'
plans:
- name: FilingAPI Plans Pricing
  plan_count: 4
  slug: filingapi-dev-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: FilingAPI Rate Limits
  slug: filingapi-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: FilingAPI API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: filingapi-dev-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 20.6
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.85
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 24.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 54.9
    developer_ergonomics: 21.5
    discoverability: 60.0
    operational_transparency: 35.7
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FilingAPI Authentication
  slug: filingapi-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FilingAPI Domain Security
  slug: filingapi-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: earnings-week-briefing
  slug: filingapi-dev-earnings-week-briefing
  url: https://artifacts.apis.io/filingapi-dev/skills/filingapi-dev-earnings-week-briefing.md
- name: live-sentiment-signals
  slug: filingapi-dev-live-sentiment-signals
  url: https://artifacts.apis.io/filingapi-dev/skills/filingapi-dev-live-sentiment-signals.md
- name: monitor-ticker-filings
  slug: filingapi-dev-monitor-ticker-filings
  url: https://artifacts.apis.io/filingapi-dev/skills/filingapi-dev-monitor-ticker-filings.md
- name: search-filings-by-keyword
  slug: filingapi-dev-search-filings-by-keyword
  url: https://artifacts.apis.io/filingapi-dev/skills/filingapi-dev-search-filings-by-keyword.md
- name: sector-sweep
  slug: filingapi-dev-sector-sweep
  url: https://artifacts.apis.io/filingapi-dev/skills/filingapi-dev-sector-sweep.md
slug: filingapi-dev
tags:
- Financial Data
- SEC Filings
- Earnings
- Macroeconomic
- Sentiment Analysis
- Quantitative Finance
- MCP Server
- REST API
website: https://filingapi.dev/
---
