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
- description: The Piper Sandler Companies API provides access to platform services and data for enterprise integration and automation.
  name: Piper Sandler Companies API
  slug: piper-sandler-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/piper-sandler/plans/piper-sandler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/piper-sandler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/piper-sandler/rate-limits/piper-sandler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/piper-sandler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/piper-sandler/finops/piper-sandler-finops.yml
  title: ''
  type: FinOps
  url: finops/piper-sandler-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pipersandler.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/piper-sandler/security/piper-sandler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piper-sandler-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipersandler
- group: company
  title: ''
  type: Website
  url: https://www.pipersandler.com
created: '2026-04-19'
description: Piper Sandler Companies is a major US corporation and Fortune 1000 company. The Piper Sandler Companies API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Piper Sandler Companies Finops
  primary_unit: ''
  service_category: Capital Markets
  slug: piper-sandler-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/piper-sandler.png
layout: provider
modified: '2026-10-06'
name: Piper Sandler Companies
nav: Providers
network: true
overview: Piper Sandler Companies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Investment Banking and Institutional Brokerage.
plans:
- name: Piper Sandler Companies Plans Pricing
  plan_count: 1
  slug: piper-sandler-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Piper Sandler Companies Rate Limits
  slug: piper-sandler-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 9.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 4.8
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/piper-sandler/piper-sandler-2026-06-20T191727.png
security:
- kind: domain-security
  name: Piper Sandler Companies Domain Security
  slug: piper-sandler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: piper-sandler
tags:
- Investment Banking
- Institutional Brokerage
website: https://www.pipersandler.com
---
