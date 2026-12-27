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
    openapi_examples: partial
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Contour Agentic Access
  operation_count: 23
  slug: contour-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 2
apis:
- description: 'Contour''s support for the standard Kubernetes Ingress v1 resource, enabling basic ingress use cases such as host-based and path-based routing to backend services. Contour watches Ingress v1 resources '
  name: Contour Kubernetes Ingress API
  slug: contour-kubernetes-ingress-api
- description: Kubernetes Custom Resource Definition for binding gRPC-based extension services to the Contour API. ExtensionService resources allow external components to implement Contour API features such as exter
  name: Contour ExtensionService API
  slug: contour-extensionservice-api
- description: Contour's ContourConfiguration Custom Resource Definition (v1alpha1) that provides cluster-scoped configuration of a Contour instance, including ingress settings, TLS defaults, timeouts, and feature g
  name: Contour Configuration API
  slug: contour-configuration-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Namespace-scoped resources that describe network infrastructure instances that route traffic. Each Gateway is associated with a GatewayClass and defines listeners for inbound traffic.
  name: Contour Gateway API
  slug: contour-gateway-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Cluster-scoped resources that define the controller responsible for managing Gateways of a particular class. GatewayClass is analogous to IngressClass in the legacy Ingress API.
  name: Contour GatewayClass API
  slug: contour-gatewayclass-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing Contour HTTPProxy custom resources in a Kubernetes cluster. HTTPProxy resources define ingress routing rules for HTTP and HTTPS traffic.
  name: Contour HTTPProxy API
  slug: contour-httpproxy-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Namespace-scoped resources that define HTTP routing rules, mapping HTTP/HTTPS requests to backend Kubernetes services based on host, path, headers, and other criteria.
  name: Contour HTTPRoute API
  slug: contour-httproute-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Operations for managing TLSCertificateDelegation resources that allow certificates in one namespace to be used by HTTPProxy resources in other namespaces.
  name: Contour TLSCertificateDelegation API
  slug: contour-tlscertificatedelegation-api
- baseURL_template: https://{kubernetes-api-server}
  baseurl_source: spec_template
  description: Namespace-scoped resources that define TLS routing rules for routing TLS connections based on SNI hostname to backend services.
  name: Contour TLSRoute API
  slug: contour-tlsroute-api
artifact_total: 70
collections:
- collection_type: open
  name: Contour Gateway API
  slug: open-contour-gateway-api
- collection_type: open
  name: Contour Gateway API
  slug: open-contour-gateway
- collection_type: open
  name: Contour Gateway GatewayClass API
  slug: open-contour-gatewayclass-api
- collection_type: open
  name: Contour Gateway HTTPProxy API
  slug: open-contour-httpproxy-api
- collection_type: open
  name: Contour HTTPProxy API
  slug: open-contour-httpproxy
- collection_type: open
  name: Contour Gateway HTTPRoute API
  slug: open-contour-httproute-api
- collection_type: open
  name: Contour Gateway TLSCertificateDelegation API
  slug: open-contour-tlscertificatedelegation-api
- collection_type: open
  name: Contour Gateway TLSRoute API
  slug: open-contour-tlsroute-api
common:
- group: commercial
  href: https://artifacts.apis.io/contour/plans/contour-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contour-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/contour/rate-limits/contour-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contour-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contour/finops/contour-finops.yml
  title: ''
  type: FinOps
  url: finops/contour-finops.yml
- group: other
  href: https://artifacts.apis.io/contour/capabilities/contour-capability-edges.yml
  title: Contour Business Capability Map
  type: CapabilityMap
  url: capabilities/contour-capability-edges.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/projectcontour/contour/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/projectcontour/contour/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/projectcontour/contour/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/projectcontour/contour/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/contour/agentic-access/contour-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contour-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contour/security/contour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contour-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectcontour.io/
- group: design
  href: https://artifacts.apis.io/contour/json-ld/contour-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contour-context.jsonld
- group: docs
  href: https://artifacts.apis.io/contour/json-schema/contour-httpproxy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/contour-httpproxy-schema.json
- group: design
  href: https://artifacts.apis.io/contour/vocabulary/contour-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contour-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/contour/rules/contour-httpproxy-rules.yml
  title: ''
  type: SpectralRules
  url: rules/contour-httpproxy-rules.yml
- group: design
  href: https://artifacts.apis.io/contour/rules/contour-gateway-rules.yml
  title: ''
  type: SpectralRules
  url: rules/contour-gateway-rules.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://projectcontour.io/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://projectcontour.io/docs/main/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectcontour
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/projectcontour/contour
- group: operate
  title: ''
  type: Support
  url: https://projectcontour.io/resources/support/
- group: operate
  title: ''
  type: Community
  url: https://projectcontour.io/community/
- group: other
  title: ''
  type: Resources
  url: https://projectcontour.io/resources/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/projectcontour/contour/releases
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/projectcontour/contour/issues
- group: other
  title: ''
  type: Upgrading
  url: https://projectcontour.io/resources/upgrading/
- group: commercial
  href: https://artifacts.apis.io/contour/terms/contour-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contour-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/contour/data-license/contour-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contour-data-license.yml
