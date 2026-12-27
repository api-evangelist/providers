---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 37.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'kernelCAD API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: kernelCAD API
  slug: kernelcad-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/kernelcad-com/capabilities/kernelcad-com-capability-edges.yml
  title: kernelCAD Business Capability Map
  type: CapabilityMap
  url: capabilities/kernelcad-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/kernelcad-com/rules/kernelcad-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kernelcad-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kernelcad-com/json-ld/kernelcad-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kernelcad-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kernelcad-com/vocabulary/kernelcad-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kernelcad-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kernelcad-com/data-model/kernelcad-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kernelcad-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/kernelcad-com/cli/kernelcad-com-cli.yml
  title: ''
  type: CLI
  url: cli/kernelcad-com-cli.yml
- group: design
  href: https://artifacts.apis.io/kernelcad-com/conventions/kernelcad-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kernelcad-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kernelcad-com/conventions/kernelcad-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kernelcad-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kernelcad-com/conformance/kernelcad-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kernelcad-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kernelcad-com/llms/kernelcad-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kernelcad-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kernelcad-com/mcp/kernelcad-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kernelcad-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kernelcad-com/well-known/kernelcad-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kernelcad-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kernelcad-com/hosts/kernelcad-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kernelcad-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kernelcad-com/vendors/kernelcad-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kernelcad-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/kernelcad-com/packages/kernelcad-com-packages.yml
  title: ''
  type: SDKs
  url: packages/kernelcad-com-packages.yml
- group: build
  href: https://artifacts.apis.io/kernelcad-com/packages/kernelcad-com-packages.yml
  title: ''
  type: Packages
  url: packages/kernelcad-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://kernelcad.com/support
- group: auth
  href: https://artifacts.apis.io/kernelcad-com/security/kernelcad-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kernelcad-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kernelcad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kernelcad.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://kernelcad.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://kernelcad.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kernelcad.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kernelcad.com/privacy.html
coverage:
  checked: '2026-11-13'
  detail: Documentation is available at https://kernelcad.com/docs/ but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.kernelcad.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: kernelCAD provides a scriptable 3D CAD platform that lets developers generate editable models via AI agents like ChatGPT, Claude, or code. Users can create, modify, and export parts as STEP or STL files for 3D printing or CNC machining. The service includes a model library, standards, and a marketplace for manufacturing partners, with documentation, API reference, and an MCP server for integration.
image: https://kernelcad.com/og-image.png
json_schemas:
- name: GetKernelcadSessionResponse
  property_count: 5
  slug: kernelcad-com-get-kernelcad-session-response
- name: PostApiFilesLocalRequest
  property_count: 6
  slug: kernelcad-com-post-api-files-local-request
- name: PostApiFilesLocalResponse
  property_count: 3
  slug: kernelcad-com-post-api-files-local-response
- name: PostServerFilesUploadRequest
  property_count: 10
  slug: kernelcad-com-post-server-files-upload-request
- name: PostServerFilesUploadResponse
  property_count: 6
  slug: kernelcad-com-post-server-files-upload-response
jsonld:
- class_count: 5
  name: Kernelcad Com Context
  property_count: 20
  slug: kernelcad-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.kernelcad.com.
  name: kernelCAD MCP Server
  slug: kernelcad-com-mcp-yml
modified: '2026-11-13'
name: kernelCAD
nav: Providers
network: true
overview: 'kernelCAD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D CAD, AI Integration, Manufacturing, OpenAPI, and Developer Tools.


  The kernelCAD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kernelCAD''s developer surface includes CLI, support, documentation, API reference, engineering blog, and 19 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: kernelCAD API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: kernelcad-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kernelcad-com/kernelcad-com-2026-12-08T222634.png
security:
- kind: domain-security
  name: kernelCAD Domain Security
  slug: kernelcad-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kernelcad-com
tags:
- 3D CAD
- AI Integration
- Manufacturing
- OpenAPI
- Developer Tools
website: https://kernelcad.com/
---
