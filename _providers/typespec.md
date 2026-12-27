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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The TypeSpec compiler processes `.tsp` TypeSpec files and emits output for configured emitters (OpenAPI, JSON Schema, Protobuf, etc.). It provides a programmatic Node.js/TypeScript API for building Ty
  name: TypeSpec Compiler
  slug: typespec-compiler
- description: The TypeSpec OpenAPI emitter converts TypeSpec definitions to OpenAPI 3.0 specifications. It supports HTTP operations, request/response bodies, security schemes, and API versioning decorators.
  name: TypeSpec OpenAPI Emitter
  slug: typespec-openapi-emitter
- description: Emits JSON Schema documents from TypeSpec model definitions, enabling data validation and type documentation workflows.
  name: TypeSpec JSON Schema Emitter
  slug: typespec-json-schema-emitter
- description: Emits Protocol Buffer `.proto` files from TypeSpec service definitions, enabling gRPC service generation from a single TypeSpec source.
  name: TypeSpec Protobuf Emitter
  slug: typespec-protobuf-emitter
- description: The TypeSpec HTTP library provides decorators and types for describing HTTP REST APIs including routes, operations, request bodies, query parameters, headers, and response codes.
  name: TypeSpec HTTP Library
  slug: typespec-http-library
- description: The TypeSpec REST library provides decorators for REST API patterns including resource operations (CRUD), collection operations, and standardized error response shapes.
  name: TypeSpec REST Library
  slug: typespec-rest-library
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/typespec/llms/typespec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typespec-llms.txt
- group: design
  href: https://artifacts.apis.io/typespec/rules/typespec-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/typespec-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/typespec/cli/typespec-cli.yml
  title: ''
  type: CLI
  url: cli/typespec-cli.yml
- group: other
  href: https://artifacts.apis.io/typespec/hosts/typespec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/typespec-hosts.yml
- group: other
  href: https://artifacts.apis.io/typespec/vendors/typespec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/typespec-vendors.yml
- group: build
  href: https://artifacts.apis.io/typespec/packages/typespec-packages.yml
  title: ''
  type: SDKs
  url: packages/typespec-packages.yml
- group: build
  href: https://artifacts.apis.io/typespec/packages/typespec-packages.yml
  title: ''
  type: Packages
  url: packages/typespec-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://typespec.io/docs/libraries/sse/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://typespec.io/docs/getting-started/getting-started-rest/01-setup-basic-syntax
- group: commercial
  href: https://artifacts.apis.io/typespec/plans/typespec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typespec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/typespec/rate-limits/typespec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/typespec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/typespec/finops/typespec-finops.yml
  title: ''
  type: FinOps
  url: finops/typespec-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/microsoft/typespec/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/microsoft/typespec/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/microsoft/typespec/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/microsoft/typespec/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/microsoft/typespec/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/typespec/security/typespec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typespec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typespec.io
- group: docs
  title: ''
  type: Documentation
  url: https://typespec.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft/typespec
- group: build
  title: ''
  type: npm
  url: https://www.npmjs.com/package/@typespec/compiler
- group: other
  title: ''
  type: Playground
  url: https://typespec.io/playground
- group: company
  title: ''
  type: Blog
  url: https://typespec.io/blog
- group: operate
  title: ''
  type: Community
  url: https://github.com/microsoft/typespec/discussions
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/microsoft/typespec/releases
- group: design
  href: https://artifacts.apis.io/typespec/json-ld/typespec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/typespec-context.jsonld
- group: design
  href: https://artifacts.apis.io/typespec/vocabulary/typespec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/typespec-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/typespec/json-schema/typespec-program-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/typespec-program-schema.json
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/microsoft/typespec-mcp
- group: commercial
  href: https://artifacts.apis.io/typespec/data-license/typespec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/typespec-data-license.yml
created: '2026-03-25'
description: TypeSpec is an API description language developed by Microsoft for defining API shapes that compile to OpenAPI, JSON Schema, Protobuf, and other output formats. It provides a language and toolchain for describing REST APIs, gRPC services, and data schemas in a type-safe, composable way with built-in support for versioning, metadata, and extensibility via decorators and libraries.
finops:
- has_sources: false
  method: generated
  name: TypeSpec Finops
  primary_unit: request
  service_category: API
  slug: typespec-finops
  template: true
image: https://typespec.io/img/favicon.svg
json_schemas:
- name: TypeSpec Program
  property_count: 3
  slug: typespec-program
json_structures:
- name: TypeSpec Model Structure
  property_count: 8
  slug: typespec-model-structure
jsonld:
- class_count: 15
  name: Typespec Context
  property_count: 11
  slug: typespec-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: TypeSpec
nav: Providers
network: true
overview: 'TypeSpec is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Design, Code Generation, Developer Tools, OpenAPI, and Protocol Buffers.


  The TypeSpec catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TypeSpec''s developer surface includes CLI, API reference, getting-started guide, documentation, engineering blog, release notes, and 25 more developer resources.'
plans:
- name: TypeSpec Plans Pricing
  plan_count: 3
  slug: typespec-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: TypeSpec Rate Limits
  slug: typespec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TypeSpec — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: typespec-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 6.92
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 30.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 58.1
    discoverability: 68.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 37.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/typespec/typespec-2026-06-20T195906.png
security:
- kind: domain-security
  name: TypeSpec Domain Security
  slug: typespec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: typespec
tags:
- API Design
- Code Generation
- Developer Tools
- OpenAPI
- Protocol Buffers
- Specification Language
website: https://typespec.io
---
