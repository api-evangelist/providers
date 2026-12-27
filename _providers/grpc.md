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
    error_semantics: false
    event_surface_described: verified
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
    oss_license_coverage: full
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
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The gRPC core framework defines the RPC protocol, service definition format using Protocol Buffers, and the fundamental call lifecycle including unary, server-streaming, client-streaming, and bidirect
  name: gRPC Core Framework
  slug: grpc-core
- description: JSON Schema for Protocol Buffers service definition format (.proto files). Describes the structure of gRPC service declarations, RPC methods, message types, enums, oneofs, maps, and file-level options
  name: Protocol Buffers Service Definition Schema
  slug: protobuf-service-definition
- description: The gRPC Health Checking Protocol defines a standard service that gRPC servers implement to expose health status information to clients and load balancers. Servers implement the Health service proto t
  name: gRPC Health Checking Service
  slug: grpc-health-checking
- description: The gRPC Server Reflection Protocol allows gRPC servers to declare the protobuf-defined APIs they export over a standardized RPC service, including all types referenced by request and response message
  name: gRPC Server Reflection
  slug: grpc-server-reflection
- baseURL: https://localhost:8080
  baseurl_source: spec
  description: Channelz service for runtime introspection of gRPC channels, subchannels, servers, and sockets.
  name: gRPC Channelz API
  slug: grpc-channelz-api
- baseURL: https://localhost:8080
  baseurl_source: spec
  description: gRPC Health Checking Protocol endpoints for monitoring service availability and readiness.
  name: gRPC Health Checking API
  slug: grpc-health-checking-api
- baseURL: https://localhost:8080
  baseurl_source: spec
  description: Server Reflection service for runtime discovery of available gRPC services and their definitions.
  name: gRPC Reflection API
  slug: grpc-reflection-api
artifact_total: 15
collections:
- collection_type: open
  name: gRPC-Web Proxy Channelz API
  slug: open-grpc-channelz-api
- collection_type: open
  name: gRPC-Web Proxy Health Checking API
  slug: open-grpc-health-checking-api
- collection_type: open
  name: gRPC-Web Proxy Reflection API
  slug: open-grpc-reflection-api
common:
- group: commercial
  href: https://artifacts.apis.io/grpc/plans/grpc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grpc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grpc/rate-limits/grpc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grpc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grpc/finops/grpc-finops.yml
  title: ''
  type: FinOps
  url: finops/grpc-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/grpc/grpc/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/grpc/grpc/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/grpc/grpc/blob/master/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/grpc/grpc/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/grpc/grpc/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/grpc/security/grpc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grpc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grpc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://grpc.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://grpc.io/docs/languages/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grpc
- group: company
  title: ''
  type: Blog
  url: https://grpc.io/blog/
- group: operate
  title: ''
  type: Community
  url: https://grpc.io/community/
- group: operate
  title: ''
  type: FAQ
  url: https://grpc.io/docs/what-is-grpc/faq/
- group: build
  title: ''
  type: SDKs
  url: https://grpc.io/docs/languages/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/grpc/grpc/releases
- group: docs
  href: https://artifacts.apis.io/grpc/json-schema.yml
  title: ''
  type: JSONSchema
  url: json-schema.yml
- group: docs
  href: https://artifacts.apis.io/grpc/service-config-schema.json
  title: ''
  type: JSONSchema
  url: service-config-schema.json
- group: docs
  href: https://artifacts.apis.io/grpc/asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi.yml
- group: design
  href: https://artifacts.apis.io/grpc/context.jsonld
  title: ''
  type: JSONLD
  url: context.jsonld
- group: commercial
  href: https://artifacts.apis.io/grpc/data-license/grpc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grpc-data-license.yml
created: '2025'
description: gRPC is a high-performance, open-source universal RPC framework that uses HTTP/2 for transport, Protocol Buffers as the interface description language, and provides features such as authentication, bidirectional streaming and flow control, blocking or nonblocking bindings, and cancellation and timeouts. Originally developed at Google, it is now a CNCF project.
finops:
- has_sources: false
  method: generated
  name: gRPC Finops
  primary_unit: request
  service_category: API
  slug: grpc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grpc.png
layout: provider
modified: '2026-04-28'
name: gRPC
nav: Providers
network: true
overview: 'gRPC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health Checking Service, Server Reflection, Channelz API, and 4 more. Tagged areas include CNCF, HTTP/2, Microservices, Protocol Buffers, and RPC.


  The gRPC catalog on APIs.io includes 1 Spectral governance ruleset.


  gRPC''s developer surface includes documentation, getting-started guide, engineering blog, FAQ, changelog, and 18 more developer resources.'
plans:
- name: gRPC Plans Pricing
  plan_count: 3
  slug: grpc-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: gRPC Rate Limits
  slug: grpc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: gRPC — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: grpc-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: base
      contribution: 5.89
      facet: open_source
      score: 95.8
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 51.8
    developer_ergonomics: 53.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 95.8
  previous_composite: 42.3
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
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grpc/grpc-2026-06-20T182421.png
security:
- kind: domain-security
  name: gRPC Domain Security
  slug: grpc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grpc
tags:
- CNCF
- HTTP/2
- Microservices
- Protocol Buffers
- RPC
website: https://grpc.io/
---
