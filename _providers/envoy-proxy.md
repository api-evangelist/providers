---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 4
  name: Envoy Proxy Agentic Access
  operation_count: 32
  slug: envoy-proxy-agentic-access
  summary_line: 32 operations · 16 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: The Envoy Rate Limit Service (RLS) is a gRPC-based API that allows Envoy to delegate rate limiting decisions to an external service. When a request matches a configured rate limit rule, Envoy calls th
  name: Envoy Proxy Rate Limit Service API
  slug: rate-limit-service-api
- description: The Envoy Health Discovery Service (HDS) is a gRPC-based API that enables a management server to instruct Envoy to perform health checks on behalf of the control plane and report results back. This al
  name: Envoy Proxy Health Discovery Service API
  slug: health-discovery-service-api
- description: The Envoy gRPC Access Log Service (ALS) API provides a streaming gRPC interface for receiving access log entries from Envoy instances in real time. It enables centralized log aggregation by allowing E
  name: Envoy Proxy gRPC Access Log Service API
  slug: access-log-service-api
- description: The Envoy External Processing API is a gRPC-based service that enables an external server to inspect and modify HTTP requests and responses as they pass through Envoy. This extensibility mechanism sup
  name: Envoy Proxy External Processing API
  slug: external-processing-api
- description: The Envoy External Authorization API provides a gRPC or HTTP interface for delegating authorization decisions to an external service. When a request arrives, Envoy calls the ext_authz service, which c
  name: Envoy Proxy External Authorization API
  slug: external-authorization-api
- description: The Envoy Metrics Service API is a gRPC-based interface for streaming Envoy's statistics and metrics to a remote metrics collection service. It allows operators to centralize telemetry data from multi
  name: Envoy Proxy Metrics Service API
  slug: metrics-service-api
- description: The Envoy Tap Service API provides a mechanism for intercepting and recording HTTP and TCP traffic passing through Envoy. The tap filter matches requests and responses based on configurable conditions
  name: Envoy Proxy Tap Service API
  slug: tap-service-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: TLS certificate information endpoints.
  name: Envoy Proxy Certificates API
  slug: envoy-proxy-certificates-api
- baseURL: http://localhost:18000
  baseurl_source: spec
  description: Cluster Discovery Service (CDS) endpoints for dynamically discovering upstream clusters.
  name: Envoy Proxy Cluster Discovery API
  slug: envoy-proxy-cluster-discovery-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Cluster management and information endpoints.
  name: Envoy Proxy Clusters API
  slug: envoy-proxy-clusters-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Configuration inspection and dump endpoints.
  name: Envoy Proxy Configuration API
  slug: envoy-proxy-configuration-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Debugging and traffic inspection endpoints.
  name: Envoy Proxy Debugging API
  slug: envoy-proxy-debugging-api
- baseURL: http://localhost:18000
  baseurl_source: spec
  description: Endpoint Discovery Service (EDS) endpoints for dynamically discovering cluster endpoints.
  name: Envoy Proxy Endpoint Discovery API
  slug: envoy-proxy-endpoint-discovery-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: General admin interface endpoints.
  name: Envoy Proxy General API
  slug: envoy-proxy-general-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Health check management endpoints.
  name: Envoy Proxy Health API
  slug: envoy-proxy-health-api
- baseURL: http://localhost:18000
  baseurl_source: spec
  description: Listener Discovery Service (LDS) endpoints for dynamically discovering listeners.
  name: Envoy Proxy Listener Discovery API
  slug: envoy-proxy-listener-discovery-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Listener management endpoints.
  name: Envoy Proxy Listeners API
  slug: envoy-proxy-listeners-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Logging level management endpoints.
  name: Envoy Proxy Logging API
  slug: envoy-proxy-logging-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: CPU and heap profiling endpoints.
  name: Envoy Proxy Profiling API
  slug: envoy-proxy-profiling-api
- baseURL: http://localhost:18000
  baseurl_source: spec
  description: Route Discovery Service (RDS) endpoints for dynamically discovering route configurations.
  name: Envoy Proxy Route Discovery API
  slug: envoy-proxy-route-discovery-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Runtime configuration management endpoints.
  name: Envoy Proxy Runtime API
  slug: envoy-proxy-runtime-api
- baseURL: http://localhost:18000
  baseurl_source: spec
  description: Runtime Discovery Service (RTDS) endpoints for dynamically discovering runtime configuration layers.
  name: Envoy Proxy Runtime Discovery API
  slug: envoy-proxy-runtime-discovery-api
