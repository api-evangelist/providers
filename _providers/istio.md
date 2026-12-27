---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    pagination_ratio: paginated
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Istio Agentic Access
  operation_count: 60
  slug: istio-agentic-access
  summary_line: 60 operations · 36 acting
api_count: 3
apis:
- baseURL_template: https://{cluster}/apis/extensions.istio.io/v1alpha1
  baseurl_source: spec_template
  description: The Istio Telemetry API (telemetry.istio.io) provides configuration resources for managing observability within an Istio service mesh. The Telemetry resource enables flexible configuration of metrics,
  name: Istio Telemetry API
  slug: telemetry-api
- description: The Istio Mesh Config API (istio.mesh.v1alpha1) provides global configuration for the Istio service mesh control plane and data plane proxy behavior. It includes MeshConfig for mesh-wide settings such
  name: Istio Mesh Config API
  slug: mesh-config-api
- description: The Istio Operator API (istio.operator.v1alpha1) defines the IstioOperator custom resource used to install, configure, and upgrade Istio on Kubernetes clusters. It provides a declarative interface for
  name: Istio Operator API
  slug: operator-api
- baseURL_template: https://{cluster}/apis/security.istio.io/v1
  baseurl_source: spec_template
  description: Fine-grained access control policies for workloads
  name: Istio AuthorizationPolicy API
  slug: istio-authorizationpolicy-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: Policies applied to traffic after routing (load balancing, connection pool, outlier detection)
  name: Istio DestinationRule API
  slug: istio-destinationrule-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: Load balancer configuration at the edge of the mesh
  name: Istio Gateway API
  slug: istio-gateway-api
- baseURL_template: https://{cluster}/apis/security.istio.io/v1
  baseurl_source: spec_template
  description: Mutual TLS configuration for peer-to-peer communication
  name: Istio PeerAuthentication API
  slug: istio-peerauthentication-api
- baseURL_template: https://{cluster}/apis/security.istio.io/v1
  baseurl_source: spec_template
  description: JWT-based request authentication policies
  name: Istio RequestAuthentication API
  slug: istio-requestauthentication-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: External service entries added to the mesh service registry
  name: Istio ServiceEntry API
  slug: istio-serviceentry-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: Sidecar proxy configuration for inbound and outbound traffic
  name: Istio Sidecar API
  slug: istio-sidecar-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: HTTP/TCP routing rules for traffic management
  name: Istio VirtualService API
  slug: istio-virtualservice-api
- baseURL_template: https://{cluster}/apis/extensions.istio.io/v1alpha1
  baseurl_source: spec_template
  description: WebAssembly plugin configuration for Envoy proxy extensions
  name: Istio WasmPlugin API
  slug: istio-wasmplugin-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: Non-Kubernetes workload (VM/bare metal) endpoint properties
  name: Istio WorkloadEntry API
  slug: istio-workloadentry-api
- baseURL_template: https://{cluster}/apis/networking.istio.io/v1
  baseurl_source: spec_template
  description: Collection of workload instances sharing common properties
  name: Istio WorkloadGroup API
  slug: istio-workloadgroup-api
artifact_total: 48
collections:
- collection_type: open
  name: Istio Extensions AuthorizationPolicy API
  slug: open-istio-authorizationpolicy-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy DestinationRule API
  slug: open-istio-destinationrule-api
- collection_type: open
  name: Istio Extensions API
  slug: open-istio-extensions-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy Gateway API
  slug: open-istio-gateway-api
- collection_type: open
  name: Istio Networking API
  slug: open-istio-networking-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy PeerAuthentication API
  slug: open-istio-peerauthentication-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy RequestAuthentication API
  slug: open-istio-requestauthentication-api
- collection_type: open
  name: Istio Security API
  slug: open-istio-security-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy ServiceEntry API
  slug: open-istio-serviceentry-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy Sidecar API
  slug: open-istio-sidecar-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy Telemetry API
  slug: open-istio-telemetry-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy VirtualService API
  slug: open-istio-virtualservice-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy WasmPlugin API
  slug: open-istio-wasmplugin-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy WorkloadEntry API
  slug: open-istio-workloadentry-api
- collection_type: open
  name: Istio Extensions AuthorizationPolicy WorkloadGroup API
  slug: open-istio-workloadgroup-api
common:
- group: commercial
  href: https://artifacts.apis.io/istio/plans/istio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/istio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/istio/rate-limits/istio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/istio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/istio/finops/istio-finops.yml
  title: ''
  type: FinOps
  url: finops/istio-finops.yml
