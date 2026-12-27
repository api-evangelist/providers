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
    agent_skills: verified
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Kgateway Agentic Access
  operation_count: 35
  slug: kgateway-agentic-access
  summary_line: 35 operations · 21 acting
api_count: 1
apis:
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Configure AI backend providers with support for LLM providers such as OpenAI, Azure OpenAI, and Gemini. Specify provider configuration and priority groups for AI routing.
  name: Kgateway AIBackend API
  slug: kgateway-aibackend-api
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Define routable backends such as AI providers (OpenAI, Azure, Gemini), AWS Lambda functions, or static servers for use by Gateways. Reference Backend resources in HTTPRoute to route traffic to externa
  name: Kgateway Backend API
  slug: kgateway-backend-api
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Configure Gateways to directly respond to incoming requests with a custom HTTP response code and body without forwarding to a backend service.
  name: Kgateway DirectResponse API
  slug: kgateway-directresponse-api
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Integrate external services with a Gateway such as external auth, rate limiting, and external processing. Serves as a configuration bridge between kgateway and external services that extend Gateway fu
  name: Kgateway GatewayExtension API
  slug: kgateway-gatewayextension-api
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Customize gateway infrastructure deployment settings including replicas, container configuration, pod templates, and proxy provisioning parameters.
  name: Kgateway GatewayParameters API
  slug: kgateway-gatewayparameters-api
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Apply policies to all HTTP and HTTPS listeners defined on a Gateway. Configure listener-level settings that affect all traffic passing through the specified listeners.
  name: Kgateway HTTPListenerPolicy API
  slug: kgateway-httplistenerpolicy-api
- baseURL: https://kubernetes.default.svc/apis/gateway.kgateway.dev/v1alpha1
  baseurl_source: declared
  description: Attach traffic management policies to routes in an HTTPRoute resource or all routes served by a Gateway. Supports CORS, external auth, external processing, rate limiting, timeouts, retries, transforma
  name: Kgateway TrafficPolicy API
  slug: kgateway-trafficpolicy-api
artifact_total: 30
collections:
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend API
  slug: open-kgateway-aibackend-api
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend Backend API
  slug: open-kgateway-backend-api
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend DirectResponse API
  slug: open-kgateway-directresponse-api
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend GatewayExtension API
  slug: open-kgateway-gatewayextension-api
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend GatewayParameters API
  slug: open-kgateway-gatewayparameters-api
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend HTTPListenerPolicy API
  slug: open-kgateway-httplistenerpolicy-api
- collection_type: open
  name: kgateway Kubernetes Gateway API
  slug: open-kgateway-kubernetes-gateway-api
- collection_type: open
  name: kgateway Kubernetes Gateway AIBackend TrafficPolicy API
  slug: open-kgateway-trafficpolicy-api
common:
- group: commercial
  href: https://artifacts.apis.io/kgateway/plans/kgateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kgateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kgateway/rate-limits/kgateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kgateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kgateway/finops/kgateway-finops.yml
  title: ''
  type: FinOps
  url: finops/kgateway-finops.yml
- group: agent
  href: https://artifacts.apis.io/kgateway/agentic-access/kgateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kgateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kgateway/security/kgateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kgateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kgateway/authentication/kgateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kgateway-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kgateway
- group: company
  title: kgateway
  type: Website
  url: https://kgateway.dev/
- group: learn
  title: Videos – kgateway
  type: Videos
  url: https://kgateway.dev/resources/videos/
- group: company
  title: Blog – kgateway
  type: Blog
  url: https://kgateway.dev/blog/
- group: docs
  title: Kgateway 2.1.x – kgateway
  type: Documentation
  url: https://kgateway.dev/docs/envoy/latest/
- group: build
  title: GitHub Repository
  type: GitHub
  url: https://github.com/kgateway-dev/kgateway
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kgateway-dev/kgateway.dev
created: '2026-01-02'
description: kgateway is the most widely deployed gateway in Kubernetes for microservices and AI agents. It is a feature-rich, fast, and flexible Kubernetes-native ingress controller and next-generation API gateway built on top of Envoy proxy and the Kubernetes Gateway API.
finops:
- has_sources: false
  method: generated
  name: Kgateway Finops
  primary_unit: request
  service_category: API
  slug: kgateway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kgateway.png
json_schemas:
- name: kgateway AIBackend
  property_count: 4
  slug: ai-backend
- name: kgateway Backend
  property_count: 4
  slug: backend
- name: kgateway DirectResponse
  property_count: 4
  slug: direct-response
- name: kgateway GatewayExtension
  property_count: 4
  slug: gateway-extension
- name: kgateway GatewayParameters
  property_count: 4
  slug: gateway-parameters
- name: kgateway HTTPListenerPolicy
  property_count: 4
  slug: http-listener-policy
- name: kgateway TrafficPolicy
  property_count: 4
  slug: traffic-policy
jsonld:
- class_count: 0
  name: Kgateway Context
  property_count: 7
  slug: kgateway-context
layout: provider
modified: '2026-05-19'
name: Kgateway
nav: Providers
network: true
overview: 'Kgateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AIBackend API, Backend API, DirectResponse API, and 4 more. Tagged areas include Gateways and API Gateway.


  The Kgateway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kgateway''s developer surface includes authentication, engineering blog, documentation, GitHub presence, and 9 more developer resources.'
plans:
- name: Kgateway Plans Pricing
  plan_count: 3
  slug: kgateway-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Kgateway Rate Limits
  slug: kgateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Kgateway — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: kgateway-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.14
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 65.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kgateway/kgateway-2026-06-20T184018.png
security:
- kind: authentication
  name: Kgateway Authentication
  slug: kgateway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kgateway Domain Security
  slug: kgateway-domain-security
  summary_line: TLSv1.3
slug: kgateway
tags:
- Gateways
- API Gateway
website: https://kgateway.dev/
---
