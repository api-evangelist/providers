---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://routing-engine.afi.io
  baseurl_source: declared
  description: Route optimization API that takes a JSON payload of visits (stops) and a driver fleet and returns the optimal assignment of drivers to visits and the stop sequence for each route. The /vrp-long endpoi
  name: Afi Routing Engine API
  slug: afi-routing-engine-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/afi-io/rules/afi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/afi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/afi-io/json-ld/afi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/afi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/afi-io/vocabulary/afi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/afi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/afi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/afi-io/data-model/afi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/afi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/afi-io/conventions/afi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/afi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/afi-io/authentication/afi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/afi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/afi-io/conformance/afi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/afi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/afi-io/llms/afi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/afi-io/mcp/afi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/afi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/afi-io/mcp/afi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/afi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/afi-io/hosts/afi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/afi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/afi-io/integrations/afi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/afi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/afi-io/vendors/afi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/afi-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/afi-io/security/afi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://afi.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.afi.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/afilabs
- group: docs
  title: ''
  type: Documentation
  url: https://afi-labs.gitbook.io/afi-routing-engine/-LtOZ1a-Ritq-iWagVx-
- group: operate
  title: ''
  type: Support
  url: https://afi.io/contact_us
- group: company
  title: ''
  type: About
  url: https://afi.io/about_us
- group: start
  title: ''
  type: Login
  url: https://dashboard.afi.io/
- group: other
  title: ''
  type: CaseStudies
  url: https://afi.io/case_studies
created: '2026-12-24'
description: Afi Labs (Afi Labs Inc., afi.io) is a Google Maps Platform Premier Partner for transportation and logistics, based in Vancouver and Singapore. It builds and licenses route optimization, driver navigation and fleet tracking software, including the self-hosted Afi Routing Engine API for the vehicle routing problem (VRP) and the pickup and delivery problem (PDP), the Parcelizer white-label delivery app and the free RouteBasic route planner, and resells Google Maps Platform. It was harvested as 'Afi Planner', the name of a read-only MCP server it published to the MCP Registry as io.afi/planner, which the registry now marks deprecated and moved to DayRoute.
image: https://afi.io/assets/shared/og-image-a35a12e2056d088601a3425420d450489eae405c79e47179e2d8571d2b629f17.png
json_schemas:
- name: GetJobsJobidResponse
  property_count: 11
  slug: afi-io-get-jobs-jobid-response
- name: PostPdpLongRequest
  property_count: 4
  slug: afi-io-post-pdp-long-request
- name: PostPdpLongResponse
  property_count: 1
  slug: afi-io-post-pdp-long-response
- name: PostVrpLongRequest
  property_count: 3
  slug: afi-io-post-vrp-long-request
- name: PostVrpLongResponse
  property_count: 1
  slug: afi-io-post-vrp-long-response
jsonld:
- class_count: 5
  name: Afi Io Context
  property_count: 15
  slug: afi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at afi-labs.gitbook.io; 3 tools listed.
  name: Afi Labs MCP
  slug: afi-labs-mcp
modified: '2026-12-24'
name: Afi Labs
nav: Providers
network: true
overview: 'Afi Labs is listed with 1 API on the [APIs.io](https://apis.io/) network: Afi Routing Engine API. Tagged areas include Company, Route Optimization, Logistics, Fleet Management, and Google Maps Platform.


  The Afi Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Afi Labs'' developer surface includes authentication, engineering blog, documentation, support, and 19 more developer resources.'
plans:
- name: Afi Labs Plans Pricing
  plan_count: 0
  slug: afi-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Afi Labs Rate Limits
  slug: afi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Afi Labs API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: afi-io-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 29.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 4.8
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Afi Labs Authentication
  slug: afi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Afi Labs Domain Security
  slug: afi-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: optimize-delivery-routes
  slug: afi-io-optimize-delivery-routes
  url: https://artifacts.apis.io/afi-io/skills/afi-io-optimize-delivery-routes.md
slug: afi-io
tags:
- Company
- Route Optimization
- Logistics
- Fleet Management
- Google Maps Platform
- Vehicle Routing
- Delivery Management
- Mapping
website: https://afi.io/
---
