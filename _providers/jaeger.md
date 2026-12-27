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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jaeger Agentic Access
  operation_count: 9
  slug: jaeger-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: The Jaeger Collector API receives trace spans from instrumented applications and SDKs. Since Jaeger v1.11 the primary protocol is the jaeger.api_v2.CollectorService gRPC endpoint; the collector also a
  name: Jaeger Collector API
  slug: jaeger-collector-api
- description: The Jaeger Remote Storage API is a gRPC-based interface that allows extending Jaeger with custom storage backends. Any backend implementing this API can be deployed as a remote gRPC server and plugged
  name: Jaeger Remote Storage API
  slug: jaeger-remote-storage-api
- description: The Jaeger Remote Sampling API provides HTTP and gRPC endpoints that SDKs use to retrieve sampling strategies for distributed trace collection. It is implemented by the jaeger-collector and defined in
  name: Jaeger Remote Sampling API
  slug: jaeger-remote-sampling-api
- baseURL: http://localhost:16686
  baseurl_source: spec
  description: Endpoints for retrieving service dependency graphs.
  name: Jaeger Dependencies API
  slug: jaeger-dependencies-api
- baseURL: http://localhost:16686
  baseurl_source: spec
  description: Endpoints for retrieving service performance metrics including latency, call rates, and error rates.
  name: Jaeger Metrics API
  slug: jaeger-metrics-api
- baseURL: http://localhost:16686
  baseurl_source: spec
  description: Endpoints for listing services and their operations.
  name: Jaeger Services API
  slug: jaeger-services-api
- baseURL: http://localhost:16686
  baseurl_source: spec
  description: Endpoints for searching and retrieving distributed traces.
  name: Jaeger Traces API
  slug: jaeger-traces-api
artifact_total: 18
collections:
- collection_type: open
  name: Jaeger Query Dependencies API
  slug: open-jaeger-dependencies-api
- collection_type: open
  name: Jaeger Query Dependencies Metrics API
  slug: open-jaeger-metrics-api
- collection_type: open
  name: Jaeger Query API
  slug: open-jaeger-query-api
- collection_type: open
  name: Jaeger Query Dependencies Services API
  slug: open-jaeger-services-api
- collection_type: open
  name: Jaeger Query Dependencies Traces API
  slug: open-jaeger-traces-api
common:
- group: commercial
  href: https://artifacts.apis.io/jaeger/plans/jaeger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jaeger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jaeger/rate-limits/jaeger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jaeger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jaeger/finops/jaeger-finops.yml
  title: ''
  type: FinOps
  url: finops/jaeger-finops.yml
- group: other
  href: https://artifacts.apis.io/jaeger/capabilities/jaeger-capability-edges.yml
  title: Jaeger Business Capability Map
  type: CapabilityMap
  url: capabilities/jaeger-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jaegertracing/jaeger/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/jaegertracing/jaeger/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/jaegertracing/jaeger/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/jaegertracing/jaeger/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/jaegertracing/jaeger/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/jaegertracing/jaeger/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/jaeger/agentic-access/jaeger-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jaeger-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jaeger/security/jaeger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaeger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jaegertracing.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jaegertracing.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jaegertracing.io/docs/latest/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jaegertracing
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/jaegertracing/jaeger
- group: company
  title: ''
  type: Blog
  url: https://www.jaegertracing.io/news/
- group: operate
  title: ''
  type: Community
  url: https://www.jaegertracing.io/get-involved/
- group: operate
  title: ''
  type: Support
  url: https://www.jaegertracing.io/get-in-touch/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/jaegertracing/jaeger/blob/main/CHANGELOG.md
- group: design
  href: https://artifacts.apis.io/jaeger/json-ld/jaeger-trace.yml
  title: ''
  type: JSONLD
  url: json-ld/jaeger-trace.yml
- group: docs
  href: https://artifacts.apis.io/jaeger/json-schema/jaeger-trace.yml
  title: ''
  type: JSONSchema
  url: json-schema/jaeger-trace.yml
- group: commercial
  href: https://artifacts.apis.io/jaeger/terms/jaeger-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jaeger-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/jaeger/data-license/jaeger-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jaeger-data-license.yml
created: '2025-01-01'
description: Jaeger is an open source, end-to-end distributed tracing system for monitoring and troubleshooting microservices-based architectures. Jaeger provides visibility into distributed system behavior through trace collection, storage, and visualization.
finops:
- has_sources: false
  method: generated
  name: Jaeger Finops
  primary_unit: request
  service_category: API
  slug: jaeger-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jaeger.png
layout: provider
modified: '2026-05-19'
name: Jaeger
nav: Providers
network: true
overview: 'Jaeger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Dependencies API, Metrics API, Services API, and 4 more. Tagged areas include Distributed Tracing, Microservices, Monitoring, and Observability.


  The Jaeger catalog on APIs.io includes 1 Spectral governance ruleset.


  Jaeger''s developer surface includes documentation, getting-started guide, engineering blog, support, changelog, and 20 more developer resources.'
plans:
- name: Jaeger Plans Pricing
  plan_count: 3
  slug: jaeger-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Jaeger Rate Limits
  slug: jaeger-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Jaeger — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: jaeger-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 6.85
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 31.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.3
    catalog_earned_first_party: 0.0
    catalog_gap: 78.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 45.2
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jaeger/jaeger-2026-06-20T183651.png
security:
- kind: domain-security
  name: Jaeger Domain Security
  slug: jaeger-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jaeger
tags:
- Distributed Tracing
- Microservices
- Monitoring
- Observability
website: https://www.jaegertracing.io/
---
