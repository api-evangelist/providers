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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OTLP gRPC API defines Protocol Buffers service definitions for exporting traces, metrics, and logs over gRPC. It is the primary transport for OpenTelemetry data between SDK instrumentation, the Op
  name: OpenTelemetry Protocol (OTLP) gRPC API
  slug: opentelemetry-protocol-otlp-grpc-api
- description: 'The OpenTelemetry Collector is a vendor-agnostic proxy for receiving, processing, and exporting telemetry data. It exposes HTTP and gRPC endpoints for receiving OTLP data and provides a configuration '
  name: OpenTelemetry Collector API
  slug: opentelemetry-collector-api
- description: The OpenTelemetry SDK API specifies language-level interfaces for instrumentation, including the Tracer, Meter, and Logger APIs used by application code to create spans, record metrics, and emit log r
  name: OpenTelemetry SDK API
  slug: opentelemetry-sdk-api
- baseURL: http://localhost:4318
  baseurl_source: spec
  description: The Logs API from OpenTelemetry — 1 operation(s) for logs.
  name: OpenTelemetry Logs API
  phrasing_intents:
  - id: exportLogs
    intent: Export log records over OTLP
    question: How do I send log records to an OpenTelemetry collector over HTTP?
  phrasing_ops: 1
  slug: opentelemetry-logs-api
- baseURL: http://localhost:4318
  baseurl_source: spec
  description: The Metrics API from OpenTelemetry — 1 operation(s) for metrics.
  name: OpenTelemetry Metrics API
  phrasing_intents:
  - id: exportMetrics
    intent: Export metrics over OTLP
    question: How do I send metrics to an OTLP collector?
  phrasing_ops: 1
  slug: opentelemetry-metrics-api
- baseURL: http://localhost:4318
  baseurl_source: spec
  description: The Traces API from OpenTelemetry — 1 operation(s) for traces.
  name: OpenTelemetry Traces API
  phrasing_intents:
  - id: exportTraces
    intent: Export trace data over OTLP
    question: How do I send a batch of spans to an OTLP collector?
  phrasing_ops: 1
  slug: opentelemetry-traces-api
artifact_total: 15
asyncapis:
- description: The OpenTelemetry Protocol (OTLP) defines the event-driven telemetry export pipeline through which instrumented applications and OpenTelemetry Collectors push batches of traces, metrics, and logs to o
  name: OpenTelemetry Protocol (OTLP) Telemetry Events
  slug: opentelemetry-otlp-asyncapi
collections:
- collection_type: open
  name: OpenTelemetry Protocol (OTLP) HTTP Logs API
  slug: open-opentelemetry-logs-api
- collection_type: open
  name: OpenTelemetry Protocol (OTLP) HTTP Metrics API
  slug: open-opentelemetry-metrics-api
- collection_type: open
  name: OpenTelemetry Protocol (OTLP) HTTP Traces API
  slug: open-opentelemetry-traces-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/opentelemetry/overview
- group: commercial
  href: https://artifacts.apis.io/opentelemetry/plans/opentelemetry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentelemetry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentelemetry/rate-limits/opentelemetry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentelemetry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentelemetry/finops/opentelemetry-finops.yml
  title: ''
  type: FinOps
  url: finops/opentelemetry-finops.yml
- group: other
  href: https://artifacts.apis.io/opentelemetry/capabilities/opentelemetry-capability-edges.yml
  title: OpenTelemetry Business Capability Map
  type: CapabilityMap
  url: capabilities/opentelemetry-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/open-telemetry/opentelemetry-proto/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/open-telemetry/opentelemetry-proto/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/open-telemetry/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/open-telemetry/opentelemetry-proto/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/open-telemetry/opentelemetry-proto/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/opentelemetry/security/opentelemetry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentelemetry-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opentelemetry
- group: company
  title: OpenTelemetry
  type: Website
  url: https://opentelemetry.io/
- group: docs
  title: Documentation
  type: Documentation
  url: https://opentelemetry.io/docs/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://opentelemetry.io/docs/getting-started/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/open-telemetry
- group: build
  title: OpenTelemetry Specification
  type: GitHubRepository
  url: https://github.com/open-telemetry/opentelemetry-specification
- group: build
  title: SDKs
  type: SDKs
  url: https://opentelemetry.io/docs/languages/
- group: company
  title: Blog
  type: Blog
  url: https://opentelemetry.io/blog/
- group: operate
  title: Community
  type: Community
  url: https://opentelemetry.io/community/
- group: operate
  title: Slack
  type: Slack
  url: https://cloud-native.slack.com/archives/CJFCJHG4Q
- group: operate
  title: Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/open-telemetry
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://github.com/open-telemetry/opentelemetry-specification/blob/main/CHANGELOG.md
- group: auth
  title: Security
  type: Security
  url: https://github.com/open-telemetry/opentelemetry-collector/security/policy
- group: build
  title: ''
  type: Integrations
  url: https://opentelemetry.io/ecosystem/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://opentelemetry.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/opentelemetry/terms/opentelemetry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opentelemetry-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/opentelemetry/data-license/opentelemetry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opentelemetry-data-license.yml
created: '2025-01-01'
description: Vendor-neutral open-source observability framework for cloud-native software, providing a collection of tools, APIs, and SDKs for instrumenting, generating, collecting, and exporting telemetry data including metrics, logs, and traces.
finops:
- has_sources: false
  method: generated
  name: OpenTelemetry Finops
  primary_unit: request
  service_category: API
  slug: opentelemetry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opentelemetry.png
layout: provider
modified: '2026-04-28'
name: OpenTelemetry
nav: Providers
network: true
overview: 'OpenTelemetry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Logs API, Metrics API, Traces API, and 3 more. Tagged areas include Cloud-Native, Logging, Metrics, Monitoring, and Observability.


  The OpenTelemetry catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpenTelemetry''s developer surface includes documentation, getting-started guide, engineering blog, Stack Overflow tag, changelog, and 23 more developer resources.'
plans:
- name: OpenTelemetry Plans Pricing
  plan_count: 3
  slug: opentelemetry-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: OpenTelemetry Rate Limits
  slug: opentelemetry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: OpenTelemetry — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 7
  slug: opentelemetry-asyncapi-spectral-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 2.63
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.9
    catalog_earned_first_party: 0.0
    catalog_gap: 67.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 59.4
    developer_ergonomics: 43.0
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 39.5
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opentelemetry/opentelemetry-2026-06-20T191044.png
security:
- kind: domain-security
  name: OpenTelemetry Domain Security
  slug: opentelemetry-domain-security
  summary_line: TLSv1.3 · HSTS
slug: opentelemetry
tags:
- Cloud-Native
- Logging
- Metrics
- Monitoring
- Observability
- Open Source
- Tracing
website: https://opentelemetry.io/
---
