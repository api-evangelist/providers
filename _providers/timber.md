---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vector ships with a local gRPC API that lets you interact with a running Vector instance — inspect component topology, read internal metrics and health, and tap live events flowing through the pipelin
  name: Vector Observability API
  slug: vector-observability-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://vector.dev/blog/index.xml
- group: company
  title: ''
  type: Website
  url: https://www.vector.dev/
- group: auth
  href: https://artifacts.apis.io/timber/security/timber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timber-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vector.dev/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://vector.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://vector.dev/docs/setup/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://vector.dev/docs/reference/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vectordotdev
- group: company
  title: ''
  type: Blog
  url: https://vector.dev/blog/
- group: operate
  title: ''
  type: Support
  url: https://vector.dev/community/
- group: other
  title: ''
  type: Download
  url: https://vector.dev/download/
- group: other
  href: https://artifacts.apis.io/timber/grpc/timber-observability.proto
  title: Vector Observability API (gRPC)
  type: Protobuf
  url: grpc/timber-observability.proto
- group: build
  href: https://artifacts.apis.io/timber/cli/timber-cli.yml
  title: vector CLI
  type: CLI
  url: cli/timber-cli.yml
- group: auth
  href: https://artifacts.apis.io/timber/authentication/timber-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timber-authentication.yml
- group: design
  href: https://artifacts.apis.io/timber/conventions/timber-conventions.yml
  title: ''
  type: Conventions
  url: conventions/timber-conventions.yml
- group: build
  href: https://artifacts.apis.io/timber/packages/timber-packages.yml
  title: ''
  type: Packages
  url: packages/timber-packages.yml
- group: agent
  href: https://artifacts.apis.io/timber/well-known/timber-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timber-well-known.yml
- group: agent
  href: https://artifacts.apis.io/timber/mcp/timber-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/timber-mcp.yml
- group: design
  href: https://artifacts.apis.io/timber/conformance/timber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timber-conformance.yml
- group: design
  href: https://artifacts.apis.io/timber/data-model/timber-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timber-data-model.yml
- group: design
  href: https://artifacts.apis.io/timber/lifecycle/timber-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/timber-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://vector.dev/highlights/
- group: operate
  href: https://artifacts.apis.io/timber/changelog/timber-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/timber-changelog.yml
- group: agent
  href: https://artifacts.apis.io/timber/llms/timber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timber-llms.txt
- group: auth
  href: https://artifacts.apis.io/timber/security/timber-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/timber-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/vectordotdev/vector/blob/master/SECURITY.md
created: '2026-07-17'
description: 'Timber (timber.io) is the developer-tools company, backed by Lux Capital, that built Vector — an open-source, high-performance observability data pipeline written in Rust. The timber.io domain now redirects to vector.dev, and the project is stewarded by Datadog (which acquired Timber in 2021). Vector collects, transforms, and routes logs, metrics, and traces from many sources through a Vector Remap Language (VRL) transform layer to many sinks, running as a single static binary in agent or aggregator roles. Vector is configuration- driven (YAML/TOML/JSON) rather than an HTTP SaaS; its programmable surface is a local gRPC "Observability API" that lets tooling inspect and interact with a running Vector instance (component topology, metrics, health, live event tapping). This profile enriches the Timber/Vector lead with the real developer surface: the gRPC API, the vector CLI, distribution packages, and project security posture.'
image: https://vector.dev/img/open-graph.png
layout: provider
modified: '2026-10-06'
name: Timber
nav: Providers
network: true
overview: 'Timber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Observability, Logs, and Metrics.


  Timber''s developer surface includes documentation, getting-started guide, API reference, engineering blog, support, CLI, authentication, and 19 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 31.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 65.1
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 32.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/timber/timber-2026-09-02T163748.png
security:
- kind: authentication
  name: Timber Authentication
  slug: timber-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Timber Domain Security
  slug: timber-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Timber Vulnerability Disclosure
  slug: timber-vulnerability-disclosure
  summary_line: contact published
slug: timber
tags:
- Company
- Developer Tools
- Observability
- Logs
- Metrics
- Data Pipeline
- Logging
- Monitoring
- Open Source
- gRPC
- Rust
- Datadog
website: https://www.vector.dev/
---
