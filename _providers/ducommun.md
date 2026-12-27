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
- description: The Ducommun API provides access to platform services and data for enterprise integration and automation.
  name: Ducommun API
  slug: ducommun-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/ducommun/hosts/ducommun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ducommun-hosts.yml
- group: commercial
  href: https://artifacts.apis.io/ducommun/plans/ducommun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ducommun-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ducommun/rate-limits/ducommun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ducommun-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ducommun/finops/ducommun-finops.yml
  title: ''
  type: FinOps
  url: finops/ducommun-finops.yml
- group: auth
  href: https://artifacts.apis.io/ducommun/security/ducommun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ducommun-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ducommun-incorporated
- group: company
  title: ''
  type: Website
  url: https://www.ducommun.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ducommun.com/privacy.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ducommun.com/terms.aspx
coverage:
  checked: '2026-12-06'
  detail: Ducommun's website and sitemap contain no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://www.ducommun.com
  reason: not-a-software-company
  state: none
created: '2026-04-19'
description: Ducommun is a major US corporation and Fortune 1000 company that supplies complex aerostructures, electronics, and manufacturing services to commercial aerospace, military, space, and industrial programs. The Ducommun API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners, enabling automation, data retrieval, and integration with Ducommun's extensive product and service portfolio.
finops:
- has_sources: true
  method: generated
  name: Ducommun Finops
  primary_unit: ''
  service_category: Aerospace & Defense Manufacturing
  slug: ducommun-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ducommun.png
layout: provider
modified: '2026-04-19'
name: Ducommun
nav: Providers
network: true
overview: Ducommun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Defense, Manufacturing, Electronics, and Industrial.
plans:
- name: Ducommun Plans Pricing
  plan_count: 1
  slug: ducommun-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Ducommun Rate Limits
  slug: ducommun-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ducommun/ducommun-2026-06-20T180312.png
security:
- kind: domain-security
  name: Ducommun Domain Security
  slug: ducommun-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ducommun
tags:
- Aerospace
- Defense
- Manufacturing
- Electronics
- Industrial
website: https://www.ducommun.com
---
