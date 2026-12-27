---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Flannel is a simple overlay network that satisfies the Kubernetes networking requirements. It allocates subnet leases to each host and provides a layer 3 IPv4 network between multiple nodes in a clust
  name: Flannel
  slug: flannel
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/flannel/plans/flannel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flannel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flannel/rate-limits/flannel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flannel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flannel/finops/flannel-finops.yml
  title: ''
  type: FinOps
  url: finops/flannel-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/flannel-io/flannel
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/flannel-io/flannel/blob/master/Documentation/kubernetes.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/flannel-io/flannel/blob/master/Documentation/running.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flannel-io
- group: other
  title: ''
  type: Helm Chart
  url: https://flannel-io.github.io/flannel/
created: '2026-03-26'
description: Flannel is a simple overlay network that satisfies the Kubernetes networking requirements. It runs a small single binary agent called flanneld on each host and is responsible for allocating a subnet lease to each host out of a larger preconfigured address space. Flannel does not expose its own HTTP/REST API; it stores network configuration in either the Kubernetes API or etcd directly and is managed via configuration files, kubectl, and Helm.
finops:
- has_sources: false
  method: generated
  name: Flannel Finops
  primary_unit: request
  service_category: API
  slug: flannel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flannel.png
layout: provider
modified: '2026-04-28'
name: Flannel
nav: Providers
network: true
overview: 'Flannel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CNI, Cloud-Native, Containers, Kubernetes, and Networking.


  Flannel''s developer surface includes documentation, getting-started guide, and 6 more developer resources.'
plans:
- name: Flannel Plans Pricing
  plan_count: 3
  slug: flannel-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Flannel Rate Limits
  slug: flannel-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.17
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flannel/flannel-2026-06-20T181303.png
slug: flannel
tags:
- CNI
- Cloud-Native
- Containers
- Kubernetes
- Networking
- Open Source
- Overlay Network
---
