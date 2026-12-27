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
- description: 'Service mesh control plane for Kubernetes that implements the Service Mesh Interface (SMI) specification, providing traffic management, security, and observability for microservices via Envoy sidecar '
  name: Open Service Mesh
  slug: open-service-mesh
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/open-service-mesh/plans/open-service-mesh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-service-mesh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-service-mesh/rate-limits/open-service-mesh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-service-mesh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-service-mesh/finops/open-service-mesh-finops.yml
  title: ''
  type: FinOps
  url: finops/open-service-mesh-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openservicemesh/osm/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/openservicemesh/osm/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/openservicemesh/osm/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/openservicemesh/osm/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/openservicemesh/osm/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/openservicemesh/osm/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/open-service-mesh/security/open-service-mesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-service-mesh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openservicemesh.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openservicemesh.io
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/openservicemesh/osm
- group: commercial
  href: https://artifacts.apis.io/open-service-mesh/terms/open-service-mesh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-service-mesh-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/open-service-mesh/data-license/open-service-mesh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/open-service-mesh-data-license.yml
created: '2026-04-28'
description: Open Service Mesh (OSM) is a lightweight, extensible, cloud native service mesh built on Envoy and the Service Mesh Interface (SMI) specification. OSM provides traffic shifting, mutual TLS, access control, observability, and automatic sidecar injection for Kubernetes-based microservices. The project is now archived by the CNCF.
finops:
- has_sources: false
  method: generated
  name: Open Service Mesh Finops
  primary_unit: request
  service_category: API
  slug: open-service-mesh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-service-mesh.png
layout: provider
modified: '2026-04-28'
name: Open Service Mesh
nav: Providers
network: true
overview: 'Open Service Mesh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Envoy, Kubernetes, Microservices, and Service Mesh.


  Open Service Mesh''s developer surface includes documentation and 14 more developer resources.'
plans:
- name: Open Service Mesh Plans Pricing
  plan_count: 3
  slug: open-service-mesh-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Open Service Mesh Rate Limits
  slug: open-service-mesh-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.52
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-service-mesh/open-service-mesh-2026-06-20T190850.png
security:
- kind: domain-security
  name: Open Service Mesh Domain Security
  slug: open-service-mesh-domain-security
  summary_line: TLSv1.3 · HSTS
slug: open-service-mesh
tags:
- Cloud-Native
- Envoy
- Kubernetes
- Microservices
- Service Mesh
- SMI
website: https://openservicemesh.io
---
