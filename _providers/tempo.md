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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tempo Agentic Access
  operation_count: 7
  slug: tempo-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: TraceQL is a query language developed for Grafana Tempo that allows filtering and selecting spans within traces. The TraceQL search API endpoint enables rich span-level filtering using a pipeline synt
  name: Tempo TraceQL API
  slug: tempo-traceql-api
- baseURL: http://localhost:3200
  baseurl_source: declared
  description: Health and readiness endpoints
  name: Tempo Health API
  slug: tempo-health-api
- baseURL: http://localhost:3200
  baseurl_source: declared
  description: Generate metrics from trace data
  name: Tempo Metrics API
  slug: tempo-metrics-api
- baseURL: http://localhost:3200
  baseurl_source: declared
  description: Search traces and spans using TraceQL
  name: Tempo Search API
  slug: tempo-search-api
- baseURL: http://localhost:3200
  baseurl_source: declared
  description: Discover tag keys and values in trace data
  name: Tempo Tags API
  slug: tempo-tags-api
- baseURL: http://localhost:3200
  baseurl_source: declared
  description: Retrieve individual traces by trace ID
  name: Tempo Traces API
  slug: tempo-traces-api
artifact_total: 25
collections:
- collection_type: open
  name: Grafana Tempo HTTP Health API
  slug: open-tempo-health-api
- collection_type: open
  name: Grafana Tempo HTTP Health Metrics API
  slug: open-tempo-metrics-api
- collection_type: open
  name: Grafana Tempo HTTP Health Search API
  slug: open-tempo-search-api
- collection_type: open
  name: Grafana Tempo HTTP Health Tags API
  slug: open-tempo-tags-api
- collection_type: open
  name: Grafana Tempo HTTP Health Traces API
  slug: open-tempo-traces-api
- collection_type: open
  name: Grafana Tempo HTTP API
  slug: open-tempo
common:
- group: commercial
  href: https://artifacts.apis.io/tempo/plans/tempo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tempo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tempo/rate-limits/tempo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tempo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tempo/finops/tempo-finops.yml
  title: ''
  type: FinOps
  url: finops/tempo-finops.yml
- group: other
  href: https://artifacts.apis.io/tempo/capabilities/tempo-capability-edges.yml
  title: Tempo Business Capability Map
  type: CapabilityMap
  url: capabilities/tempo-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/grafana/tempo/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/grafana/tempo/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/grafana/tempo/blob/main/CONTRIBUTING.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/grafana/tempo/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/tempo/agentic-access/tempo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tempo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tempo/security/tempo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tempo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tempo/security/tempo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempo-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tempohq
- group: company
  title: ''
  type: Website
  url: https://grafana.com/oss/tempo/
- group: docs
  title: ''
  type: Documentation
  url: https://grafana.com/docs/tempo/latest/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/grafana/tempo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grafana
- group: other
  title: ''
  type: Helm Chart
  url: https://grafana.github.io/helm-charts
- group: other
  title: ''
  type: Docker Hub
  url: https://hub.docker.com/r/grafana/tempo
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/grafana/tempo/releases
- group: operate
  title: ''
  type: Community
  url: https://community.grafana.com/c/grafana-tempo/
- group: operate
  title: ''
  type: Slack
  url: https://grafana.slack.com/archives/C01BULREPHA
- group: company
  title: ''
  type: Blog
  url: https://grafana.com/blog/tag/traces/
- group: start
  title: ''
  type: GettingStarted
  url: https://grafana.com/docs/tempo/latest/getting-started/
- group: docs
  href: https://artifacts.apis.io/tempo/openapi/_original/tempo-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tempo-openapi.yml
- group: design
  href: https://artifacts.apis.io/tempo/json-ld/tempo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tempo-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tempo/json-schema/tempo-trace-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tempo-trace-schema.json
- group: design
  href: https://artifacts.apis.io/tempo/json-structure/tempo-trace-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tempo-trace-structure.json
- group: design
  href: https://artifacts.apis.io/tempo/rules/tempo-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tempo-rules.yml
- group: design
  href: https://artifacts.apis.io/tempo/vocabulary/tempo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tempo-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://grafana.com/integrations/
created: '2026-03-25'
description: Tempo is an open source, high-scale distributed tracing backend from Grafana Labs. Designed for cost-efficient, object storage-backed trace storage with minimal operational overhead. Integrates with popular open telemetry standards including OpenTelemetry, Jaeger, Zipkin, and W3C Trace Context. Provides HTTP query APIs for trace retrieval, search, tag discovery, and metrics generation.
examples:
- key_count: 2
  name: Tempo Get Trace Example
  slug: tempo-get-trace-example
- key_count: 2
  name: Tempo Search Traceql Example
  slug: tempo-search-traceql-example
finops:
- has_sources: false
  method: generated
  name: Tempo Finops
  primary_unit: request
  service_category: API
  slug: tempo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tempo.png
json_schemas:
- name: Grafana Tempo Trace
  property_count: 1
  slug: tempo-trace
json_structures:
- name: Tempo Trace Structure
  property_count: 0
  slug: tempo-trace-structure
jsonld:
- class_count: 7
  name: Tempo Context
  property_count: 14
  slug: tempo-context
layout: provider
modified: '2026-05-19'
name: Tempo
nav: Providers
network: true
overview: 'Tempo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Health API, Metrics API, Search API, and 3 more. Tagged areas include Distributed Tracing, Observability, OpenTelemetry, Grafana, and Monitoring.


  The Tempo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tempo''s developer surface includes documentation, release notes, engineering blog, getting-started guide, and 26 more developer resources.'
plans:
- name: Tempo Plans Pricing
  plan_count: 3
  slug: tempo-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Tempo Rate Limits
  slug: tempo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tempo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tempo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Tempo API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: tempo-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: base
      contribution: 2.86
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 36.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 56.9
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tempo/tempo-2026-06-20T195059.png
security:
- kind: domain-security
  name: Tempo Domain Security
  slug: tempo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tempo Trust Center
  slug: tempo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP, GDPR, CSA STAR
slug: tempo
tags:
- Distributed Tracing
- Observability
- OpenTelemetry
- Grafana
- Monitoring
website: https://grafana.com/oss/tempo/
---
