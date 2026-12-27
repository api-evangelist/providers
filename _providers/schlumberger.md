---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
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
- description: The SLB (Schlumberger) API provides access to platform services and data for enterprise integration and automation.
  name: SLB (Schlumberger) API
  slug: schlumberger-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/schlumberger/plans/schlumberger-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schlumberger-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/schlumberger/rate-limits/schlumberger-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schlumberger-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schlumberger/finops/schlumberger-finops.yml
  title: ''
  type: FinOps
  url: finops/schlumberger-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.slb.com/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://www.slb.com/rssfeed/insights
- group: auth
  href: https://artifacts.apis.io/schlumberger/security/schlumberger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schlumberger-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schlumberger/security/schlumberger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schlumberger-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Schlumberger
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slbglobal
- group: company
  title: ''
  type: Website
  url: https://www.slb.com
- group: build
  title: ''
  type: Integrations
  url: https://www.slb.com/partners
created: '2026-04-19'
description: SLB (Schlumberger) is a major US corporation and Fortune 1000 company. The SLB (Schlumberger) API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: SLB (Schlumberger) Finops
  primary_unit: ''
  service_category: Energy Services
  slug: schlumberger-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/schlumberger.png
layout: provider
modified: '2026-10-06'
name: SLB (Schlumberger)
nav: Providers
network: true
overview: 'SLB (Schlumberger) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oilfield Services, and Oil and Gas.


  SLB (Schlumberger)''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: SLB (Schlumberger) Plans Pricing
  plan_count: 1
  slug: schlumberger-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: SLB (Schlumberger) Rate Limits
  slug: schlumberger-rate-limits
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/schlumberger/schlumberger-2026-06-20T193540.png
security:
- kind: domain-security
  name: SLB (Schlumberger) Domain Security
  slug: schlumberger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SLB (Schlumberger) Vulnerability Disclosure
  slug: schlumberger-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: schlumberger
tags:
- Energy
- Oilfield Services
- Oil and Gas
website: https://www.slb.com
---