created: '2025-01-01'
description: A Kubernetes ingress controller using Envoy proxy that provides dynamic configuration updates and advanced routing capabilities for managing external access to services in a cluster.
finops:
- has_sources: true
  method: generated
  name: Contour Finops
  primary_unit: ''
  service_category: Open Source Networking
  slug: contour-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contour.png
json_schemas:
- name: AuthorizationServer
  property_count: 2
  slug: contour-authorizationserver
- name: Condition
  property_count: 6
  slug: contour-condition
- name: CORSPolicy
  property_count: 6
  slug: contour-corspolicy
- name: DetailedCondition
  property_count: 8
  slug: contour-detailedcondition
- name: Gateway
  property_count: 5
  slug: contour-gateway
- name: GatewayClass
  property_count: 5
  slug: contour-gatewayclass
- name: GatewayClassList
  property_count: 3
  slug: contour-gatewayclasslist
- name: GatewayList
  property_count: 3
  slug: contour-gatewaylist
- name: HeaderMatchCondition
  property_count: 6
  slug: contour-headermatchcondition
- name: HeadersPolicy
  property_count: 2
  slug: contour-headerspolicy
- name: HeaderValue
  property_count: 2
  slug: contour-headervalue
- name: HTTPBackendRef
  property_count: 5
  slug: contour-httpbackendref
- name: Contour HTTPProxy
  property_count: 5
  slug: contour-httpproxy
- name: HTTPProxyList
  property_count: 4
  slug: contour-httpproxylist
- name: HTTPProxySpec
  property_count: 5
  slug: contour-httpproxyspec
- name: HTTPProxyStatus
  property_count: 4
  slug: contour-httpproxystatus
- name: HTTPRoute
  property_count: 5
  slug: contour-httproute
- name: HTTPRouteFilter
  property_count: 3
  slug: contour-httproutefilter
- name: HTTPRouteList
  property_count: 3
  slug: contour-httproutelist
- name: HTTPRouteMatch
  property_count: 4
  slug: contour-httproutematch
- name: HTTPRouteRule
  property_count: 4
  slug: contour-httprouterule
- name: Include
  property_count: 3
  slug: contour-include
- name: Listener
  property_count: 6
  slug: contour-listener
- name: ListenerStatus
  property_count: 4
  slug: contour-listenerstatus
- name: MatchCondition
  property_count: 3
  slug: contour-matchcondition
- name: ObjectMeta
  property_count: 8
  slug: contour-objectmeta
- name: ParentReference
  property_count: 6
  slug: contour-parentreference
- name: QueryParameterMatchCondition
  property_count: 6
  slug: contour-queryparametermatchcondition
- name: RateLimitPolicy
  property_count: 2
  slug: contour-ratelimitpolicy
- name: RetryPolicy
  property_count: 3
  slug: contour-retrypolicy
- name: Route
  property_count: 9
  slug: contour-route
- name: SecretObjectReference
  property_count: 4
  slug: contour-secretobjectreference
- name: Service
  property_count: 5
  slug: contour-service
- name: Status
  property_count: 5
  slug: contour-status
- name: SubCondition
  property_count: 4
  slug: contour-subcondition
- name: TCPProxy
  property_count: 2
  slug: contour-tcpproxy
- name: TimeoutPolicy
  property_count: 3
  slug: contour-timeoutpolicy
- name: TLS
  property_count: 4
  slug: contour-tls
- name: TLSCertificateDelegation
  property_count: 4
  slug: contour-tlscertificatedelegation
- name: TLSCertificateDelegationList
  property_count: 4
  slug: contour-tlscertificatedelegationlist
- name: TLSRoute
  property_count: 5
  slug: contour-tlsroute
- name: TLSRouteList
  property_count: 3
  slug: contour-tlsroutelist
- name: VirtualHost
  property_count: 5
  slug: contour-virtualhost
json_structures:
- name: Contour Structure
  property_count: 0
  slug: contour-structure
jsonld:
- class_count: 0
  name: Contour Context
  property_count: 12
  slug: contour-context
layout: provider
modified: '2026-05-19'
name: Contour
nav: Providers
network: true
overview: 'Contour publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Gateway API, GatewayClass API, HTTPProxy API, and 6 more. Tagged areas include Envoy, Ingress Controller, Kubernetes, Networking, and Proxy.


  The Contour catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Contour''s developer surface includes getting-started guide, documentation, support, changelog, and 24 more developer resources.'
plans:
- name: Contour Plans Pricing
  plan_count: 1
  slug: contour-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Contour Rate Limits
  slug: contour-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Contour — gateway rules
  rule_count: 5
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 1
  slug: contour-gateway-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Contour — httpproxy rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: contour-httpproxy-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Contour — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: contour-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 6.32
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.4
    catalog_earned_first_party: 0.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 61.8
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contour/contour-2026-06-20T174944.png
security:
- kind: domain-security
  name: Contour Domain Security
  slug: contour-domain-security
  summary_line: TLSv1.3 · HSTS
slug: contour
tags:
- Envoy
- Ingress Controller
- Kubernetes
- Networking
- Proxy
website: https://projectcontour.io/
---
