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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/regal-rexnord/plans/regal-rexnord-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regal-rexnord-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/regal-rexnord/rate-limits/regal-rexnord-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regal-rexnord-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/regal-rexnord/finops/regal-rexnord-finops.yml
  title: ''
  type: FinOps
  url: finops/regal-rexnord-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.regalrexnord.com/news
- group: auth
  href: https://artifacts.apis.io/regal-rexnord/security/regal-rexnord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regal-rexnord-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regal-rexnord
- group: company
  title: ''
  type: Website
  url: https://www.regalrexnord.com
coverage:
  checked: '2026-12-21'
  detail: 'Checked 2026-12-21: the previously listed Regal Rexnord API (api.regalrexnord.com, developer.regalrexnord.com) does not exist -- neither host resolves in DNS. Removed as fabricated. Regal Rexnord publishes no public developer API; integrations go through sales and OEM engineering.'
  evidence:
  - status: 0
    url: https://api.regalrexnord.com
  - status: 0
    url: https://developer.regalrexnord.com/docs
  reason: no-developer-program
  state: none
created: '2026-04-19'
description: Regal Rexnord is a US industrial manufacturer and Fortune 1000 company making electric motors, motion control, power transmission and industrial powertrain products. It was formed in 2021 when Regal Beloit combined with Rexnord's Process & Motion Control business.
finops:
- has_sources: true
  method: generated
  name: Regal Rexnord Finops
  primary_unit: ''
  service_category: Industrial
  slug: regal-rexnord-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regal-rexnord.png
layout: provider
modified: '2026-10-06'
name: Regal Rexnord
nav: Providers
network: true
overview: 'Regal Rexnord is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial, Motion Control, Manufacturing, Electric Motors, and Power Transmission.


  Regal Rexnord''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Regal Rexnord Plans Pricing
  plan_count: 1
  slug: regal-rexnord-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Regal Rexnord Rate Limits
  slug: regal-rexnord-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.5
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regal-rexnord/regal-rexnord-2026-06-20T192753.png
security:
- kind: domain-security
  name: Regal Rexnord Domain Security
  slug: regal-rexnord-domain-security
  summary_line: TLSv1.3 · DMARC
slug: regal-rexnord
tags:
- Industrial
- Motion Control
- Manufacturing
- Electric Motors
- Power Transmission
- Industrial Manufacturing
- HVAC
- Power Generation
website: https://www.regalrexnord.com
---