- baseURL: http://localhost:18000
  baseurl_source: spec
  description: Secret Discovery Service (SDS) endpoints for dynamically discovering TLS certificates and keys.
  name: Envoy Proxy Secret Discovery API
  slug: envoy-proxy-secret-discovery-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Server information and lifecycle endpoints.
  name: Envoy Proxy Server API
  slug: envoy-proxy-server-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Statistics and metrics endpoints.
  name: Envoy Proxy Statistics API
  slug: envoy-proxy-statistics-api
- description: 'The xDS (x Discovery Service) APIs provide dynamic configuration for Envoy proxies via a management server, including LDS, RDS, CDS, EDS, SDS, and ADS. xDS APIs are served over gRPC or REST and allow '
  name: Envoy Proxy xDS APIs
  slug: envoy-proxy-xds-api
- description: The Envoy API v3 is the current stable protobuf-based configuration and extension API for Envoy proxy. It defines the configuration types for all Envoy subsystems including listeners, clusters, routes
  name: Envoy Proxy API V3
  slug: envoy-proxy-api-v3
- description: Envoy Gateway manages Envoy Proxy as a standalone or Kubernetes-based application gateway, implementing and extending the Kubernetes Gateway API. It provides Gateway API extensions including BackendTr
  name: Envoy Proxy Gateway API
  slug: envoy-proxy-gateway-api
- baseURL_template: https://{gateway-host}
  baseurl_source: spec_template
  description: Chat completions endpoints compatible with the OpenAI Chat API. Routes requests to configured AI backends based on AIGatewayRoute rules.
  name: Envoy Proxy Chat Completions API
  slug: envoy-proxy-chat-completions-api
artifact_total: 60
collections:
- collection_type: open
  name: Envoy Proxy Admin API
  slug: open-envoy-proxy-admin-api
- collection_type: open
  name: Envoy Proxy Admin Certificates API
  slug: open-envoy-proxy-certificates-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Cluster Discovery API
  slug: open-envoy-proxy-cluster-discovery-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Clusters API
  slug: open-envoy-proxy-clusters-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Configuration API
  slug: open-envoy-proxy-configuration-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Debugging API
  slug: open-envoy-proxy-debugging-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Endpoint Discovery API
  slug: open-envoy-proxy-endpoint-discovery-api
- collection_type: open
  name: Envoy Proxy Admin Certificates General API
  slug: open-envoy-proxy-general-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Health API
  slug: open-envoy-proxy-health-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Listener Discovery API
  slug: open-envoy-proxy-listener-discovery-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Listeners API
  slug: open-envoy-proxy-listeners-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Logging API
  slug: open-envoy-proxy-logging-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Profiling API
  slug: open-envoy-proxy-profiling-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Route Discovery API
  slug: open-envoy-proxy-route-discovery-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Runtime API
  slug: open-envoy-proxy-runtime-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Runtime Discovery API
  slug: open-envoy-proxy-runtime-discovery-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Secret Discovery API
  slug: open-envoy-proxy-secret-discovery-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Server API
  slug: open-envoy-proxy-server-api
- collection_type: open
  name: Envoy Proxy Admin Certificates Statistics API
  slug: open-envoy-proxy-statistics-api
- collection_type: open
  name: Envoy Proxy xDS Discovery API
  slug: open-envoy-proxy-xds-discovery-api
common:
- group: commercial
  href: https://artifacts.apis.io/envoy-proxy/plans/envoy-proxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envoy-proxy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/envoy-proxy/rate-limits/envoy-proxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/envoy-proxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/envoy-proxy/finops/envoy-proxy-finops.yml
  title: ''
  type: FinOps
  url: finops/envoy-proxy-finops.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/envoyproxy/envoy/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/envoyproxy/envoy/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/envoyproxy/envoy/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/envoy-proxy/agentic-access/envoy-proxy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/envoy-proxy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/envoy-proxy/security/envoy-proxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envoy-proxy-domain-security.yml
- group: company
  title: Website | Envoy Proxy
  type: Website
  url: https://www.envoyproxy.io/
- group: docs
  title: Documentation | Envoy Proxy
  type: Documentation
  url: https://www.envoyproxy.io/docs/envoy/latest/
- group: start
  title: Getting Started | Envoy Proxy
  type: GettingStarted
  url: https://www.envoyproxy.io/docs/envoy/latest/start/start
- group: company
  title: Blog | Envoy Proxy
  type: Blog
  url: https://blog.envoyproxy.io/
- group: operate
  title: Change Log | Envoy Proxy
  type: ChangeLog
  url: https://github.com/envoyproxy/envoy/releases
