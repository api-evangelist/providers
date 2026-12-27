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
    agent_skills: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The NGINX Service Mesh control plane exposes a REST API used by the `nginx-meshctl` CLI to manage mesh configuration, sidecar injection, certificate authority operations, traffic policies, and resourc
  name: NGINX Service Mesh Control Plane API
  slug: control-plane-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nginx-service-mesh/plans/nginx-service-mesh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nginx-service-mesh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nginx-service-mesh/rate-limits/nginx-service-mesh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nginx-service-mesh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nginx-service-mesh/finops/nginx-service-mesh-finops.yml
  title: ''
  type: FinOps
  url: finops/nginx-service-mesh-finops.yml
- group: auth
  href: https://artifacts.apis.io/nginx-service-mesh/security/nginx-service-mesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nginx-service-mesh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.nginx.com/nginx-service-mesh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nginx.com/nginx-service-mesh/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nginx.com/nginx-service-mesh/get-started/
- group: other
  title: ''
  type: Architecture
  url: https://docs.nginx.com/nginx-service-mesh/about/architecture/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/nginxinc/nginx-service-mesh
- group: other
  title: ''
  type: Successor
  url: https://docs.nginx.com/nginx-gateway-fabric/
- group: company
  title: ''
  type: Blog
  url: https://www.f5.com/company/blog/nginx
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.nginx.com/llms.txt
created: '2026-04-28'
description: NGINX Service Mesh (NSM) is a service mesh from F5 NGINX powered by NGINX Plus, designed to manage container-to-container traffic in Kubernetes environments. It provides mTLS, traffic policies via the Service Mesh Interface (SMI), traffic splitting, rate limiting, observability (Prometheus, Grafana, Jaeger), and integration with NGINX Plus Ingress Controller. NGINX Service Mesh exposes a control-plane REST API and a `nginx-meshctl` CLI for installation, sidecar injection, certificate management, and policy configuration. The upstream GitHub repository is archived; F5 announced End of Sale (EoS) for the NGINX Microservices Bundle as of July 1, 2023, and the project's successor for ingress and L7 routing is NGINX Gateway Fabric.
finops:
- has_sources: false
  method: generated
  name: NGINX Service Mesh Finops
  primary_unit: request
  service_category: API
  slug: nginx-service-mesh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nginx-service-mesh.png
layout: provider
modified: '2026-04-28'
name: NGINX Service Mesh
nav: Providers
network: true
overview: 'NGINX Service Mesh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Container Networking, End of Sale, F5, Kubernetes, and mTLS.


  NGINX Service Mesh''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, and 8 more developer resources.'
plans:
- name: NGINX Service Mesh Plans Pricing
  plan_count: 3
  slug: nginx-service-mesh-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: NGINX Service Mesh Rate Limits
  slug: nginx-service-mesh-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nginx-service-mesh/nginx-service-mesh-2026-06-20T190307.png
security:
- kind: domain-security
  name: NGINX Service Mesh Domain Security
  slug: nginx-service-mesh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nginx-service-mesh
tags:
- Container Networking
- End of Sale
- F5
- Kubernetes
- mTLS
- NGINX
- Observability
- Service Mesh
- SMI
- Traffic Management
website: https://docs.nginx.com/nginx-service-mesh/
---
