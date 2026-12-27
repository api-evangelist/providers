---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: HEDGR Agentic Access
  operation_count: 21
  slug: hedgr-app-agentic-access
  summary_line: 21 operations · 6 acting
api_count: 1
apis:
- baseURL: https://hedgr.app
  baseurl_source: declared
  description: Public liveness and operational status checks.
  name: HEDGR Health API
  slug: hedgr-app-health-api
- baseURL: https://hedgr.app
  baseurl_source: declared
  description: Model Context Protocol endpoint for agents calling Hedgr's read-only dashboard tools.
  name: HEDGR MCP API
  slug: hedgr-app-mcp-api
- baseURL: https://hedgr.app
  baseurl_source: declared
  description: RFC 8414 / RFC 9728 metadata used to authenticate against the MCP endpoint.
  name: HEDGR OAuth discovery API
  slug: hedgr-app-oauth-discovery-api
- baseURL: https://hedgr.app
  baseurl_source: declared
  description: 'REST API for broker and FX dealing firms: clients that share their portfolio, deal reporting, signed webhooks. Docs: https://hedgr.app/partner-api.'
  name: HEDGR Partner API
  slug: hedgr-app-partner-api-api
- baseURL: https://hedgr.app
  baseurl_source: declared
  description: Public FX reference rates.
  name: HEDGR Rates API
  slug: hedgr-app-rates-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/hedgr-app/capabilities/hedgr-app-capability-edges.yml
  title: HEDGR Business Capability Map
  type: CapabilityMap
  url: capabilities/hedgr-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hedgr-app/agentic-access/hedgr-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hedgr-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hedgr-app/plans/hedgr-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hedgr-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hedgr-app/rules/hedgr-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hedgr-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hedgr-app/json-ld/hedgr-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hedgr-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/hedgr-app/vocabulary/hedgr-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hedgr-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hedgr-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hedgr-app/data-model/hedgr-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hedgr-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/hedgr-app/errors/hedgr-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hedgr-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hedgr-app/conformance/hedgr-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hedgr-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hedgr-app/llms/hedgr-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hedgr-app-llms.txt
- group: build
  href: https://artifacts.apis.io/hedgr-app/mcp/hedgr-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hedgr-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hedgr-app/mcp/hedgr-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hedgr-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hedgr-app/well-known/hedgr-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hedgr-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hedgr-app/hosts/hedgr-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hedgr-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hedgr-app/vendors/hedgr-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hedgr-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hedgr.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hedgr.app/privacy
- group: auth
  href: https://artifacts.apis.io/hedgr-app/scopes/hedgr-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hedgr-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hedgr-app/authentication/hedgr-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hedgr-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hedgr-app/security/hedgr-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hedgr-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hedgr.app/
- group: docs
  title: ''
  type: Documentation
  url: https://hedgr.app/developer-docs
- group: docs
  title: ''
  type: APIReference
  url: https://hedgr.app/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://hedgr.app/pricing
- group: auth
  title: ''
  type: Trust
  url: https://hedgr.app/trust
- group: auth
  title: ''
  type: Security
  url: https://hedgr.app/security
- group: operate
  title: ''
  type: Contact
  url: https://hedgr.app/contact
created: '2026-11-11'
description: HEDGR is the AI FX agent for SME finance teams, built by Timmy Elenjical, a former JPMorgan and Bank of America emerging‑markets FX trader. Hedgr Ltd, registered in England and Wales, offers a platform that connects to accounting systems like Xero, QuickBooks, Sage, and provides AI‑driven foreign‑currency insights without executing trades. It supports spreadsheet uploads, offers a 30‑day free trial, and provides tiered pricing for UK and South Africa markets.
image: https://hedgr.app/og-image.png?v=4
json_schemas:
- name: ApiCatalog
  property_count: 1
  slug: hedgr-app-api-catalog
- name: AuthorizationServerMetadata
  property_count: 8
  slug: hedgr-app-authorization-server-metadata
- name: JsonRpcRequest
  property_count: 4
  slug: hedgr-app-json-rpc-request
- name: McpDiscovery
  property_count: 16
  slug: hedgr-app-mcp-discovery
- name: McpServerCard
  property_count: 17
  slug: hedgr-app-mcp-server-card
- name: ProtectedResourceMetadata
  property_count: 5
  slug: hedgr-app-protected-resource-metadata
jsonld:
- class_count: 26
  name: Hedgr App Context
  property_count: 110
  slug: hedgr-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at hedgr.app.
  name: HEDGR MCP Server
  slug: hedgr-app-mcp-yml
modified: '2026-11-11'
name: HEDGR
nav: Providers
network: true
overview: 'HEDGR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, MCP API, OAuth discovery API, and 2 more. Tagged areas include Finance, Artificial Intelligence, Foreign Exchange, Small Business, and Accounting.


  The HEDGR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HEDGR''s developer surface includes authentication, documentation, API reference, pricing, and 24 more developer resources.'
plans:
- name: HEDGR Plans Pricing
  plan_count: 4
  slug: hedgr-app-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: HEDGR API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 6
  slug: hedgr-app-rules
scopes:
- name: HEDGR Scopes
  scope_count: 1
  slug: hedgr-app-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hedgr-app/hedgr-app-2026-12-08T214141.png
security:
- kind: authentication
  name: HEDGR Authentication
  slug: hedgr-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: HEDGR Domain Security
  slug: hedgr-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hedgr-app-mcp-discover-and-call
  slug: hedgr-app-mcp-discover-and-call
  url: https://artifacts.apis.io/hedgr-app/skills/hedgr-app-mcp-discover-and-call.md
- name: hedgr-app-report-deal
  slug: hedgr-app-report-deal
  url: https://artifacts.apis.io/hedgr-app/skills/hedgr-app-report-deal.md
slug: hedgr-app
tags:
- Finance
- Artificial Intelligence
- Foreign Exchange
- Small Business
- Accounting
- Platform
website: https://hedgr.app/
---
