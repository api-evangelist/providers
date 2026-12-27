---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
artifact_total: 5
collections:
- collection_type: open
  name: Firefly Aerospace
  slug: open-firefly-aerospace
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://fireflyspace.com/feed/
- group: auth
  href: https://artifacts.apis.io/firefly-aerospace/security/firefly-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firefly-aerospace-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firefly-aerospace
- group: company
  title: ''
  type: Website
  url: https://fireflyspace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fireflyspace.com/wp-content/uploads/2025/07/Alpha-PUG-5.2.pdf
- group: commercial
  href: https://artifacts.apis.io/firefly-aerospace/plans/firefly-aerospace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firefly-aerospace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/firefly-aerospace/rate-limits/firefly-aerospace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firefly-aerospace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firefly-aerospace/finops/firefly-aerospace-finops.yml
  title: ''
  type: FinOps
  url: finops/firefly-aerospace-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fireflyspace.com/news/
- group: other
  title: ''
  type: ProductPage
  url: https://fireflyspace.com/alpha/
- group: other
  title: ''
  type: ProductPage
  url: https://fireflyspace.com/eclipse/
- group: other
  title: ''
  type: ProductPage
  url: https://fireflyspace.com/blue-ghost/
- group: other
  title: ''
  type: ProductPage
  url: https://fireflyspace.com/elytra/
created: '2026-06-20'
description: Firefly Aerospace is an end-to-end space transportation company building the Alpha small-lift rocket, the Eclipse (formerly MLV) medium-lift vehicle, the Blue Ghost lunar lander, and the Elytra orbital vehicle (with the Ocula lunar imaging service). Firefly sells launch, lunar delivery, and on-orbit services through sales and payload-user-guide channels; it does not publish a public developer API.
finops:
- has_sources: true
  method: generated
  name: Firefly Aerospace Finops
  primary_unit: ''
  service_category: Space and Launch Services
  slug: firefly-aerospace-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firefly-aerospace.png
layout: provider
modified: '2026-10-06'
name: Firefly Aerospace
nav: Providers
network: true
overview: 'Firefly Aerospace publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Space, Aerospace, Launches, Lunar, and Spacecraft.


  Firefly Aerospace''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Firefly Aerospace Plans Pricing
  plan_count: 0
  slug: firefly-aerospace-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Firefly Aerospace Rate Limits
  slug: firefly-aerospace-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/firefly-aerospace/firefly-aerospace-2026-06-20T181231.png
security:
- kind: domain-security
  name: Firefly Aerospace Domain Security
  slug: firefly-aerospace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: firefly-aerospace
tags:
- Space
- Aerospace
- Launches
- Lunar
- Spacecraft
website: https://fireflyspace.com/
---
