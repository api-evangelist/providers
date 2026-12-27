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
- description: The Spin HTTP Trigger API handles incoming HTTP requests and routes them to the appropriate Spin component. Components receive an HTTP request object and return an HTTP response. Supported via the Spi
  name: Spin HTTP Trigger API
  slug: spin-http-trigger-api
- description: The Spin Key-Value Store API provides Spin components with access to a persistent key-value storage service. Components read, write, and delete key-value pairs using the Spin SDK. The underlying store
  name: Spin Key-Value Store API
  slug: spin-key-value-api
- description: The Spin SQLite API provides Spin components with access to an embedded relational database. Components can execute SQL queries and statements using the Spin SDK's SQLite interface, enabling structure
  name: Spin SQLite API
  slug: spin-sqlite-api
- description: The Spin Serverless AI API enables Spin components to run AI inference using built-in language model support (Llama 2, CodeLlama, etc.) via the Spin SDK's infer() function. Components must declare the
  name: Spin Serverless AI API
  slug: spin-serverless-ai-api
- description: The Spin Variables API provides runtime access to application configuration variables defined in spin.toml. Variables can be required or optional with defaults, and can be marked as secrets. At runtim
  name: Spin Variables API
  slug: spin-variables-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/spin/plans/spin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spin/rate-limits/spin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spin/finops/spin-finops.yml
  title: ''
  type: FinOps
  url: finops/spin-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/fermyon/spin/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/spinframework/spin/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/spinframework/spin/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spinframework/spin/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/fermyon/spin/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/spin/security/spin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spin-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fermyon
- group: docs
  href: https://artifacts.apis.io/spin/json-schema/spin-manifest.json
  title: ''
  type: JSONSchema
  url: json-schema/spin-manifest.json
- group: design
  href: https://artifacts.apis.io/spin/rules/spin-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spin-rules.yml
- group: design
  href: https://artifacts.apis.io/spin/vocabulary/spin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spin-vocabulary.yml
- group: company
  title: ''
  type: Website
  url: https://spinframework.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://spinframework.dev/v3/
- group: start
  title: ''
  type: GettingStarted
  url: https://spinframework.dev/v3/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fermyon
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fermyon/spin
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/fermyon/spin/releases
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/fermyon/spin/blob/main/ROADMAP.md
- group: operate
  title: ''
  type: Community
  url: https://www.fermyon.com/community
- group: company
  title: ''
  type: Blog
  url: https://www.fermyon.com/blog
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/AAFNfS7NGf
- group: other
  title: ''
  type: X
  url: https://twitter.com/fermyon
- group: commercial
  href: https://artifacts.apis.io/spin/terms/spin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spin-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/spin/data-license/spin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spin-data-license.yml
created: '2026-03-26'
description: Spin is an open source framework by Fermyon for building and running fast, secure, and composable cloud microservices with WebAssembly. Spin provides a developer experience for creating event-driven serverless applications that compile to WebAssembly and run on any platform that supports the Spin runtime including local dev environments, Kubernetes (via SpinKube), and Fermyon Cloud.
examples:
- key_count: 2
  name: Spin Manifest Example
  slug: spin-manifest-example
finops:
- has_sources: false
  method: generated
  name: Spin Finops
  primary_unit: request
  service_category: API
  slug: spin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spin.png
json_schemas:
- name: Spin Application Manifest
  property_count: 4
  slug: spin-manifest
json_structures:
- name: Spin Manifest Structure
  property_count: 0
  slug: spin-manifest-structure
jsonld:
- class_count: 3
  name: Spin Context
  property_count: 15
  slug: spin-context
layout: provider
modified: '2026-05-02'
name: Spin
nav: Providers
network: true
overview: 'Spin is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Microservices, Serverless, and WebAssembly.


  The Spin catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spin''s developer surface includes documentation, getting-started guide, release notes, engineering blog, and 22 more developer resources.'
plans:
- name: Spin Plans Pricing
  plan_count: 3
  slug: spin-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Spin Rate Limits
  slug: spin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spin — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spin-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Spin API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: spin-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 7.48
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 25.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 12.7
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 100.0
  previous_composite: 32.1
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
screenshot: https://apis.io/screenshots/spin/spin-2026-06-20T194314.png
security:
- kind: domain-security
  name: Spin Domain Security
  slug: spin-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: spin
tags:
- Cloud-Native
- Microservices
- Serverless
- WebAssembly
website: https://spinframework.dev/
---
