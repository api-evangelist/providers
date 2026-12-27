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
- description: Koordinator QoS-based scheduling system for hybrid workloads on Kubernetes with colocation and resource optimization.
  name: Koordinator
  slug: koordinator
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/koordinator/plans/koordinator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koordinator-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/koordinator/rate-limits/koordinator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/koordinator-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/koordinator/finops/koordinator-finops.yml
  title: ''
  type: FinOps
  url: finops/koordinator-finops.yml
- group: auth
  href: https://artifacts.apis.io/koordinator/security/koordinator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koordinator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koordinator.sh
- group: docs
  title: ''
  type: Documentation
  url: https://koordinator.sh/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koordinator-sh/koordinator
- group: company
  title: ''
  type: Blog
  url: https://koordinator.sh/blog/rss.xml
created: '2025-01-01'
description: Koordinator is a QoS-based scheduling system for hybrid workloads orchestration on Kubernetes, providing colocation, interference detection, and resource optimization capabilities to improve cluster utilization.
finops:
- has_sources: false
  method: generated
  name: Koordinator Finops
  primary_unit: request
  service_category: API
  slug: koordinator-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/koordinator.png
layout: provider
modified: '2026-04-28'
name: Koordinator
nav: Providers
network: true
overview: 'Koordinator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Kubernetes, Quality of Service, Resource Management, Scheduling, and Workload Orchestration.


  Koordinator''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Koordinator Plans Pricing
  plan_count: 3
  slug: koordinator-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Koordinator Rate Limits
  slug: koordinator-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koordinator/koordinator-2026-06-20T184138.png
security:
- kind: domain-security
  name: Koordinator Domain Security
  slug: koordinator-domain-security
  summary_line: TLSv1.3 · HSTS
slug: koordinator
tags:
- Kubernetes
- Quality of Service
- Resource Management
- Scheduling
- Workload Orchestration
website: https://koordinator.sh
---
