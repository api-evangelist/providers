---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Google Cloud Service Mesh Agentic Access
  operation_count: 123
  slug: google-cloud-service-mesh-agentic-access
  summary_line: 123 operations · 70 acting
api_count: 4
apis:
- description: The Network Security API manages security policies for Cloud Service Mesh, including authorization policies, client TLS policies, and server TLS policies. It provides REST endpoints for creating and m
  name: Google Cloud Network Security API
  slug: network-security-api
- description: Cloud Service Mesh uses the open-source xDS v3 control plane API to distribute configuration to Envoy sidecar proxies and proxyless gRPC clients. Configurations defined via the Network Services and Ne
  name: Google Cloud Service Mesh xDS Control Plane API
  slug: xds-control-plane-api
- baseURL: https://networkservices.googleapis.com
  baseurl_source: declared
  description: The Cloud Service Mesh Networkservices Projects API from Google Cloud Service Mesh — 60 operation(s) for cloud service mesh networkservices projects.
  name: Google Cloud Service Mesh Cloud Service Mesh Networkservices Projects API
  slug: google-cloud-service-mesh-networkservices-projects-api
- baseURL: https://trafficdirector.googleapis.com
  baseurl_source: declared
  description: The Cloud Service Mesh Trafficdirector Discovery API from Google Cloud Service Mesh — 1 operation(s) for cloud service mesh trafficdirector discovery.
  name: Google Cloud Service Mesh Cloud Service Mesh Trafficdirector Discovery API
  slug: google-cloud-service-mesh-trafficdirector-discovery-api
artifact_total: 34
collections:
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies API
  slug: open-google-cloud-service-mesh-endpointpolicies-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies Gateways API
  slug: open-google-cloud-service-mesh-gateways-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies Google Cloud Network Services API (Service Mesh) API
  slug: open-google-cloud-service-mesh-google-cloud-network-services-api-service-mesh-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies GrpcRoutes API
  slug: open-google-cloud-service-mesh-grpcroutes-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies HttpRoutes API
  slug: open-google-cloud-service-mesh-httproutes-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies Locations API
  slug: open-google-cloud-service-mesh-locations-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies Meshes API
  slug: open-google-cloud-service-mesh-meshes-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies Operations API
  slug: open-google-cloud-service-mesh-operations-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies ServiceLbPolicies API
  slug: open-google-cloud-service-mesh-servicelbpolicies-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies TcpRoutes API
  slug: open-google-cloud-service-mesh-tcproutes-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh) EndpointPolicies TlsRoutes API
  slug: open-google-cloud-service-mesh-tlsroutes-api
