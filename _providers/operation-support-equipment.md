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
- description: API for managing and accessing operation support equipment data, inventory, maintenance records, and deployment information for operational logistics and equipment lifecycle management.
  name: Operation Support Equipment API
  slug: operation-support-equipment
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/operation-support-equipment/plans/operation-support-equipment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/operation-support-equipment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/operation-support-equipment/rate-limits/operation-support-equipment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/operation-support-equipment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/operation-support-equipment/finops/operation-support-equipment-finops.yml
  title: ''
  type: FinOps
  url: finops/operation-support-equipment-finops.yml
- group: auth
  href: https://artifacts.apis.io/operation-support-equipment/security/operation-support-equipment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operation-support-equipment-domain-security.yml
created: '2024-01-15'
description: API for managing and accessing operation support equipment data, inventory, maintenance records, and deployment information for operational logistics and equipment lifecycle management.
finops:
- has_sources: false
  method: generated
  name: Operation Support Equipment Finops
  primary_unit: request
  service_category: API
  slug: operation-support-equipment-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/operation-support-equipment.png
layout: provider
modified: '2026-04-28'
name: Operation Support Equipment
nav: Providers
network: true
overview: Operation Support Equipment is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Deployment, Equipment Management, Inventory, Logistics, and Maintenance.
plans:
- name: Operation Support Equipment Plans Pricing
  plan_count: 3
  slug: operation-support-equipment-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Operation Support Equipment Rate Limits
  slug: operation-support-equipment-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/operation-support-equipment/operation-support-equipment-2026-06-20T191100.png
security:
- kind: domain-security
  name: Operation Support Equipment Domain Security
  slug: operation-support-equipment-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: operation-support-equipment
tags:
- Deployment
- Equipment Management
- Inventory
- Logistics
- Maintenance
- Operation Support
---
