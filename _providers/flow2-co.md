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
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is provided at the developers portal, but no machine-readable contract was found.
  name: Flow2 API
  slug: flow2-api
- description: 'Flow2 API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Flow2 API
  slug: flow2-co-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/flow2-co/plans/flow2-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flow2-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flow2-co/rules/flow2-co-rules.yml
  title: ''
  type: Spectral
  url: rules/flow2-co-rules.yml
- group: design
  href: https://artifacts.apis.io/flow2-co/json-ld/flow2-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flow2-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/flow2-co/vocabulary/flow2-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flow2-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flow2-co/data-model/flow2-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flow2-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/flow2-co/conformance/flow2-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flow2-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flow2-co/mcp/flow2-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flow2-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flow2-co/well-known/flow2-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flow2-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/flow2-co/hosts/flow2-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flow2-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/flow2-co/vendors/flow2-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flow2-co-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://flow2.co/support
- group: start
  title: ''
  type: Login
  url: https://flow2.co/user/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.flow2.co/
- group: auth
  href: https://artifacts.apis.io/flow2-co/security/flow2-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow2-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flow2.co/
- group: docs
  title: ''
  type: Documentation
  url: https://flow2.co/developers
- group: docs
  title: ''
  type: APIReference
  url: https://flow2.co/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://flow2.co/developers
- group: company
  title: ''
  type: Blog
  url: https://flow2.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flow2.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flow2.co/static/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flow2.co/static/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://flow2.co/roadmap
coverage:
  checked: '2026-11-08'
  detail: API documentation is public but no machine‑readable OpenAPI/AsyncAPI/GraphQL contract was found.
  evidence:
  - status: 200
    url: https://flow2.co/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Flow2 is an AI‑powered mobile presentation platform that lets users create interactive presentations in seconds. Built by the team behind FlowVella, it serves over 700,000 users since 2013, offering prompt‑based generation, editing, and shareable links. The service focuses on mobile‑first experiences and integrates with popular content sources.
image: https://flow2.co/include/img/flow2/og-image.png
json_schemas:
- name: GetApiBlocksSchemaResponse
  property_count: 3
  slug: flow2-co-get-api-blocks-schema-response
- name: GetApiCreditsResponse
  property_count: 4
  slug: flow2-co-get-api-credits-response
- name: GetApiFlowsIdVersionsResponse
  property_count: 5
  slug: flow2-co-get-api-flows-id-versions-response
- name: GetApiFlowsIdVersionsVidResponse
  property_count: 2
  slug: flow2-co-get-api-flows-id-versions-vid-response
- name: GetApiJobStatusJobidResponse
  property_count: 7
  slug: flow2-co-get-api-job-status-jobid-response
- name: PostApiCreateFlowResponse
  property_count: 3
  slug: flow2-co-post-api-create-flow-response
jsonld:
- class_count: 12
  name: Flow2 Co Context
  property_count: 24
  slug: flow2-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flow2.co requiring OAuth.
  name: Flow2 MCP Server
  slug: flow2-co-mcp-yml
modified: '2026-11-08'
name: Flow2
nav: Providers
network: true
overview: 'Flow2 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Mobile, Interactive, and Flow Vella.


  The Flow2 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flow2''s developer surface includes support, documentation, API reference, getting-started guide, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Flow2 Plans Pricing
  plan_count: 3
  slug: flow2-co-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Flow2 API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: flow2-co-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 44.2
    discoverability: 60.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flow2-co/flow2-co-2026-12-08T210030.png
security:
- kind: domain-security
  name: Flow2 Domain Security
  slug: flow2-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flow2-co
tags:
- Artificial Intelligence
- Presentation
- Mobile
- Interactive
- Flow Vella
website: https://flow2.co/
---
