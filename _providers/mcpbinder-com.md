---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing workspaces, projects, tasks and webhooks as documented on the MCPBinder developer site.
  name: MCPBinder REST API
  slug: mcpbinder-rest-api
- description: 'MCPBinder API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCPBinder API
  slug: mcpbinder-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Mcpbinder Com Webhooks
  slug: mcpbinder-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/mcpbinder-com/plans/mcpbinder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpbinder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpbinder-com/rules/mcpbinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpbinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpbinder-com/json-ld/mcpbinder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpbinder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpbinder-com/vocabulary/mcpbinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpbinder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpbinder-com/asyncapi/mcpbinder-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mcpbinder-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mcpbinder-com/data-model/mcpbinder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpbinder-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcpbinder-com/conformance/mcpbinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpbinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpbinder-com/well-known/mcpbinder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpbinder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpbinder-com/hosts/mcpbinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpbinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpbinder-com/vendors/mcpbinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpbinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mcpbinder.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.mcpbinder.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.mcpbinder.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.mcpbinder.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcpbinder.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mcpbinder.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.mcpbinder.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.mcpbinder.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mcpbinder.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/mcpbinder-com/security/mcpbinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpbinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mcpbinder.com/
coverage:
  checked: '2026-11-18'
  detail: Documentation is served as a JavaScript‑rendered HTML page with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.mcpbinder.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: 'mcpbinder-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.mcpbinder.com/opengraph-image
json_schemas:
- name: GetApiV1TasksResponse
  property_count: 3
  slug: mcpbinder-com-get-api-v1-tasks-response
- name: GetProjectsResponse
  property_count: 3
  slug: mcpbinder-com-get-projects-response
- name: GetTasksResponse
  property_count: 3
  slug: mcpbinder-com-get-tasks-response
- name: PatchTasksIdRequest
  property_count: 9
  slug: mcpbinder-com-patch-tasks-id-request
- name: PostTasksRequest
  property_count: 4
  slug: mcpbinder-com-post-tasks-request
jsonld:
- class_count: 5
  name: Mcpbinder Com Context
  property_count: 13
  slug: mcpbinder-com-context
layout: provider
modified: '2026-11-18'
name: MCPBinder
nav: Providers
network: true
overview: 'MCPBinder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Workspace and AI Agent Integration.


  The MCPBinder catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MCPBinder''s developer surface includes support, pricing, documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: MCPBinder Plans Pricing
  plan_count: 3
  slug: mcpbinder-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: MCPBinder API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: mcpbinder-com-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 25.6
    discoverability: 39.3
    operational_transparency: 21.4
  previous_composite: 35.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpbinder-com/mcpbinder-com-2026-12-08T230427.png
security:
- kind: domain-security
  name: MCPBinder Domain Security
  slug: mcpbinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcpbinder-com
tags:
- Workspace
- AI Agent Integration
website: https://www.mcpbinder.com/
---