- group: other
  href: https://artifacts.apis.io/istio/capabilities/istio-capability-edges.yml
  title: Istio Business Capability Map
  type: CapabilityMap
  url: capabilities/istio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/istio/agentic-access/istio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/istio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/istio/security/istio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/istio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/istio/authentication/istio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/istio-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/istio
- group: design
  href: https://artifacts.apis.io/istio/json-ld/istio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/istio-context.jsonld
- group: docs
  href: https://artifacts.apis.io/istio/json-schema/virtual-service.json
  title: ''
  type: JSONSchema
  url: json-schema/virtual-service.json
- group: docs
  href: https://artifacts.apis.io/istio/json-schema/destination-rule.json
  title: ''
  type: JSONSchema
  url: json-schema/destination-rule.json
- group: docs
  href: https://artifacts.apis.io/istio/json-schema/gateway.json
  title: ''
  type: JSONSchema
  url: json-schema/gateway.json
- group: company
  title: Istio
  type: Website
  url: https://istio.io/
- group: company
  title: Istio / Blog
  type: Blog
  url: https://istio.io/latest/blog/
- group: company
  title: Istio / News
  type: News
  url: https://istio.io/latest/news/
- group: docs
  title: Istio / Documentation
  type: Documentation
  url: https://istio.io/latest/docs/
- group: build
  title: Istio / Integrations
  type: Integrations
  url: https://istio.io/latest/docs/ops/integrations/
- group: other
  title: Istio / Glossary
  type: Glossary
  url: https://istio.io/latest/docs/reference/glossary/
- group: build
  title: Istio / GitHub
  type: GitHub
  url: https://github.com/istio/istio
- group: build
  title: Istio / API Repository
  type: GitHub
  url: https://github.com/istio/api
- group: start
  title: ''
  type: GettingStarted
  url: https://istio.io/latest/docs/setup/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/istio
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/istio/istio/releases
- group: operate
  title: ''
  type: Community
  url: https://istio.io/latest/get-involved/
- group: operate
  title: ''
  type: Support
  url: https://discuss.istio.io/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/istio
- group: auth
  title: ''
  type: Security
  url: https://istio.io/latest/docs/releases/security-vulnerabilities/
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/istio/istio/issues
created: '2025-06-05'
description: Istio is an open-source service mesh platform that provides a comprehensive solution for managing, securing, and monitoring microservices in a distributed system. It acts as a middle layer between services, handling communication, routing, and load balancing, as well as providing visibility into the traffic flowing between services. Istio also offers advanced security features such as access control, authentication, and encryption to ensure that communication between services is secure.
finops:
- has_sources: true
  method: generated
  name: Istio Finops
  primary_unit: ''
  service_category: Service Mesh / Networking
  slug: istio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/istio.png
json_schemas:
- name: Istio AuthorizationPolicy
  property_count: 5
  slug: authorization-policy
- name: Istio DestinationRule
  property_count: 5
  slug: destination-rule
- name: Istio Gateway
  property_count: 2
  slug: gateway
- name: Istio PeerAuthentication
  property_count: 3
  slug: peer-authentication
- name: Istio RequestAuthentication
  property_count: 3
  slug: request-authentication
- name: Istio ServiceEntry
  property_count: 9
  slug: service-entry
- name: Istio Sidecar
  property_count: 5
  slug: sidecar
- name: Istio Telemetry
  property_count: 5
  slug: telemetry
- name: Istio VirtualService
  property_count: 6
  slug: virtual-service
- name: Istio WasmPlugin
  property_count: 14
  slug: wasm-plugin
- name: Istio WorkloadEntry
  property_count: 4
  slug: workload-entry
jsonld:
- class_count: 0
  name: Istio Context
  property_count: 10
  slug: istio-context
layout: provider
modified: '2026-05-19'
name: Istio
nav: Providers
network: true
overview: 'Istio publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Telemetry API, AuthorizationPolicy API, DestinationRule API, and 11 more. Tagged areas include Istio, CNCF, Kubernetes, Microservices, and Open Source.


  The Istio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Istio''s developer surface includes authentication, engineering blog, product news, documentation, GitHub presence, getting-started guide, changelog, and 21 more developer resources.'
plans:
- name: Istio Plans Pricing
  plan_count: 1
  slug: istio-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Istio Rate Limits
  slug: istio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Istio — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: istio-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.36
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.3
    catalog_earned_first_party: 0.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 65.6
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 33.3
  previous_composite: 36.4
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
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/istio/istio-2026-06-20T183628.png
security:
- kind: authentication
  name: Istio Authentication
  slug: istio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Istio Domain Security
  slug: istio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: istio
tags:
- Istio
- CNCF
- Kubernetes
- Microservices
- Open Source
- Service Mesh
- Cloud-Native
- Graduated
website: https://istio.io/
---
