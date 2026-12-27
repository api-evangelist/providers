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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Finish Grid Agentic Access
  operation_count: 3
  slug: thefinishgrid-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://thefinishgrid.com
  baseurl_source: declared
  description: Unauthenticated indexes and manifests.
  name: Finish Grid Discovery API
  slug: thefinishgrid-com-discovery-api
- baseURL: https://thefinishgrid.com
  baseurl_source: declared
  description: The Model Context Protocol server.
  name: Finish Grid MCP API
  slug: thefinishgrid-com-mcp-api
- baseURL: https://thefinishgrid.com
  baseurl_source: declared
  description: Create tasks from outside the app.
  name: Finish Grid Tasks API
  slug: thefinishgrid-com-tasks-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/thefinishgrid-com/capabilities/thefinishgrid-com-capability-edges.yml
  title: Finish Grid Business Capability Map
  type: CapabilityMap
  url: capabilities/thefinishgrid-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thefinishgrid-com/agentic-access/thefinishgrid-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thefinishgrid-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thefinishgrid-com/plans/thefinishgrid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thefinishgrid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thefinishgrid-com/rules/thefinishgrid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thefinishgrid-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thefinishgrid-com/json-ld/thefinishgrid-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thefinishgrid-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thefinishgrid-com/vocabulary/thefinishgrid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thefinishgrid-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thefinishgrid-com/data-model/thefinishgrid-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thefinishgrid-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/thefinishgrid-com/errors/thefinishgrid-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thefinishgrid-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thefinishgrid-com/conformance/thefinishgrid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thefinishgrid-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thefinishgrid-com/llms/thefinishgrid-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thefinishgrid-com-llms.txt
- group: build
  href: https://artifacts.apis.io/thefinishgrid-com/mcp/thefinishgrid-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thefinishgrid-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thefinishgrid-com/mcp/thefinishgrid-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thefinishgrid-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thefinishgrid-com/well-known/thefinishgrid-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thefinishgrid-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thefinishgrid-com/hosts/thefinishgrid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thefinishgrid-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thefinishgrid-com/vendors/thefinishgrid-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thefinishgrid-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://thefinishgrid.com/users/log-in
- group: auth
  href: https://artifacts.apis.io/thefinishgrid-com/authentication/thefinishgrid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thefinishgrid-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thefinishgrid-com/security/thefinishgrid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thefinishgrid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thefinishgrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thefinishgrid.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://thefinishgrid.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thefinishgrid.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thefinishgrid.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://thefinishgrid.com/blog
- group: company
  title: ''
  type: About
  url: https://thefinishgrid.com/about
- group: operate
  title: ''
  type: Contact
  url: https://thefinishgrid.com/contact
created: '2026-11-25'
description: Finish Grid provides a productivity tool that helps individuals and teams track daily tasks using a visual grid system. Users can create to‑do lists, mark completed items, and view progress over time, fostering habit formation and accountability. The platform offers a free trial and paid plans with features like unlimited grids, custom workflows, and a 30‑day refund guarantee. It emphasizes simplicity, transparency, and a community‑driven approach to personal productivity.
image: https://thefinishgrid.com/images/og-card.png?v=5
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: thefinishgrid-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: thefinishgrid-com-json-rpc-response
- name: TaskCreate
  property_count: 6
  slug: thefinishgrid-com-task-create
- name: Task
  property_count: 6
  slug: thefinishgrid-com-task
jsonld:
- class_count: 6
  name: Thefinishgrid Com Context
  property_count: 18
  slug: thefinishgrid-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at thefinishgrid.com requiring an API key.
  name: Finish Grid MCP Server
  slug: thefinishgrid-com-mcp-yml
modified: '2026-11-25'
name: Finish Grid
nav: Providers
network: true
overview: 'Finish Grid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, MCP API, and Tasks API. Tagged areas include Productivity, Task Management, Software-as-a-Service, Personal Development, and Company.


  The Finish Grid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finish Grid''s developer surface includes authentication, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Finish Grid Plans Pricing
  plan_count: 2
  slug: thefinishgrid-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Finish Grid API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: thefinishgrid-com-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.7
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Finish Grid Authentication
  slug: thefinishgrid-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Finish Grid Domain Security
  slug: thefinishgrid-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thefinishgrid-com
tags:
- Productivity
- Task Management
- Software-as-a-Service
- Personal Development
- Company
website: https://thefinishgrid.com/
---
