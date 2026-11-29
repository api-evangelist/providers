---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: Envoy Agentic Access
  operation_count: 23
  slug: envoy-agentic-access
  summary_line: 23 operations · 9 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: 'The xDS (x Discovery Service) APIs provide dynamic configuration for Envoy proxies via a management server, including LDS, RDS, CDS, EDS, SDS, and ADS. xDS APIs are served over gRPC or REST and allow '
  name: Envoy xDS APIs
  slug: envoy-xds-api
- description: The Envoy API v3 is the current stable protobuf-based configuration and extension API for Envoy proxy. It defines the configuration types for all Envoy subsystems including listeners, clusters, routes
  name: Envoy API V3
  slug: envoy-api-v3
- description: Envoy Gateway manages Envoy Proxy as a standalone or Kubernetes-based application gateway, implementing and extending the Kubernetes Gateway API. It provides Gateway API extensions including BackendTr
  name: Envoy Gateway API
  slug: envoy-gateway-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: TLS certificate inspection endpoints
  name: Envoy Certificates API
  slug: envoy-certificates-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Upstream cluster inspection and status endpoints
  name: Envoy Clusters API
  slug: envoy-clusters-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Configuration dump and inspection endpoints
  name: Envoy Configuration API
  slug: envoy-configuration-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Health check management endpoints
  name: Envoy Health API
  slug: envoy-health-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Listener inspection and drain endpoints
  name: Envoy Listeners API
  slug: envoy-listeners-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Log level management endpoints
  name: Envoy Logging API
  slug: envoy-logging-api
- baseURL_template: https://{gateway-host}
  baseurl_source: spec_template
  description: Model listing endpoints for discovering available AI models configured in the gateway routes.
  name: Envoy Models API
  slug: envoy-models-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Runtime settings management endpoints
  name: Envoy Runtime API
  slug: envoy-runtime-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Server management, lifecycle, and information endpoints
  name: Envoy Server API
  slug: envoy-server-api
- baseURL: http://localhost:9901
  baseurl_source: spec
  description: Statistics, metrics, and Prometheus endpoints
  name: Envoy Statistics API
  slug: envoy-statistics-api
- baseURL_template: https://{gateway-host}
  baseurl_source: spec_template
  description: Legacy text completions endpoints compatible with the OpenAI completions API.
  name: Envoy Text Completions API
  slug: envoy-text-completions-api
- baseURL_template: https://{gateway-host}
  baseurl_source: spec_template
  description: Chat completions endpoints compatible with the OpenAI Chat API. Routes requests to configured AI backends based on AIGatewayRoute rules.
  name: Envoy Chat Completions API
  slug: envoy-chat-completions-api
artifact_total: 41
collections:
- collection_type: open
  name: Envoy Admin API
  slug: open-envoy-admin-api
- collection_type: open
  name: Envoy AI Gateway API
  slug: open-envoy-ai-gateway
- collection_type: open
  name: Envoy Admin Certificates API
  slug: open-envoy-certificates-api
- collection_type: open
  name: Envoy Admin Certificates Chat API
  slug: open-envoy-chat-api
- collection_type: open
  name: Envoy Admin Certificates Clusters API
  slug: open-envoy-clusters-api
- collection_type: open
  name: Envoy Admin Certificates Configuration API
  slug: open-envoy-configuration-api
- collection_type: open
  name: Envoy Admin Certificates Health API
  slug: open-envoy-health-api
- collection_type: open
  name: Envoy Admin Certificates Listeners API
  slug: open-envoy-listeners-api
- collection_type: open
  name: Envoy Admin Certificates Logging API
  slug: open-envoy-logging-api
- collection_type: open
  name: Envoy Admin Certificates Models API
  slug: open-envoy-models-api
- collection_type: open
  name: Envoy Admin Certificates Runtime API
  slug: open-envoy-runtime-api
- collection_type: open
  name: Envoy Admin Certificates Server API
  slug: open-envoy-server-api
- collection_type: open
  name: Envoy Admin Certificates Statistics API
  slug: open-envoy-statistics-api
