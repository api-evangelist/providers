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
- description: DRiV, a Tenneco company, provides digital parts catalog and vehicle fitment lookup capabilities for its portfolio of more than 30 aftermarket brands including Monroe, Champion, Walker, and Fel-Pro.
  name: DRiV Parts Catalog API
  slug: driv-parts-catalog
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/tenneco/plans/tenneco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenneco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tenneco/rate-limits/tenneco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tenneco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tenneco/finops/tenneco-finops.yml
  title: ''
  type: FinOps
  url: finops/tenneco-finops.yml
- group: auth
  href: https://artifacts.apis.io/tenneco/security/tenneco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenneco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tenneco
- group: company
  title: ''
  type: Website
  url: https://www.tenneco.com/
- group: company
  title: ''
  type: About
  url: https://www.tenneco.com/about-us
- group: company
  title: ''
  type: News
  url: https://www.tenneco.com/news-and-features/newsroom
- group: other
  title: ''
  type: Solutions
  url: https://www.tenneco.com/solutions
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/tenneco/refs/heads/main/vocabulary/tenneco-vocabulary.yml
created: '2026-05-03'
description: Tenneco is a global manufacturer of automotive components and systems, including clean air, powertrain, and ride performance systems for OEM and aftermarket markets. Through its DRiV aftermarket division, Tenneco serves mechanics, distributors, and retailers with digital catalog and parts lookup capabilities.
finops:
- has_sources: false
  method: generated
  name: Tenneco Finops
  primary_unit: request
  service_category: API
  slug: tenneco-finops
  template: true
image: https://www.tenneco.com/wp-content/uploads/2021/10/tenneco-logo.png
jsonld:
- class_count: 6
  name: Tenneco Context
  property_count: 10
  slug: tenneco-context
layout: provider
modified: '2026-05-03'
name: Tenneco
nav: Providers
network: true
overview: 'Tenneco is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aftermarket, Automotive, Emissions Control, Manufacturing, and Powertrain.


  The Tenneco catalog on APIs.io includes 1 JSON-LD context.


  Tenneco''s developer surface includes product news and 9 more developer resources.'
plans:
- name: Tenneco Plans Pricing
  plan_count: 3
  slug: tenneco-plans-pricing
press:
- date: ''
  title: Tenneco Goes Live on QAD Adaptive, Accelerating ...
  url: https://www.businesswire.com/news/home/20260113650509/en/Tenneco-Goes-Live-on-QAD-Adaptive-Accelerating-Manufacturing-Operations-Modernization-Across-Global-Operations
- date: ''
  title: Tenneco to Be Acquired by Apollo Funds
  url: https://www.prnewswire.com/news-releases/tenneco-to-be-acquired-by-apollo-funds-301488183.html
- date: ''
  title: How Tenneco is navigating the agentic AI frontier in ...
  url: https://cpostrategy.media/blog/2026/05/01/how-tenneco-is-navigating-the-agentic-ai-frontier-in-procurement/
- date: ''
  title: Tenneco Announces Strategic Investment to Accelerate ...
  url: https://www.thecanadianpressnews.ca/globenewswire_press_releases/tenneco-announces-strategic-investment-to-accelerate-growth/article_9ada09dc-e262-5fcd-b062-fff445f8d613.html
- date: ''
  title: Winning at this level takes partners you trust. We' ...
  url: https://www.linkedin.com/posts/tenneco_winning-at-this-level-takes-partners-you-activity-7420103720606175232-MQsC
random_paper: 28
rate_limits:
- limit_count: 5
  name: Tenneco Rate Limits
  slug: tenneco-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 7.1
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenneco/tenneco-2026-06-20T195115.png
security:
- kind: domain-security
  name: Tenneco Domain Security
  slug: tenneco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tenneco
tags:
- Aftermarket
- Automotive
- Emissions Control
- Manufacturing
- Powertrain
- Ride Performance
- Fortune 500
website: https://www.tenneco.com/
---
