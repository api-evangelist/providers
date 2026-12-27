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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Containerd Agentic Access
  operation_count: 1
  slug: containerd-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Core gRPC API for managing the full container lifecycle including containers, images, content, snapshots, namespaces, tasks, leases, events, and plugins. Provides low-level access to all containerd fu
  name: Containerd gRPC API
  slug: containerd-grpc-api
- description: Container Runtime Interface (CRI) implementation that enables Kubernetes to use containerd as its container runtime. Supports pod sandbox management, container lifecycle operations, image pulling, and
  name: Containerd CRI API
  slug: containerd-cri-api
- description: The Node Resource Interface (NRI) is a framework for plugging extensions into OCI-compatible container runtimes. NRI plugins receive lifecycle event notifications and can make controlled modifications
  name: Containerd NRI API
  slug: containerd-nri-api
- baseURL: http://localhost:1338
  baseurl_source: spec
  description: Prometheus-compatible metrics endpoints exposing containerd runtime statistics including gRPC request rates, snapshot usage, and task lifecycle counts.
  name: Containerd Metrics API
  slug: containerd-metrics-api
artifact_total: 16
collections:
- collection_type: open
  name: Containerd Metrics API
  slug: open-containerd-metrics-api
- collection_type: open
  name: Containerd Metrics API
  slug: open-containerd-metrics
common:
- group: commercial
  href: https://artifacts.apis.io/containerd/plans/containerd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/containerd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/containerd/rate-limits/containerd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/containerd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/containerd/finops/containerd-finops.yml
  title: ''
  type: FinOps
  url: finops/containerd-finops.yml
- group: other
  href: https://artifacts.apis.io/containerd/capabilities/containerd-capability-edges.yml
  title: Containerd Business Capability Map
  type: CapabilityMap
  url: capabilities/containerd-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/containerd/nri/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/containerd/nri/releases
- group: agent
  href: https://artifacts.apis.io/containerd/agentic-access/containerd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/containerd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/containerd/security/containerd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/containerd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://containerd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://containerd.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://containerd.io/docs/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/containerd
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/containerd/containerd
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/containerd/containerd/releases
- group: operate
  title: ''
  type: Community
  url: https://cloud-native.slack.com/
- group: other
  title: ''
  type: CNCF Project
  url: https://www.cncf.io/projects/containerd/
- group: commercial
  title: ''
  type: License
  url: https://github.com/containerd/containerd/blob/main/LICENSE
- group: design
  href: https://artifacts.apis.io/containerd/json-ld/containerd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/containerd-context.jsonld
- group: docs
  href: https://artifacts.apis.io/containerd/json-schema/containerd-config-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/containerd-config-schema.json
- group: docs
  href: https://artifacts.apis.io/containerd/json-schema/containerd-oci-runtime-spec-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/containerd-oci-runtime-spec-schema.json
- group: design
  href: https://artifacts.apis.io/containerd/rules/containerd-rules.yml
  title: ''
  type: Spectral
  url: rules/containerd-rules.yml
- group: commercial
  href: https://artifacts.apis.io/containerd/terms/containerd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/containerd-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/containerd/data-license/containerd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/containerd-data-license.yml
created: '2025-01-01'
description: An industry-standard container runtime with an emphasis on simplicity, robustness and portability.
finops:
- has_sources: true
  method: generated
  name: Containerd Finops
  primary_unit: ''
  service_category: Container Runtime / Open Source
  slug: containerd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/containerd.png
json_schemas:
- name: Containerd Configuration
  property_count: 16
  slug: containerd-config
- name: OCI Runtime Specification
  property_count: 9
  slug: containerd-oci-runtime-spec
jsonld:
- class_count: 0
  name: Containerd Context
  property_count: 12
  slug: containerd-context
layout: provider
modified: '2026-05-19'
name: Containerd
nav: Providers
network: true
overview: 'Containerd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Metrics API, and 3 more. Tagged areas include Cloud-Native, Container Runtime, CRI, Docker, and gRPC.


  The Containerd catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Containerd''s developer surface includes documentation, getting-started guide, changelog, and 20 more developer resources.'
plans:
- name: Containerd Plans Pricing
  plan_count: 1
  slug: containerd-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Containerd Rate Limits
  slug: containerd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Containerd — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: containerd-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Containerd API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 2
  slug: containerd-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: -0.86
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 33.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/containerd/containerd-2026-06-20T174921.png
security:
- kind: domain-security
  name: Containerd Domain Security
  slug: containerd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: containerd
tags:
- Cloud-Native
- Container Runtime
- CRI
- Docker
- gRPC
- Kubernetes
- OCI
website: https://containerd.io/
---
