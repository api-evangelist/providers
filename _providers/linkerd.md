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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Linkerd Agentic Access
  operation_count: 11
  slug: linkerd-agentic-access
  summary_line: 11 operations · 3 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Linkerd Proxy Control Plane gRPC API defines the protobuf service contracts used by the data-plane proxy to communicate with the control plane. It includes the Destination API for service discover
  name: Linkerd Proxy Control Plane API
  slug: proxy-control-plane-api
- description: 'The Linkerd Multicluster extension provides Kubernetes CRDs and a gateway component that enables transparent, secure cross-cluster service communication. It uses mTLS to authenticate workloads across '
  name: Linkerd Multicluster API
  slug: multicluster-api
- baseURL: https://kubernetes.default.svc/apis/tap.linkerd.io/v1alpha1
  baseurl_source: contract
  description: API resource discovery
  name: Linkerd Discovery API
  slug: linkerd-discovery-api
- baseURL: http://metrics-api.linkerd-viz.svc.cluster.local:8085
  baseurl_source: contract
  description: Connection topology between resources
  name: Linkerd Edges API
  slug: linkerd-edges-api
- baseURL: http://metrics-api.linkerd-viz.svc.cluster.local:8085
  baseurl_source: contract
  description: Multicluster gateway metrics
  name: Linkerd Gateways API
  slug: linkerd-gateways-api
- baseURL: http://localhost:4191
  baseurl_source: declared
  description: Health and readiness check endpoints
  name: Linkerd Health API
  slug: linkerd-health-api
- baseURL: http://localhost:4191
  baseurl_source: declared
  description: Proxy lifecycle management endpoints
  name: Linkerd Lifecycle API
  slug: linkerd-lifecycle-api
- baseURL: http://localhost:4191
  baseurl_source: declared
  description: Prometheus metrics endpoints
  name: Linkerd Metrics API
  slug: linkerd-metrics-api
- baseURL: http://metrics-api.linkerd-viz.svc.cluster.local:8085
  baseurl_source: contract
  description: Per-route metrics
  name: Linkerd Routes API
  slug: linkerd-routes-api
- baseURL: http://metrics-api.linkerd-viz.svc.cluster.local:8085
  baseurl_source: contract
  description: Resource statistics and golden metrics
  name: Linkerd Statistics API
  slug: linkerd-statistics-api
- baseURL: https://kubernetes.default.svc/apis/tap.linkerd.io/v1alpha1
  baseurl_source: contract
  description: Real-time traffic inspection
  name: Linkerd Tap API
  slug: linkerd-tap-api
artifact_total: 35
collections:
- collection_type: open
  name: Linkerd Proxy Admin Discovery API
  slug: open-linkerd-discovery-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Edges API
  slug: open-linkerd-edges-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Gateways API
  slug: open-linkerd-gateways-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Health API
  slug: open-linkerd-health-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Lifecycle API
  slug: open-linkerd-lifecycle-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Metrics API
  slug: open-linkerd-metrics-api
- collection_type: open
  name: Linkerd Proxy Admin API
  slug: open-linkerd-proxy-admin
- collection_type: open
  name: Linkerd Proxy Admin Discovery Routes API
  slug: open-linkerd-routes-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Statistics API
  slug: open-linkerd-statistics-api
- collection_type: open
  name: Linkerd Proxy Admin Discovery Tap API
  slug: open-linkerd-tap-api
- collection_type: open
  name: Linkerd Tap API
  slug: open-linkerd-tap
- collection_type: open
  name: Linkerd Viz Metrics API
  slug: open-linkerd-viz-metrics
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/linkerd/overview
- group: commercial
  href: https://artifacts.apis.io/linkerd/plans/linkerd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkerd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linkerd/rate-limits/linkerd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkerd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linkerd/finops/linkerd-finops.yml
  title: ''
  type: FinOps
  url: finops/linkerd-finops.yml
- group: other
  href: https://artifacts.apis.io/linkerd/capabilities/linkerd-capability-edges.yml
  title: Linkerd Business Capability Map
  type: CapabilityMap
  url: capabilities/linkerd-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/linkerd/linkerd2-proxy-api/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/linkerd/linkerd2-proxy-api/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/linkerd/linkerd2-proxy-api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/linkerd/agentic-access/linkerd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkerd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linkerd/security/linkerd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkerd-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linkerd
- group: design
  href: https://artifacts.apis.io/linkerd/json-ld/linkerd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkerd-context.jsonld
- group: docs
  href: https://artifacts.apis.io/linkerd/json-schema/service-profile.json
  title: ''
  type: JSONSchema
  url: json-schema/service-profile.json
- group: company
  title: ''
  type: Website
  url: https://linkerd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://linkerd.io/2.19/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://linkerd.io/2.19/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linkerd
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/linkerd/linkerd2
- group: company
  title: ''
  type: Blog
  url: https://linkerd.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/linkerd/linkerd2/blob/main/CHANGES.md
- group: operate
  title: ''
  type: Community
  url: https://linkerd.io/community/get-involved/
- group: operate
  title: ''
  type: Slack
  url: https://slack.linkerd.io/
- group: operate
  title: ''
  type: Support
  url: https://linkerd.buoyant.io/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/linkerd/linkerd2/releases
- group: auth
  title: ''
  type: Security
  url: https://github.com/linkerd/linkerd2/blob/main/SECURITY.md
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/linkerd
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Linkerd
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buoyant.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buoyant.io/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/linkerd/terms/linkerd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linkerd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linkerd/privacy/linkerd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linkerd-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/linkerd/data-license/linkerd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linkerd-data-license.yml
created: '2025-08-19'
description: Service mesh without the mess. Linkerd adds security, observability, and reliability to any Kubernetes cluster without the complexity of bloat of other meshes.
finops:
- has_sources: true
  method: generated
  name: Linkerd Finops
  primary_unit: ''
  service_category: Service Mesh / Kubernetes Infrastructure
  slug: linkerd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linkerd.png
json_schemas:
- name: Linkerd Edge
  property_count: 5
  slug: edge
- name: Linkerd Gateway
  property_count: 8
  slug: gateway
- name: Linkerd ServiceProfile
  property_count: 4
  slug: service-profile
- name: Linkerd Stat Summary
  property_count: 2
  slug: stat-summary
- name: Linkerd Tap Event
  property_count: 9
  slug: tap-event
jsonld:
- class_count: 0
  name: Linkerd Context
  property_count: 6
  slug: linkerd-context
layout: provider
modified: '2026-05-19'
name: Linkerd
nav: Providers
network: true
overview: 'Linkerd publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Discovery API, Edges API, Gateways API, and 8 more. Tagged areas include Kubernetes, mTLS, Observability, Security, and Service Mesh.


  The Linkerd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Linkerd''s developer surface includes documentation, getting-started guide, engineering blog, changelog, support, release notes, Stack Overflow tag, and 25 more developer resources.'
plans:
- name: Linkerd Plans Pricing
  plan_count: 5
  slug: linkerd-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Linkerd Rate Limits
  slug: linkerd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Linkerd — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: linkerd-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: base
      contribution: 1.2
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 57.9
    developer_ergonomics: 36.0
    discoverability: 53.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 50.0
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkerd/linkerd-2026-06-20T184545.png
security:
- kind: domain-security
  name: Linkerd Domain Security
  slug: linkerd-domain-security
  summary_line: TLSv1.3
slug: linkerd
tags:
- Kubernetes
- mTLS
- Observability
- Security
- Service Mesh
- Cloud-Native
- CNCF
- Graduated
website: https://linkerd.io/
---