- collection_type: open
  name: Google Cloud Network Services API (Service Mesh)
  slug: open-google-cloud-service-mesh
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/rules/google-cloud-service-mesh-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-service-mesh-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/json-ld/google-cloud-service-mesh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-service-mesh-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/vocabulary/google-cloud-service-mesh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-service-mesh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/data-model/google-cloud-service-mesh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-service-mesh-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-service-mesh/changelog/google-cloud-service-mesh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-service-mesh-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/lifecycle/google-cloud-service-mesh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-service-mesh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/errors/google-cloud-service-mesh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-service-mesh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-service-mesh/conformance/google-cloud-service-mesh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-service-mesh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-service-mesh/llms/google-cloud-service-mesh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-service-mesh-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-service-mesh/well-known/google-cloud-service-mesh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-service-mesh-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-service-mesh/hosts/google-cloud-service-mesh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-service-mesh-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-service-mesh/packages/google-cloud-service-mesh-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-service-mesh-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-service-mesh/packages/google-cloud-service-mesh-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-service-mesh-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794450222500849
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/service-mesh/docs
- group: commercial
  href: https://artifacts.apis.io/google-cloud-service-mesh/plans/google-cloud-service-mesh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-service-mesh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-service-mesh/rate-limits/google-cloud-service-mesh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-service-mesh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-service-mesh/finops/google-cloud-service-mesh-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-service-mesh-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-service-mesh/capabilities/google-cloud-service-mesh-capability-edges.yml
  title: Google Cloud Service Mesh Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-service-mesh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-service-mesh/agentic-access/google-cloud-service-mesh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-service-mesh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-service-mesh/security/google-cloud-service-mesh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-service-mesh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-service-mesh/security/google-cloud-service-mesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-service-mesh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-service-mesh/authentication/google-cloud-service-mesh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-service-mesh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-service-mesh/scopes/google-cloud-service-mesh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-service-mesh-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/service-mesh
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/service-mesh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/service-mesh/docs/onboarding/provision-control-plane
- group: docs
  title: ''
  type: Reference
  url: https://cloud.google.com/service-mesh/docs/reference/network-services/rest
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/service-mesh/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/service-mesh/docs/release-notes
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/service-mesh/docs/getting-support
- group: auth
  title: ''
  type: Security
  url: https://cloud.google.com/service-mesh/docs/security-bulletins
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/service-mesh-release-notes.xml
created: '2026-03-16'
description: Google Cloud Service Mesh is Google's managed service mesh solution for GKE and supported GKE Enterprise environments, enabling secure, observable, and reliable communication between microservices. It provides a managed Istio control plane, Google Cloud-native service routing APIs, mTLS security, and built-in telemetry for distributed applications.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Service Mesh Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-service-mesh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-service-mesh.png
json_schemas:
- name: AuthzExtension
  property_count: 14
  slug: google-cloud-service-mesh-authz-extension
- name: ClientStatusRequest
  property_count: 3
  slug: google-cloud-service-mesh-client-status-request
- name: ClientStatusResponse
  property_count: 1
  slug: google-cloud-service-mesh-client-status-response
- name: Gateway
  property_count: 20
  slug: google-cloud-service-mesh-gateway
- name: LbTrafficExtension
  property_count: 9
  slug: google-cloud-service-mesh-lb-traffic-extension
- name: Policy
  property_count: 4
  slug: google-cloud-service-mesh-policy
- name: WasmPlugin
  property_count: 11
  slug: google-cloud-service-mesh-wasm-plugin
- name: WasmPluginVersion
  property_count: 10
  slug: google-cloud-service-mesh-wasm-plugin-version
jsonld:
- class_count: 120
  name: Google Cloud Service Mesh Context
  property_count: 246
  slug: google-cloud-service-mesh-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Service Mesh
nav: Providers
network: true
overview: 'Google Cloud Service Mesh is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Cloud Service Mesh Networkservices Projects API, Cloud Service Mesh Trafficdirector Discovery API, and 2 more. Tagged areas include Google Cloud, Istio, Kubernetes, Microservices, and Service Mesh.


  The Google Cloud Service Mesh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Google Cloud Service Mesh''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, support, and 31 more developer resources.'
plans:
- name: Google Cloud Service Mesh Plans Pricing
  plan_count: 1
  slug: google-cloud-service-mesh-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Google Cloud Service Mesh Rate Limits
  slug: google-cloud-service-mesh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud Service Mesh API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 11
  slug: google-cloud-service-mesh-rules
scopes:
- name: Google Cloud Service Mesh Scopes
  scope_count: 1
  slug: google-cloud-service-mesh-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.37
  coverage:
    artifact_dirs: 33
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 61.9
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-service-mesh/google-cloud-service-mesh-2026-06-20T182137.png
security:
- kind: authentication
  name: Google Cloud Service Mesh Authentication
  slug: google-cloud-service-mesh-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Service Mesh Domain Security
  slug: google-cloud-service-mesh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Service Mesh Vulnerability Disclosure
  slug: google-cloud-service-mesh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-service-mesh
tags:
- Google Cloud
- Istio
- Kubernetes
- Microservices
- Service Mesh
website: https://cloud.google.com/service-mesh
---
