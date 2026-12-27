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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AmunCore Agentic Access
  operation_count: 5
  slug: amuncore-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- baseURL: https://amuncore.com
  baseurl_source: spec
  description: Generated CRUD over a table or view exposed as an endpoint on a registered AmunCore application.
  name: AmunCore Dynamic API
  phrasing_intents:
  - id: DynamicApi_GetList
    intent: List records from a dynamic endpoint
    question: How do I fetch all records from a dynamic endpoint?
  - id: DynamicApi_Post
    intent: Insert a record into a dynamic endpoint
    question: How do I add a new record to a dynamic table?
  - id: DynamicApi_GetById
    intent: Fetch one record from a dynamic endpoint
    question: How do I read a single record from a dynamic endpoint by its ID?
  - id: DynamicApi_Put
    intent: Update a record in a dynamic endpoint
    question: How do I update an existing record in a dynamic endpoint?
  - id: DynamicApi_Delete
    intent: Delete a record from a dynamic endpoint
    question: How do I delete a record from a dynamic endpoint?
  phrasing_ops: 5
  slug: amuncore-dynamic-api-api
artifact_total: 17
asyncapis:
- description: ''
  name: Amuncore Webhooks
  slug: amuncore-webhooks
collections:
- collection_type: open
  name: 'AmunCore API Engine: Dynamic API'
  slug: open-amuncore-dynamic-api
common:
- group: other
  href: https://artifacts.apis.io/amuncore/overlays/amuncore-dynamic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amuncore-dynamic-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amuncore/mcp/amuncore-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amuncore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amuncore/agentic-access/amuncore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amuncore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amuncore/security/amuncore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amuncore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amuncore.com
- group: docs
  title: ''
  type: Documentation
  url: https://amuncore.com/swagger
- group: agent
  title: ''
  type: LLMsTxt
  url: https://amuncore.com/llms.txt
- group: docs
  href: https://artifacts.apis.io/amuncore/openapi/_original/amuncore-dynamic-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/amuncore-dynamic-api-openapi.yml
- group: build
  href: https://artifacts.apis.io/amuncore/examples/amuncore-dynamic-api-examples.yml
  title: ''
  type: Examples
  url: examples/amuncore-dynamic-api-examples.yml
- group: other
  href: https://artifacts.apis.io/amuncore/overlays/amuncore-dynamic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amuncore-dynamic-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amuncore/llms/amuncore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amuncore-llms.txt
- group: agent
  href: https://artifacts.apis.io/amuncore/well-known/amuncore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amuncore-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amuncore/mcp/amuncore-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amuncore-mcp.yml
- group: build
  href: https://artifacts.apis.io/amuncore/mcp/amuncore-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amuncore-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amuncore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/amuncore/authentication/amuncore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amuncore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/amuncore/scopes/amuncore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/amuncore-scopes.yml
- group: design
  href: https://artifacts.apis.io/amuncore/conventions/amuncore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amuncore-conventions.yml
- group: design
  href: https://artifacts.apis.io/amuncore/errors/amuncore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amuncore-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/amuncore/rate-limits/amuncore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amuncore-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amuncore/lifecycle/amuncore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amuncore-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amuncore/data-model/amuncore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amuncore-data-model.yml
- group: design
  href: https://artifacts.apis.io/amuncore/conformance/amuncore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amuncore-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amuncore/security/amuncore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amuncore-trust-center.yml
- group: start
  href: https://artifacts.apis.io/amuncore/sandbox/amuncore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amuncore-sandbox.yml
- group: design
  href: https://artifacts.apis.io/amuncore/asyncapi/amuncore-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amuncore-webhooks.yml
- group: build
  href: https://artifacts.apis.io/amuncore/packages/amuncore-packages.yml
  title: ''
  type: Packages
  url: packages/amuncore-packages.yml
- group: commercial
  href: https://artifacts.apis.io/amuncore/plans/amuncore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amuncore-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://amuncore.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://amuncore.com/Register
- group: start
  title: ''
  type: Login
  url: https://amuncore.com/Auth/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amuncore.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amuncore.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://amuncore.com/#contact
- group: company
  title: ''
  type: About
  url: https://amuncore.com/about.html
- group: commercial
  href: https://artifacts.apis.io/amuncore/terms/amuncore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amuncore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amuncore/privacy/amuncore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amuncore-privacy-policy.yml
created: '2026-08-03'
description: 'AmunCore turns a database into a secure REST API without writing a backend. You connect a database, pick tables, and endpoints go live with routing, authentication, validation, pagination, joins, errors, logs and docs already handled — the layer between a database and HTTP that would otherwise be a two-to-six-week project. It supports SQL Server, MySQL, MariaDB, PostgreSQL, Oracle and SQLite, with a visual builder that is the same regardless of the engine underneath. It is MCP-native by design: the endpoints you build become tools an AI assistant can call under the same keys, permissions and audit trail, and the MCP endpoint is live, token-gated and now fronted by RFC 8414/9728 OAuth discovery. A public OpenAPI 3.0.1 describes the five generated CRUD operations; REST auth is an X-Api-Key header. Built and operated by HYNOWorld, with a self-hosted option for regulated deployments. Full CRUD, a free plan forever, and paid tiers from $29/mo.'
finops:
- has_sources: true
  method: derived
  name: AmunCore Finops
  primary_unit: subscription
  service_category: ''
  slug: amuncore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amuncore.png
layout: provider
mcp_servers:
- description: 'AmunCore is MCP-native by design: the REST endpoints a user builds over their own database become tools an AI assistant can call, under the same keys, permissions and audit trail. The MCP endpoint is '
  name: AmunCore MCP Server
  slug: amuncore
modified: '2026-09-16'
name: AmunCore
nav: Providers
network: true
overview: 'AmunCore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Dynamic API. Tagged areas include Database, API Management, Backend, No-Code, and SQL.


  The AmunCore catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AmunCore''s developer surface includes documentation, code examples, authentication, sandbox, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: AmunCore Plans Pricing
  plan_count: 4
  slug: amuncore-plans-pricing
- name: AmunCore Price Estimates
  plan_count: 0
  slug: amuncore-price-estimates
random_paper: 18
rate_limits:
- limit_count: 4
  name: AmunCore Rate Limits
  slug: amuncore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: AmunCore API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: amuncore-rules
scopes:
- name: AmunCore Scopes
  scope_count: 1
  slug: amuncore-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 34.3
    discoverability: 73.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 56.9
  provenance:
    agentic_access: derived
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amuncore/amuncore-2026-08-07T161347.png
security:
- kind: authentication
  name: AmunCore Authentication
  slug: amuncore-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: AmunCore Domain Security
  slug: amuncore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AmunCore Trust Center
  slug: amuncore-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Expose a database table as an API over MCP
  slug: amuncore-expose-a-table-over-mcp
  url: https://artifacts.apis.io/amuncore/skills/amuncore-expose-a-table-over-mcp.md
- name: Query a table through an AmunCore endpoint
  slug: amuncore-query-a-table
  url: https://artifacts.apis.io/amuncore/skills/amuncore-query-a-table.md
- name: Create, update and delete a record safely
  slug: amuncore-write-a-record
  url: https://artifacts.apis.io/amuncore/skills/amuncore-write-a-record.md
slug: amuncore
tags:
- Database
- API Management
- Backend
- No-Code
- SQL
- PostgreSQL
- MySQL
- Oracle
- MCP
- Agents
- Data
- SQL Server
- Webhook
- OpenAPI
- Low-Code
- Egypt
website: https://amuncore.com
---
