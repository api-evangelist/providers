---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/brumby/security/brumby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brumby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brumby.com/
- group: company
  title: ''
  type: Blog
  url: https://brumby.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brumby.com/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://brumby.com/contact.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brumbyhq
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=61582429381197
- group: other
  href: https://artifacts.apis.io/brumby/privacy/brumby-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brumby-privacy-policy.yml
created: '2026-07-17'
description: Brumby (formerly GrazeMate) is a Y Combinator-backed (W2026) precision-grazing company based in Sydney, Australia, building an autonomous drone toolkit for cattle ranchers. Brumby drones plan routes and move herds with gentle, AI-guided pressure, fly scheduled monitoring missions that locate and count every animal, measure standing dry-matter pasture biomass from the air, and inspect water troughs, tanks and fences on every flight — all managed from a single phone app that works online or in a local base-station mode without connectivity. The company is running pilot programs and does not yet publish a public API, developer portal, or documentation; this profile is a company lead maintained in the API Evangelist network.
image: https://brumby.com/assets/media/hero-poster.webp
layout: provider
modified: '2026-07-18'
name: Brumby
nav: Providers
network: true
overview: 'Brumby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Precision Agriculture, Livestock, and Cattle.


  Brumby''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brumby/brumby-2026-07-25T204002.png
security:
- kind: domain-security
  name: Brumby Domain Security
  slug: brumby-domain-security
  summary_line: TLSv1.3
slug: brumby
tags:
- Company
- Agriculture
- Precision Agriculture
- Livestock
- Cattle
- Drones
- Robotics
- Artificial Intelligence
- Remote Sensing
- Y Combinator
website: https://brumby.com/
---
