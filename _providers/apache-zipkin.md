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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apache Zipkin Agentic Access
  operation_count: 9
  slug: apache-zipkin-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL_template: http://{host}:{port}/api/v2
  baseurl_source: spec_template
  description: Tag key/value autocompletion
  name: Apache Zipkin Autocomplete API
  slug: apache-zipkin-autocomplete-api
- baseURL_template: http://{host}:{port}/api/v2
  baseurl_source: spec_template
  description: Service discovery and dependency links
  name: Apache Zipkin Services API
  slug: apache-zipkin-services-api
- baseURL_template: http://{host}:{port}/api/v2
  baseurl_source: spec_template
  description: Ingest spans and query span names
  name: Apache Zipkin Spans API
  slug: apache-zipkin-spans-api
- baseURL_template: http://{host}:{port}/api/v2
  baseurl_source: spec_template
  description: Query trace data
  name: Apache Zipkin Traces API
  slug: apache-zipkin-traces-api
artifact_total: 31
collections:
- collection_type: open
  name: Zipkin autocomplete API
  slug: open-apache-zipkin-autocomplete-api
- collection_type: open
  name: Zipkin autocomplete services API
  slug: open-apache-zipkin-services-api
- collection_type: open
  name: Zipkin autocomplete spans API
  slug: open-apache-zipkin-spans-api
- collection_type: open
  name: Zipkin autocomplete traces API
  slug: open-apache-zipkin-traces-api
- collection_type: open
  name: Zipkin API
  slug: open-apache-zipkin
common:
- group: commercial
  href: https://artifacts.apis.io/apache-zipkin/plans/apache-zipkin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-zipkin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-zipkin/rate-limits/apache-zipkin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-zipkin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-zipkin/finops/apache-zipkin-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-zipkin-finops.yml
- group: other
  href: https://artifacts.apis.io/apache-zipkin/capabilities/apache-zipkin-capability-edges.yml
  title: Apache Zipkin Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-zipkin-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openzipkin/zipkin/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/openzipkin/zipkin/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/openzipkin/zipkin/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/openzipkin/zipkin/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-zipkin/agentic-access/apache-zipkin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-zipkin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-zipkin/security/apache-zipkin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-zipkin-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/openzipkin/zipkin
- group: docs
  title: ''
  type: Documentation
  url: https://zipkin.io/pages/documentation.html
- group: start
  title: ''
  type: Portal
  url: https://zipkin.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://zipkin.io/pages/quickstart.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/openzipkin/zipkin/releases
- group: operate
  title: ''
  type: Support
  url: https://gitter.im/openzipkin/zipkin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/py_zipkin/
- group: build
  title: Java SDK
  type: SDKs
  url: https://search.maven.org/search?q=io.zipkin
- group: commercial
  href: https://artifacts.apis.io/apache-zipkin/terms/apache-zipkin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-zipkin-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-zipkin/data-license/apache-zipkin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-zipkin-data-license.yml
created: '2026-03-16'
description: Apache Zipkin is a distributed tracing system that helps gather timing data needed to troubleshoot latency problems in service architectures. It manages both the collection and lookup of tracing data through a collector and query service. Zipkin provides a REST API, web UI, and multiple storage backends (Cassandra, Elasticsearch, MySQL). It supports the B3 propagation format and is compatible with OpenZipkin instrumentation libraries. Originally created at Twitter, it is now maintained as an open-source project.
features:
- description: Collect timing and metadata for distributed service calls with B3 propagation headers.
  name: Distributed Trace Collection
- description: Web UI and REST API for searching and visualizing distributed traces with latency analysis.
  name: Trace Query and Visualization
- description: Automatic service call graph generation from collected trace data.
  name: Service Dependency Graph
- description: Cassandra, Elasticsearch, and MySQL storage backends for different scale requirements.
  name: Multiple Storage Backends
- description: Accepts OTLP/Zipkin spans from OpenTelemetry instrumented services.
  name: OpenTelemetry Compatible
- description: Standard B3 trace propagation headers for distributed context passing across services.
  name: B3 Propagation
finops:
- has_sources: false
  method: generated
  name: Apache Zipkin Finops
  primary_unit: request
  service_category: API
  slug: apache-zipkin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-zipkin.png
integrations:
- description: Spring Boot auto-instrumentation for trace propagation and Zipkin reporting.
  name: Spring Cloud Sleuth
- description: Java instrumentation library (Brave) for adding Zipkin tracing to Java applications.
  name: Brave
- description: Elasticsearch storage backend for scalable trace data storage and search.
  name: Elasticsearch
- description: Cassandra storage backend for high-volume trace data.
  name: Apache Cassandra
- description: OpenTelemetry Zipkin exporter for reporting OTLP traces to Zipkin.
  name: OpenTelemetry
- description: Kafka collector for ingesting spans from high-throughput microservice architectures.
  name: Kafka
layout: provider
modified: '2026-04-19'
name: Apache Zipkin
nav: Providers
network: true
overview: 'Apache Zipkin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Autocomplete API, Services API, Spans API, and 1 more. Tagged areas include Distributed Tracing, Microservices, Monitoring, Observability, and Open Source.


  The Apache Zipkin catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Zipkin''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, and 16 more developer resources.'
plans:
- name: Apache Zipkin Plans Pricing
  plan_count: 3
  slug: apache-zipkin-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Apache Zipkin Rate Limits
  slug: apache-zipkin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Apache Zipkin API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: apache-zipkin-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    - against: base
      contribution: 5.02
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 44.5
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 85.0
  previous_composite: 38.3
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
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-zipkin/apache-zipkin-2026-06-20T172158.png
security:
- kind: domain-security
  name: Apache Zipkin Domain Security
  slug: apache-zipkin-domain-security
  summary_line: TLSv1.3
slug: apache-zipkin
tags:
- Distributed Tracing
- Microservices
- Monitoring
- Observability
- Open Source
use_cases:
- description: Identify bottlenecks and slow service calls in distributed architectures.
  name: Microservices Latency Troubleshooting
- description: Automatically discover and visualize service-to-service call graphs.
  name: Service Dependency Mapping
- description: Compare trace data before and after deployments to detect performance regressions.
  name: Performance Regression Detection
- description: Follow distributed call chains to identify the root cause of errors and failures.
  name: Root Cause Analysis
website: https://zipkin.io/
---
