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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The WasmEdge C API provides a low-level interface for embedding the WasmEdge runtime into C/C++ host applications. It exposes the full WasmEdge runtime capabilities including module instantiation, fun
  name: WasmEdge C API
  slug: wasmedge-c-api
- description: 'The WasmEdge Rust SDK enables embedding WasmEdge WebAssembly functions in Rust host applications. It provides idiomatic Rust bindings for the WasmEdge C API, supporting module loading, instantiation, '
  name: WasmEdge Rust SDK
  slug: wasmedge-rust-sdk
- description: The WasmEdge Go SDK provides Go language bindings for embedding the WasmEdge runtime in Go applications. It enables loading and executing WebAssembly modules from Go, defining host functions, and mana
  name: WasmEdge Go SDK
  slug: wasmedge-go-sdk
- description: The WasmEdge Node.js SDK allows embedding and calling WebAssembly functions from Node.js applications. It provides bindings for executing Wasm modules within the WasmEdge runtime from JavaScript, enab
  name: WasmEdge Node.js SDK
  slug: wasmedge-nodejs-sdk
- description: WasmEdge's plugin system enables extending the runtime with custom host function packages. Plugins can be developed in Rust or C/C++ and loaded at runtime, providing capabilities like TensorFlow AI in
  name: WasmEdge Plugin System
  slug: wasmedge-plugin-system
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/wasmedge/plans/wasmedge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wasmedge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wasmedge/rate-limits/wasmedge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wasmedge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wasmedge/finops/wasmedge-finops.yml
  title: ''
  type: FinOps
  url: finops/wasmedge-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/WasmEdge/WasmEdge/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/WasmEdge/WasmEdge/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/WasmEdge/WasmEdge/blob/master/SECURITY-INSIGHTS.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/WasmEdge/WasmEdge/blob/master/docs/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/WasmEdge/WasmEdge/blob/master/docs/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/WasmEdge/WasmEdge/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/wasmedge/security/wasmedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wasmedge-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/second-state
- group: company
  title: ''
  type: Website
  url: https://wasmedge.org/
- group: docs
  title: ''
  type: Documentation
  url: https://wasmedge.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://wasmedge.org/docs/start/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WasmEdge
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/WasmEdge/WasmEdge
- group: company
  title: ''
  type: Blog
  url: https://wasmedge.org/blog/
- group: operate
  title: ''
  type: Slack
  url: https://wasmedge.slack.com/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/U4B5sFTkFc
- group: design
  href: https://artifacts.apis.io/wasmedge/vocabulary/wasmedge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wasmedge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wasmedge/json-ld/wasmedge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wasmedge-context.jsonld
- group: docs
  href: https://artifacts.apis.io/wasmedge/json-schema/wasmedge-config-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/wasmedge-config-schema.json
- group: design
  href: https://artifacts.apis.io/wasmedge/json-structure/wasmedge-config-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/wasmedge-config-structure.json
- group: design
  href: https://artifacts.apis.io/wasmedge/vocabulary/wasmedge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wasmedge-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/wasmedge/terms/wasmedge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wasmedge-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/wasmedge/data-license/wasmedge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wasmedge-data-license.yml
created: '2026-03-26'
description: WasmEdge is a lightweight, high-performance, and extensible WebAssembly runtime for cloud native, edge, and decentralized applications. It powers serverless apps, embedded functions, microservices, smart contracts, and IoT devices. WasmEdge is a CNCF sandbox project providing an LLVM-based AoT compiler for maximum performance, and supporting WASI extensions for non-blocking networking, database access, and AI inference via TensorFlow, PyTorch, and OpenVINO.
examples:
- key_count: 3
  name: WasmEdge Cli Example
  slug: wasmedge-cli-example
- key_count: 4
  name: WasmEdge Rust Sdk Example
  slug: wasmedge-rust-sdk-example
finops:
- has_sources: false
  method: generated
  name: WasmEdge Finops
  primary_unit: request
  service_category: API
  slug: wasmedge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wasmedge.png
json_schemas:
- name: WasmEdge Configuration
  property_count: 4
  slug: wasmedge-config
json_structures:
- name: WasmEdge Config Structure
  property_count: 0
  slug: wasmedge-config-structure
jsonld:
- class_count: 10
  name: Wasmedge Context
  property_count: 14
  slug: wasmedge-context
layout: provider
modified: '2026-05-03'
name: WasmEdge
nav: Providers
network: true
overview: 'WasmEdge is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, CNCF, Edge Computing, High Performance, and Runtime.


  The WasmEdge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WasmEdge''s developer surface includes documentation, getting-started guide, engineering blog, and 23 more developer resources.'
plans:
- name: WasmEdge Plans Pricing
  plan_count: 3
  slug: wasmedge-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: WasmEdge Rate Limits
  slug: wasmedge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WasmEdge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wasmedge-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 7.66
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 23.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 17.5
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wasmedge/wasmedge-2026-06-20T201238.png
security:
- kind: domain-security
  name: WasmEdge Domain Security
  slug: wasmedge-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wasmedge
tags:
- Cloud-Native
- CNCF
- Edge Computing
- High Performance
- Runtime
- Serverless
- Wasm
- WebAssembly
website: https://wasmedge.org/
---
