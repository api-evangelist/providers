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
- description: Multus CNI is a meta-plugin for Kubernetes that enables attaching multiple network interfaces to pods. It supports delegating to other CNI plugins and allows pods to connect to multiple networks for a
  name: Multus CNI
  slug: multus-cni
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/multus-cni/plans/multus-cni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multus-cni-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/multus-cni/rate-limits/multus-cni-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/multus-cni-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/multus-cni/finops/multus-cni-finops.yml
  title: ''
  type: FinOps
  url: finops/multus-cni-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/k8snetworkplumbingwg/multus-cni
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/k8snetworkplumbingwg/multus-cni/tree/master/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/k8snetworkplumbingwg/multus-cni/blob/master/docs/quickstart.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/k8snetworkplumbingwg
created: '2026-03-26'
description: Multus CNI is a container network interface plugin for Kubernetes that enables attaching multiple network interfaces to pods. It acts as a meta-plugin that can call multiple other CNI plugins, allowing pods to have connectivity to multiple networks simultaneously.
finops:
- has_sources: false
  method: generated
  name: Multus CNI Finops
  primary_unit: request
  service_category: API
  slug: multus-cni-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/multus-cni.png
layout: provider
modified: '2026-04-28'
name: Multus CNI
nav: Providers
network: true
overview: 'Multus CNI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CNI, Containers, Kubernetes, Multi-Network, and Networking.


  Multus CNI''s developer surface includes documentation, getting-started guide, and 5 more developer resources.'
plans:
- name: Multus CNI Plans Pricing
  plan_count: 3
  slug: multus-cni-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Multus CNI Rate Limits
  slug: multus-cni-rate-limits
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
screenshot: https://apis.io/screenshots/multus-cni/multus-cni-2026-06-20T185858.png
slug: multus-cni
tags:
- CNI
- Containers
- Kubernetes
- Multi-Network
- Networking
- Open Source
---
