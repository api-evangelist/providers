---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: ValuEdge Agentic Access
  operation_count: 12
  slug: valuedge-agentic-access
  summary_line: 12 operations · 11 acting
api_count: 1
apis:
- baseURL: https://valuedge.app
  baseurl_source: declared
  description: The Mcp API from ValuEdge, for mcp.
  name: ValuEdge MCP API
  slug: valuedge-mcp-api
- baseURL: https://valuedge.app
  baseurl_source: declared
  description: The .well Known API from ValuEdge, for .well known.
  name: ValuEdge .well Known API
  slug: valuedge-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/valuedge/capabilities/valuedge-capability-edges.yml
  title: ValuEdge Business Capability Map
  type: CapabilityMap
  url: capabilities/valuedge-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/valuedge/agentic-access/valuedge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valuedge-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/valuedge/plans/valuedge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valuedge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/valuedge/rules/valuedge-rules.yml
  title: ''
  type: Spectral
  url: rules/valuedge-rules.yml
- group: design
  href: https://artifacts.apis.io/valuedge/json-ld/valuedge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/valuedge-context.jsonld
- group: design
  href: https://artifacts.apis.io/valuedge/vocabulary/valuedge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/valuedge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/valuedge/data-model/valuedge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valuedge-data-model.yml
- group: operate
  href: https://artifacts.apis.io/valuedge/changelog/valuedge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/valuedge-changelog.yml
- group: design
  href: https://artifacts.apis.io/valuedge/errors/valuedge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/valuedge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/valuedge/conformance/valuedge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/valuedge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/valuedge/llms/valuedge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valuedge-llms.txt
- group: agent
  href: https://artifacts.apis.io/valuedge/mcp/valuedge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/valuedge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valuedge/well-known/valuedge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valuedge-well-known.yml
- group: other
  href: https://artifacts.apis.io/valuedge/hosts/valuedge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valuedge-hosts.yml
- group: other
  href: https://artifacts.apis.io/valuedge/vendors/valuedge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/valuedge-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://valuedge.app/help/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://valuedge.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://valuedge.app/blog
- group: auth
  href: https://artifacts.apis.io/valuedge/scopes/valuedge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/valuedge-scopes.yml
- group: auth
  href: https://artifacts.apis.io/valuedge/authentication/valuedge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valuedge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/valuedge/security/valuedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valuedge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valuedge.app
- group: docs
  title: ''
  type: Documentation
  url: https://valuedge.app/connect
- group: start
  title: ''
  type: DeveloperPortal
  url: https://valuedge.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://valuedge.app/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://valuedge.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valuedge.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valuedge.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://valuedge.app/contact
created: '2026-12-04'
description: ValuEdge provides a hosted MCP server for self‑directed stock research, offering ticker lookup without sign‑in and a read‑only stock screener. Users can run valuation labs, track portfolios, set smart alerts, and integrate the platform with AI assistants like ChatGPT and Claude. The service includes OAuth‑protected access for deeper research and portfolio management, with usage limits defined in its pricing plans.
image: https://valuedge.app/social/og/valuedge-home-v1.jpg
json_schemas:
- name: McpReply
  property_count: 0
  slug: valuedge-mcp-reply
- name: McpRequest
  property_count: 4
  slug: valuedge-mcp-request
- name: ProtectedResourceMetadata
  property_count: 3
  slug: valuedge-protected-resource-metadata
jsonld:
- class_count: 5
  name: Valuedge Context
  property_count: 10
  slug: valuedge-context
layout: provider
mcp_servers:
- description: Remote MCP server at valuedge.app.
  name: ValuEdge MCP Server
  slug: valuedge-mcp-yml
modified: '2026-12-04'
name: ValuEdge
nav: Providers
network: true
overview: 'ValuEdge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and .well Known API. Tagged areas include Valuation, Portfolio Tracking, and Stock Screener.


  The ValuEdge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ValuEdge''s developer surface includes changelog, getting-started guide, engineering blog, authentication, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: ValuEdge Plans Pricing
  plan_count: 5
  slug: valuedge-plans-pricing
- name: ValuEdge Plans
  plan_count: 4
  slug: valuedge-plans
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ValuEdge API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: valuedge-rules
scopes:
- name: ValuEdge Scopes
  scope_count: 2
  slug: valuedge-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 55.8
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ValuEdge Authentication
  slug: valuedge-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ValuEdge Domain Security
  slug: valuedge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valuedge
tags:
- Valuation
- Portfolio Tracking
- Stock Screener
website: https://valuedge.app
---
