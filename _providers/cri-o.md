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
- acting_count: 2
  human_in_the_loop: 0
  name: CRI-O Agentic Access
  operation_count: 7
  slug: cri-o-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 2
apis:
- description: CRI-O implements the Kubernetes Container Runtime Interface (CRI) gRPC API that the kubelet uses to manage pod sandboxes, containers, image lifecycle, and runtime status. The CRI gRPC API is served ov
  name: CRI-O CRI gRPC API
  slug: cri-o-cri-grpc-api
- baseURL: http://localhost
  baseurl_source: declared
  description: Endpoints that return information about live containers.
  name: CRI-O Containers API
  slug: cri-o-containers-api
- baseURL: http://localhost
  baseurl_source: declared
  description: Golang debug endpoints for goroutines, heap, and profiling.
  name: CRI-O Debug API
  slug: cri-o-debug-api
- baseURL: http://localhost
  baseurl_source: declared
  description: Runtime version, configuration, and general info endpoints.
  name: CRI-O Information API
  slug: cri-o-information-api
- baseURL: http://localhost
  baseurl_source: declared
  description: Endpoints to pause and unpause running containers.
  name: CRI-O Lifecycle API
  slug: cri-o-lifecycle-api
- baseURL: http://localhost
  baseurl_source: declared
  description: Prometheus metrics scraping endpoint.
  name: CRI-O Metrics API
  slug: cri-o-metrics-api
artifact_total: 20
collections:
- collection_type: open
  name: CRI-O Metrics Containers API
  slug: open-cri-o-containers-api
- collection_type: open
  name: CRI-O Metrics Containers Debug API
  slug: open-cri-o-debug-api
- collection_type: open
  name: CRI-O Metrics Containers Information API
  slug: open-cri-o-information-api
- collection_type: open
  name: CRI-O Metrics Containers Lifecycle API
  slug: open-cri-o-lifecycle-api
- collection_type: open
  name: CRI-O Containers Metrics API
  slug: open-cri-o-metrics-api
- collection_type: open
  name: CRI-O Metrics API
  slug: open-cri-o-metrics
- collection_type: open
  name: CRI-O Status API
  slug: open-cri-o-status
common:
- group: commercial
  href: https://artifacts.apis.io/cri-o/plans/cri-o-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cri-o-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cri-o/rate-limits/cri-o-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cri-o-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cri-o/finops/cri-o-finops.yml
  title: ''
  type: FinOps
  url: finops/cri-o-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cri-o/cri-o/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cri-o/cri-o/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cri-o/cri-o/blob/main/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cri-o/cri-o/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/cri-o/agentic-access/cri-o-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cri-o-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cri-o/security/cri-o-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cri-o-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cri-o.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/cri-o/cri-o/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/cri-o/cri-o/blob/main/install.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cri-o
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cri-o/cri-o
- group: company
  title: ''
  type: Blog
  url: https://cri-o.io/#blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cri-o/cri-o/releases
- group: operate
  title: ''
  type: Community
  url: https://github.com/cri-o/cri-o#getting-started
- group: commercial
  title: ''
  type: License
  url: https://github.com/cri-o/cri-o/blob/main/LICENSE
- group: other
  title: ''
  type: CNCF
  url: https://www.cncf.io/projects/cri-o/
- group: commercial
  href: https://artifacts.apis.io/cri-o/terms/cri-o-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cri-o-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cri-o/data-license/cri-o-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cri-o-data-license.yml
created: '2025-01-01'
description: CRI-O is a CNCF graduated, lightweight container runtime built specifically for Kubernetes. It implements the Kubernetes Container Runtime Interface (CRI) gRPC API and uses any Open Container Initiative (OCI) compatible runtime, including runc and crun, as the underlying container executor. CRI-O integrates with the containers/image and containers/storage libraries, the conmon container monitor, and CNI plugins to deliver a minimal kubelet-facing runtime surface, while also exposing an HTTP status API and Prometheus metrics endpoint for operations and observability.
finops:
- has_sources: true
  method: generated
  name: CRI-O Finops
  primary_unit: ''
  service_category: Open Source Container Runtime
  slug: cri-o-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cri-o.png
layout: provider
modified: '2026-05-19'
name: CRI-O
nav: Providers
network: true
overview: 'CRI-O publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Containers API, Debug API, Information API, and 3 more. Tagged areas include Apache 2.0, CNCF, Cloud-Native, conmon, and Container Runtime.


  The CRI-O catalog on APIs.io includes 2 Spectral governance rulesets.


  CRI-O''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 17 more developer resources.'
plans:
- name: CRI-O Plans Pricing
  plan_count: 1
  slug: cri-o-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: CRI-O Rate Limits
  slug: cri-o-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: CRI-O — metrics rules
  rule_count: 7
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 1
  slug: cri-o-metrics-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: CRI-O — status rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 1
  slug: cri-o-status-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: base
      contribution: 6.91
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 11.4
    contract_quality: 46.9
    developer_ergonomics: 26.7
    discoverability: 57.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cri-o/cri-o-2026-06-20T175228.png
security:
- kind: domain-security
  name: CRI-O Domain Security
  slug: cri-o-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cri-o
tags:
- Apache 2.0
- CNCF
- Cloud-Native
- conmon
- Container Runtime
- Containers
- CRI
- Go
- Graduated
- Kubernetes
- OCI
- Open Source
- Prometheus
- runc
website: https://cri-o.io/
---
