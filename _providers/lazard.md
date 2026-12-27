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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 11.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Lazard API provides access to platform services and data for enterprise integration and automation.
  name: Lazard API
  slug: lazard-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lazard/plans/lazard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lazard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lazard/rate-limits/lazard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lazard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lazard/finops/lazard-finops.yml
  title: ''
  type: FinOps
  url: finops/lazard-finops.yml
- group: auth
  href: https://artifacts.apis.io/lazard/security/lazard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lazard-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lazard
- group: company
  title: ''
  type: Website
  url: https://www.lazard.com
created: '2026-04-19'
description: Lazard is a major US corporation and Fortune 1000 company. The Lazard API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Lazard Finops
  primary_unit: ''
  service_category: Financial Services / Advisory
  slug: lazard-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lazard.png
layout: provider
modified: '2026-04-19'
name: Lazard
nav: Providers
network: true
overview: Lazard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Investment Banking, Asset Management, and Financial Advisory.
plans:
- name: Lazard Plans Pricing
  plan_count: 1
  slug: lazard-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Lazard Rate Limits
  slug: lazard-rate-limits
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 8.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lazard/lazard-2026-06-20T184339.png
security:
- kind: domain-security
  name: Lazard Domain Security
  slug: lazard-domain-security
  summary_line: TLSv1.2 · DMARC
slug: lazard
tags:
- Investment Banking
- Asset Management
- Financial Advisory
website: https://www.lazard.com
---
