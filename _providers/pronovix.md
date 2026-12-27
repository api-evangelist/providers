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
    markdown_negotiation: true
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portals with multiple api gateways. No vendor lock-in. Enjoy the freedom of an open source developer portal that can connect to many API gateways.
  name: Pronovix
  slug: pronovix
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pronovix/plans/pronovix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pronovix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pronovix/rate-limits/pronovix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pronovix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pronovix/finops/pronovix-finops.yml
  title: ''
  type: FinOps
  url: finops/pronovix-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://pronovix.com/rss.xml
- group: other
  href: https://artifacts.apis.io/pronovix/vendor-facets/pronovix-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/pronovix-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://pronovix.com
- group: auth
  href: https://artifacts.apis.io/pronovix/security/pronovix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pronovix-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pronovix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pronovix
created: '2025-01-08'
description: Developer portals with multiple api gateways. No vendor lock-in. Enjoy the freedom of an open source developer portal that can connect to many API gateways.
finops:
- has_sources: false
  method: generated
  name: Pronovix Finops
  primary_unit: request
  service_category: API
  slug: pronovix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pronovix.png
layout: provider
modified: '2026-10-06'
name: Pronovix
nav: Providers
network: true
overview: Pronovix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Platform and Portal.
plans:
- name: Pronovix Plans Pricing
  plan_count: 3
  slug: pronovix-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Pronovix Rate Limits
  slug: pronovix-rate-limits
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 11.9
  previous_composite: 7.4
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
screenshot: https://apis.io/screenshots/pronovix/pronovix-2026-06-20T192203.png
security:
- kind: domain-security
  name: Pronovix Domain Security
  slug: pronovix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pronovix
tags:
- Platform
- Portal
website: https://pronovix.com
---
