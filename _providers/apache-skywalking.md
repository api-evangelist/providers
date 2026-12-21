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
    agent_skills: verified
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-20'
api_count: 3
apis:
- description: The SkyWalking GraphQL Query API provides a comprehensive query interface for retrieving observability data including traces, metrics, logs, alarms, topology maps, and profiling results. It supports m
  name: Apache SkyWalking GraphQL Query API
  slug: apache-skywalking-graphql-query-api
- description: 'The SkyWalking HTTP REST API exposes endpoints on port 12800 for health checks, PromQL-compatible metrics queries (Prometheus Query Language), LogQL log queries, and dynamic configuration management. '
  name: Apache SkyWalking REST API
  slug: apache-skywalking-rest-api
- description: The SkyWalking data collection protocol defines gRPC service definitions for telemetry data ingestion from language agents and service mesh proxies. It covers trace data (v3), JVM metrics, meter proto
  name: Apache SkyWalking gRPC Data Collect Protocol
  slug: apache-skywalking-grpc-data-collect-protocol
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/apache-skywalking/plans/apache-skywalking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-skywalking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-skywalking/rate-limits/apache-skywalking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-skywalking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-skywalking/finops/apache-skywalking-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-skywalking-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/skywalking-query-protocol/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: auth
  href: https://artifacts.apis.io/apache-skywalking/security/apache-skywalking-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-skywalking-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-skywalking/security/apache-skywalking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-skywalking-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache?q=skywalking
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/skywalking
- group: docs
  title: ''
  type: Documentation
  url: https://skywalking.apache.org/docs/
- group: start
  title: ''
  type: Portal
  url: https://skywalking.apache.org/
- group: company
  title: ''
  type: Blog
  url: https://skywalking.apache.org/blog/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/skywalking/releases
- group: operate
  title: ''
  type: Support
  url: https://skywalking.apache.org/community/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: build
  title: Java Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-java
- group: build
  title: Python Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-python
- group: build
  title: Go Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-go
- group: build
  title: Node.js Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-nodejs
- group: build
  title: PHP Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-php
- group: build
  title: Ruby Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-ruby
- group: build
  title: Rust Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-rust
- group: build
  title: JavaScript Browser Agent SDK
  type: SDKs
  url: https://github.com/apache/skywalking-client-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apache/skywalking-ai-sessionizer
created: '2026-03-16'
description: Apache SkyWalking is an open-source APM (Application Performance Monitoring) system that provides monitoring, tracing, and diagnosing capabilities for distributed systems in cloud native architectures. It supports auto-instrumentation for Java, .NET, Python, Go, Node.js, PHP, and Ruby, offering distributed tracing, metrics collection, log aggregation, and continuous profiling through a unified observability platform governed by the Apache Software Foundation.
features:
- description: Auto-instrumented distributed tracing across 10+ languages with trace correlation and cross-service propagation.
  name: Distributed Tracing
- description: Service, instance, and endpoint metrics with SkyWalking Metrics Query Expression (MQE) engine.
  name: Metrics Collection
- description: Centralized log collection and search with LAL (Log Analysis Language) rules.
  name: Log Aggregation
- description: Automatic service dependency mapping and topology visualization.
  name: Service Topology
- description: Rule-based alerting on metrics thresholds with webhook and notification integrations.
  name: Alarm System
- description: CPU, memory, and network profiling via async-profiler, pprof, and eBPF.
  name: Continuous Profiling
- description: Out-of-process network performance profiling using eBPF without code instrumentation.
  name: eBPF Network Profiling
- description: Prometheus Query Language API for Grafana and other Prometheus-compatible tools.
  name: PromQL Compatibility
- description: Native observability database optimized for time-series and trace data storage.
  name: BanyanDB Storage
- description: Hierarchical service model supporting mesh, Kubernetes, APISIX gateway, and custom layers.
  name: Multi-Layer Service Model
finops:
- has_sources: false
  method: generated
  name: Apache SkyWalking Finops
  primary_unit: request
  service_category: API
  slug: apache-skywalking-finops
  template: true
graphqls:
- description: The SkyWalking GraphQL Query API provides a comprehensive query interface for retrieving observability data including traces, metrics, logs, alarms, topology maps, and profiling results. It supports m
  name: Apache SkyWalking GraphQL API
  slug: apache-skywalking-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-skywalking.png
integrations:
- description: Native Kubernetes monitoring via skywalking-kubernetes Helm charts and event integration.
  name: Kubernetes
- description: PromQL-compatible metrics API enables native Grafana dashboard integration.
  name: Grafana
- description: Service mesh telemetry collection from Istio-managed service traffic.
  name: Istio
- description: API Gateway integration for monitoring API traffic through Apache APISIX.
  name: APISIX
- description: Elasticsearch and OpenSearch backend storage for trace and log data.
  name: Elasticsearch
- description: Native high-performance observability database built for SkyWalking.
  name: BanyanDB
- description: Kafka-based data pipeline for high-throughput telemetry ingestion.
  name: Kafka
- description: OpenTelemetry receiver for ingesting OTLP traces, metrics, and logs.
  name: OpenTelemetry
layout: provider
modified: '2026-04-19'
name: Apache SkyWalking
nav: Providers
network: true
overview: 'Apache SkyWalking is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include APM, Application Performance Monitoring, Cloud-Native, Distributed Tracing, and Monitoring.


  Apache SkyWalking''s developer surface includes documentation, developer portal, engineering blog, release notes, support, and 20 more developer resources.'
plans:
- name: Apache SkyWalking Plans Pricing
  plan_count: 3
  slug: apache-skywalking-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Apache SkyWalking Rate Limits
  slug: apache-skywalking-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 22.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 22.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-skywalking/apache-skywalking-2026-06-20T172144.png
security:
- kind: domain-security
  name: Apache SkyWalking Domain Security
  slug: apache-skywalking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache SkyWalking Vulnerability Disclosure
  slug: apache-skywalking-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-skywalking
tags:
- APM
- Application Performance Monitoring
- Cloud-Native
- Distributed Tracing
- Monitoring
- Observability
- Open Source
- Tracing
use_cases:
- description: End-to-end monitoring and tracing for microservices architectures in Kubernetes.
  name: Microservices Observability
- description: Integration with Istio and other service meshes for traffic and performance monitoring.
  name: Service Mesh Monitoring
- description: Trace-based root cause analysis for distributed system failures and latency issues.
  name: Root Cause Analysis
- description: Service level agreement monitoring with metrics dashboards and alerting.
  name: SLA Monitoring
- description: Always-on profiling for performance optimization without overhead in production.
  name: Continuous Profiling
website: https://www.apache.org/
---
