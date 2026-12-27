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
  href: https://artifacts.apis.io/moog/plans/moog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moog-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moog/rate-limits/moog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moog-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moog/finops/moog-finops.yml
  title: ''
  type: FinOps
  url: finops/moog-finops.yml
- group: auth
  href: https://artifacts.apis.io/moog/security/moog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moog.com
- group: company
  title: ''
  type: About
  url: https://www.moog.com/company.html
- group: operate
  title: ''
  type: Contact
  url: https://www.moog.com/contact.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moog-inc-
created: '2026-04-28'
description: Moog Inc. is a worldwide designer, manufacturer, and integrator of precision motion and fluid control products and solutions for aerospace, defense, industrial, and medical applications. Product divisions include actuation, motion systems, motors, propulsion, valves, aerospace components, and defense systems. Moog does not currently publish a public developer API or developer portal.
finops:
- has_sources: true
  method: generated
  name: Moog Finops
  primary_unit: ''
  service_category: Aerospace / Industrial Motion Control
  slug: moog-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moog.png
layout: provider
modified: '2026-07-25'
name: Moog
nav: Providers
network: true
overview: Moog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Defense, Industrial, Medical, and Motion Control.
plans:
- name: Moog Plans Pricing
  plan_count: 1
  slug: moog-plans-pricing
press:
- date: ''
  title: Moog Now Accepting Orders for Software Development ...
  url: https://spacenews.com/moog-now-accepting-orders-for-software-development-units-for-new-high-speed-space-computers/
- date: ''
  title: Marquis Who's Who Recognizes Guillaume J. Moog, PhD ...
  url: https://www.24-7pressrelease.com/press-release/509273/marquis-whos-who-recognizes-guillaume-j-moog-phd-for-pioneering-contributions-in-data-science-and-artificial-intelligence
- date: ''
  title: Moog Inc. Announces Acquisition of Data Collection Limited
  url: https://www.linkedin.com/posts/moogaircraft_moog-inc-announces-acquisition-of-data-collection-activity-7127648510010617857--mOY
- date: ''
  title: Moog and Unibap AB to collaborate on Artificial ...
  url: https://www.moog.com/news/operating-group-news/2019/Moog-UnibapAB-Collaboration.html
- date: ''
  title: Moog to Share Innovations in Advanced Spacecraft ...
  url: https://www.moog.com/news/operating-group-news/2025/moog-advanced-space-computing-at-satellite-2025-conference.html
random_paper: 34
rate_limits:
- limit_count: 1
  name: Moog Rate Limits
  slug: moog-rate-limits
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moog/moog-2026-06-20T185758.png
security:
- kind: domain-security
  name: Moog Domain Security
  slug: moog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moog
tags:
- Aerospace
- Defense
- Industrial
- Medical
- Motion Control
- Precision Motion
- Fortune 1000
website: https://www.moog.com
---