- collection_type: open
  name: Envoy Admin Certificates Text Completions API
  slug: open-envoy-text-completions-api
common:
- group: other
  href: https://artifacts.apis.io/envoy/capabilities/envoy-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/envoy-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/envoy/plans/envoy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envoy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/envoy/rate-limits/envoy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/envoy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/envoy/finops/envoy-finops.yml
  title: ''
  type: FinOps
  url: finops/envoy-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/envoyproxy/envoy/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/envoyproxy/envoy/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/envoyproxy/envoy/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/envoyproxy/envoy/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/envoyproxy/envoy/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/envoy/agentic-access/envoy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/envoy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/envoy/security/envoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envoy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/envoy/authentication/envoy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/envoy-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/envoy-inc
- group: company
  title: ''
  type: Website
  url: https://www.envoyproxy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.envoyproxy.io/docs/envoy/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.envoyproxy.io/docs/envoy/latest/start/start
- group: company
  title: ''
  type: Blog
  url: https://blog.envoyproxy.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/envoyproxy/envoy/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/envoyproxy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/envoyproxy/envoy
- group: operate
  title: ''
  type: Community
  url: https://www.envoyproxy.io/community
- group: docs
  href: https://artifacts.apis.io/envoy/json-schema/envoy-bootstrap.json
  title: ''
  type: JSONSchema
  url: json-schema/envoy-bootstrap.json
- group: docs
  href: https://artifacts.apis.io/envoy/json-schema/envoy-cluster.json
  title: ''
  type: JSONSchema
  url: json-schema/envoy-cluster.json
- group: docs
  href: https://artifacts.apis.io/envoy/json-schema/envoy-listener.json
  title: ''
  type: JSONSchema
  url: json-schema/envoy-listener.json
- group: docs
  href: https://artifacts.apis.io/envoy/json-schema/envoy-route-configuration.json
  title: ''
  type: JSONSchema
  url: json-schema/envoy-route-configuration.json
- group: design
  href: https://artifacts.apis.io/envoy/json-ld/envoy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/envoy-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/envoy/terms/envoy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/envoy-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/envoy/data-license/envoy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/envoy-data-license.yml
created: '2025-01-01'
description: Envoy is a high-performance, open-source edge and service proxy designed for cloud-native applications and microservice architectures. It provides advanced load balancing, observability, and traffic management features, and serves as the data plane for many service mesh implementations including Istio.
finops:
- has_sources: true
  method: generated
  name: Envoy Finops
  primary_unit: ''
  service_category: Open-Source Networking / Service Mesh
  slug: envoy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/envoy.png
json_schemas:
- name: Envoy Bootstrap Configuration
  property_count: 10
  slug: envoy-bootstrap
- name: Envoy Cluster
  property_count: 17
  slug: envoy-cluster
- name: Envoy Listener
  property_count: 14
  slug: envoy-listener
- name: Envoy Route Configuration
  property_count: 10
  slug: envoy-route-configuration
jsonld:
- class_count: 0
  name: Envoy Context
  property_count: 10
  slug: envoy-context
layout: provider
modified: '2026-05-19'
name: Envoy
nav: Providers
network: true
overview: 'Envoy publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Certificates API, Clusters API, Configuration API, and 12 more. Tagged areas include Envoy, Cloud-Native, Load Balancing, Proxy, and Service Mesh.


  The Envoy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Envoy''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, and 23 more developer resources.'
plans:
- name: Envoy Plans Pricing
  plan_count: 2
  slug: envoy-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Envoy Rate Limits
  slug: envoy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Envoy — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: envoy-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: base
      contribution: 6.13
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.3
    catalog_earned_first_party: 0.0
    catalog_gap: 54.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 61.1
    developer_ergonomics: 46.4
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/envoy/envoy-2026-06-20T180740.png
security:
- kind: authentication
  name: Envoy Authentication
  slug: envoy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Envoy Domain Security
  slug: envoy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: envoy
tags:
- Envoy
- Cloud-Native
- Load Balancing
- Proxy
- Service Mesh
website: https://www.envoyproxy.io/
---
