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
api_count: 4
apis:
- description: The Component Model specification repository under the W3C WebAssembly Community Group. Contains design documents, the formal specification drafts, the WIT grammar, the canonical ABI, and the binary a
  name: WebAssembly Component Model Specification
  slug: specification
- description: WIT is the interface definition language for the Component Model. WIT describes the imports and exports of a component using interfaces and worlds. WIT is consumed by language toolchains to generate b
  name: WebAssembly Interface Type (WIT)
  slug: wit
- description: WASI Preview 2 is the first WASI release built on the Component Model. It defines a set of interfaces such as wasi:filesystem, wasi:io, wasi:http, wasi:cli, and wasi:sockets that components can import
  name: WebAssembly System Interface Preview 2
  slug: wasi-preview-2
- description: A landscape of toolchains and runtimes that implement the Component Model, including Wasmtime, Jco, wit-bindgen language bindings, cargo-component for Rust, ComponentizeJS, and Spin for serverless Was
  name: Component Model Implementations
  slug: bytecode-alliance-implementations
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/component-model/plans/component-model-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/component-model-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/component-model/rate-limits/component-model-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/component-model-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/component-model/finops/component-model-finops.yml
  title: ''
  type: FinOps
  url: finops/component-model-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/WebAssembly/component-model/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/WebAssembly/.github/blob/main/CODE_OF_CONDUCT.md
- group: auth
  href: https://artifacts.apis.io/component-model/security/component-model-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/component-model-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://component-model.bytecodealliance.org/
- group: docs
  title: ''
  type: Documentation
  url: https://component-model.bytecodealliance.org/design/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/WebAssembly/component-model
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WebAssembly
- group: docs
  title: ''
  type: Reference
  url: https://wasi.dev/
- group: docs
  title: ''
  type: Reference
  url: https://bytecodealliance.org/
- group: other
  title: ''
  type: Working Group
  url: https://www.w3.org/community/webassembly/
created: '2025-01-01'
description: The WebAssembly Component Model is a broad-reaching architecture for building interoperable WebAssembly libraries, applications, and environments. It defines components as portable, sandboxed units of code that can compose with each other across language and runtime boundaries. The model introduces interfaces, worlds, and the WebAssembly Interface Type (WIT) language, along with a canonical ABI, binary and text formats, and a concurrency model. The Component Model underpins the WebAssembly System Interface (WASI) Preview 2 and is the foundation for portable Wasm on browsers, servers, edge, and embedded environments.
finops:
- has_sources: false
  method: generated
  name: Component Model Finops
  primary_unit: request
  service_category: API
  slug: component-model-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/component-model.png
layout: provider
modified: '2026-04-28'
name: Component Model
nav: Providers
network: true
overview: 'Component Model is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ABI, Bytecode Alliance, Components, Interfaces, and Modular.


  Component Model''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: Component Model Plans Pricing
  plan_count: 3
  slug: component-model-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Component Model Rate Limits
  slug: component-model-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/component-model/component-model-2026-06-20T174832.png
security:
- kind: domain-security
  name: Component Model Domain Security
  slug: component-model-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: component-model
tags:
- ABI
- Bytecode Alliance
- Components
- Interfaces
- Modular
- Specification
- WASI
- WebAssembly
- WIT
- World
website: https://component-model.bytecodealliance.org/
---
