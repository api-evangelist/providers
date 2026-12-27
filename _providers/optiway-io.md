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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 29.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.optiway.app/v1
  baseurl_source: declared
  description: REST API for Optiway Dispatch. It creates unassigned stops in a workspace (with external_id used as a replay-safe order reference), returns stops drivers marked delivered or failed in the last 7 days,
  name: Optiway API
  slug: optiway-api
- description: Free public remote MCP server (streamable HTTP, no API key or account) that plans a delivery route of up to 20 stops with time windows, edits a planned route in plain words, imports stops from an Exce
  name: Optiway Route Planner MCP Server
  slug: optiway-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/optiway-io/rate-limits/optiway-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optiway-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/optiway-io/plans/optiway-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optiway-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/rules/optiway-io-rules.yml
  title: ''
  type: Spectral
  url: rules/optiway-io-rules.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/json-ld/optiway-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/optiway-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/optiway-io/vocabulary/optiway-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/optiway-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/optiway-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/data-model/optiway-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optiway-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/conventions/optiway-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/optiway-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/conventions/optiway-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optiway-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/optiway-io/authentication/optiway-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optiway-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/lifecycle/optiway-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optiway-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/errors/optiway-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optiway-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optiway-io/conformance/optiway-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optiway-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/optiway-io/overlays/optiway-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optiway-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/optiway-io/llms/optiway-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optiway-io-llms.txt
- group: build
  href: https://artifacts.apis.io/optiway-io/mcp/optiway-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/optiway-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/optiway-io/mcp/optiway-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/optiway-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/optiway-io/hosts/optiway-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/optiway-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/optiway-io/integrations/optiway-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/optiway-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/optiway-io/vendors/optiway-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/optiway-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/optiway-io/security/optiway-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optiway-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optiway.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://optiway.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://optiway.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://optiway.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://optiway.io/help
- group: company
  title: ''
  type: Blog
  url: https://optiway.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optiway.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optiway.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://optiway.io/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://optiway.io/privacy-policy
created: '2026-12-25'
description: 'Optiway makes route-planning software for last-mile delivery teams and solo drivers: Optiway Dispatch, a web platform where a business plans multi-stop routes for several drivers, assigns them and tracks deliveries live, and the Optiway Route Planner mobile app for drivers who plan their own routes. The Optiway API (base https://api.optiway.app/v1, Bearer API keys) lets an order system send stops into a Dispatch workspace and poll for delivered and failed stops, and Optiway also runs a free, no-signup remote MCP server at https://mcp.optiway.io/mcp (listed in the official MCP Registry as io.optiway/route-planner) that plans, edits and prices single routes inside ChatGPT, Claude and other MCP clients. A public Zapier app exposes a Create Stop action and Stop Completed / Stop Failed triggers.'
image: https://optiway.io/assets/img/og-platform-v2.png
json_schemas:
- name: GetV1MeResponse
  property_count: 2
  slug: optiway-io-get-v1-me-response
- name: GetV1StopsResponse
  property_count: 2
  slug: optiway-io-get-v1-stops-response
- name: PostV1StopsRequest
  property_count: 5
  slug: optiway-io-post-v1-stops-request
- name: PostV1StopsResponse
  property_count: 2
  slug: optiway-io-post-v1-stops-response
jsonld:
- class_count: 4
  name: Optiway Io Context
  property_count: 7
  slug: optiway-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.optiway.io over streamable HTTP; 4 tools listed.
  name: Optiway Route Planner MCP Server
  slug: optiway
modified: '2026-12-25'
name: Optiway
nav: Providers
network: true
overview: 'Optiway is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Route Optimization, Last Mile Delivery, Logistics, and Dispatch.


  The Optiway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Optiway''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 26 more developer resources.'
plans:
- name: Optiway Plans Pricing
  plan_count: 8
  slug: optiway-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Optiway Rate Limits
  slug: optiway-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Optiway API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: optiway-io-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 39.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.1
  coverage:
    artifact_dirs: 24
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Optiway Authentication
  slug: optiway-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Optiway Domain Security
  slug: optiway-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: optiway-send-orders-as-stops
  slug: optiway-io-send-orders-as-stops
  url: https://artifacts.apis.io/optiway-io/skills/optiway-io-send-orders-as-stops.md
- name: optiway-track-deliveries
  slug: optiway-io-track-deliveries
  url: https://artifacts.apis.io/optiway-io/skills/optiway-io-track-deliveries.md
slug: optiway-io
tags:
- Company
- Route Optimization
- Last Mile Delivery
- Logistics
- Dispatch
- Delivery Management
- MCP
website: https://optiway.io/
---