- group: build
  title: GitHub Organization | Envoy Proxy
  type: GitHubOrganization
  url: https://github.com/envoyproxy
- group: build
  title: GitHub Repository | Envoy Proxy
  type: GitHubRepository
  url: https://github.com/envoyproxy/envoy
- group: operate
  title: Community | Envoy Proxy
  type: Community
  url: https://www.envoyproxy.io/community
- group: auth
  title: Security Policy | Envoy Proxy
  type: Security
  url: https://github.com/envoyproxy/envoy/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/envoy-proxy/json-ld/envoy-proxy-context.jsonld
  title: JSON-LD Context | Envoy Proxy
  type: JSONLD
  url: json-ld/envoy-proxy-context.jsonld
- group: docs
  href: https://artifacts.apis.io/envoy-proxy/json-schema/envoy-proxy-cluster.json
  title: Cluster JSON Schema
  type: JSONSchema
  url: json-schema/envoy-proxy-cluster.json
- group: docs
  href: https://artifacts.apis.io/envoy-proxy/json-schema/envoy-proxy-listener.json
  title: Listener JSON Schema
  type: JSONSchema
  url: json-schema/envoy-proxy-listener.json
- group: docs
  href: https://artifacts.apis.io/envoy-proxy/json-schema/envoy-proxy-route.json
  title: Route Configuration JSON Schema
  type: JSONSchema
  url: json-schema/envoy-proxy-route.json
- group: docs
  href: https://artifacts.apis.io/envoy-proxy/json-schema/envoy-proxy-endpoint.json
  title: Endpoint JSON Schema
  type: JSONSchema
  url: json-schema/envoy-proxy-endpoint.json
- group: operate
  title: Issue Tracker | Envoy Proxy
  type: Issue Tracker
  url: https://github.com/envoyproxy/envoy/issues
- group: operate
  title: Slack Community | Envoy Proxy
  type: Community
  url: https://envoyslack.cncf.io/
- group: operate
  title: CNCF Project | Envoy Proxy
  type: Community
  url: https://www.cncf.io/projects/envoy/
- group: docs
  title: v3 API Reference | Envoy Proxy
  type: Reference
  url: https://www.envoyproxy.io/docs/envoy/latest/api-v3/api
- group: commercial
  href: https://artifacts.apis.io/envoy-proxy/terms/envoy-proxy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/envoy-proxy-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/envoy-proxy/data-license/envoy-proxy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/envoy-proxy-data-license.yml
created: '2026-01-02'
description: Envoy Proxy is an open-source edge and service proxy that is designed for cloud-native applications. It acts as a gateway for all incoming and outgoing traffic within a microservices architecture, providing functionalities such as load balancing, service discovery, encryption, authentication, and observability. Envoy Proxy is known for its high performance and low latency, making it a popular choice for companies seeking to optimize their network traffic and improve overall system efficiency.
finops:
- has_sources: true
  method: generated
  name: Envoy Proxy Finops
  primary_unit: ''
  service_category: Networking / API Gateway
  slug: envoy-proxy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/envoy-proxy.png
json_schemas:
- name: Envoy Proxy Cluster
  property_count: 10
  slug: envoy-proxy-cluster
- name: Envoy Proxy Endpoint
  property_count: 4
  slug: envoy-proxy-endpoint
- name: Envoy Proxy Listener
  property_count: 8
  slug: envoy-proxy-listener
- name: Envoy Proxy Route Configuration
  property_count: 4
  slug: envoy-proxy-route
jsonld:
- class_count: 4
  name: Envoy Proxy Context
  property_count: 10
  slug: envoy-proxy-context
layout: provider
modified: '2026-05-19'
name: Envoy Proxy
nav: Providers
network: true
overview: 'Envoy Proxy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Certificates API, Cluster Discovery API, Clusters API, and 26 more. Tagged areas include Gateways, Proxies, Cloud-Native, Load Balancing, and Proxy.


  The Envoy Proxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Envoy Proxy''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 24 more developer resources.'
plans:
- name: Envoy Proxy Plans Pricing
  plan_count: 1
  slug: envoy-proxy-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Envoy Proxy Rate Limits
  slug: envoy-proxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Envoy Proxy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: envoy-proxy-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 6.67
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 52.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 19
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/envoy-proxy/envoy-proxy-2026-06-20T180741.png
security:
- kind: domain-security
  name: Envoy Proxy Domain Security
  slug: envoy-proxy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: envoy-proxy
tags:
- Gateways
- Proxies
- Cloud-Native
- Load Balancing
- Proxy
- Service Mesh
website: https://www.envoyproxy.io/
---
