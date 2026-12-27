---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The Mettler-Toledo International API provides access to platform services and data for enterprise integration and automation.
  name: Mettler-Toledo International API
  slug: mettler-toledo-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/mettler-toledo/plans/mettler-toledo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mettler-toledo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mettler-toledo/rate-limits/mettler-toledo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mettler-toledo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mettler-toledo/finops/mettler-toledo-finops.yml
  title: ''
  type: FinOps
  url: finops/mettler-toledo-finops.yml
- group: auth
  href: https://artifacts.apis.io/mettler-toledo/security/mettler-toledo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mettler-toledo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mettler-toledo/security/mettler-toledo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mettler-toledo-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mettlertoledo
- group: company
  title: ''
  type: Website
  url: https://www.mt.com
created: '2026-04-19'
description: Mettler-Toledo International is a major US corporation and Fortune 1000 company. The Mettler-Toledo International API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Mettler-Toledo International Finops
  primary_unit: ''
  service_category: Industrial / Laboratory Instruments
  slug: mettler-toledo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mettler-toledo.png
layout: provider
modified: '2026-04-19'
name: Mettler-Toledo International
nav: Providers
network: true
overview: Mettler-Toledo International is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Laboratory, Instruments, Precision, and Fortune 1000.
plans:
- name: Mettler-Toledo International Plans Pricing
  plan_count: 1
  slug: mettler-toledo-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Mettler-Toledo International Rate Limits
  slug: mettler-toledo-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mettler-toledo/mettler-toledo-2026-06-20T185312.png
security:
- kind: domain-security
  name: Mettler-Toledo International Domain Security
  slug: mettler-toledo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mettler-Toledo International Vulnerability Disclosure
  slug: mettler-toledo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mettler-toledo
tags:
- Laboratory
- Instruments
- Precision
- Fortune 1000
website: https://www.mt.com
---
