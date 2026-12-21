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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/conocophillips/plans/conocophillips-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conocophillips-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/conocophillips/rate-limits/conocophillips-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conocophillips-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conocophillips/finops/conocophillips-finops.yml
  title: ''
  type: FinOps
  url: finops/conocophillips-finops.yml
- group: auth
  href: https://artifacts.apis.io/conocophillips/security/conocophillips-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conocophillips-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/conocophillips
- group: company
  title: ''
  type: Website
  url: https://www.conocophillips.com
- group: company
  title: ''
  type: Investor Relations
  url: https://www.conocophillips.com/investors/
- group: start
  title: ''
  type: Vendor Portal
  url: https://vendors.conocophillips.com/
- group: other
  title: ''
  type: Sustainability
  url: https://www.conocophillips.com/sustainability/
- group: company
  title: ''
  type: News
  url: https://www.conocophillips.com/news-media/
- group: company
  title: ''
  type: Careers
  url: https://www.conocophillips.com/careers/
- group: other
  title: ''
  type: Operations
  url: https://www.conocophillips.com/operations/
- group: operate
  title: ''
  type: Contact
  url: https://www.conocophillips.com/about-us/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.conocophillips.com/news-media/archive/
- group: other
  title: ''
  type: ProductPage
  url: https://www.conocophillips.com/operations/lng-technology-licensing/
created: '2026-03-21'
description: ConocoPhillips is a leading global exploration and production company, headquartered in Houston, Texas, that is uniquely equipped to deliver reliable, responsibly produced oil and natural gas. The company operates in more than a dozen countries with conventional and unconventional crude oil, natural gas, LNG, and natural gas liquids assets. ConocoPhillips does not publish public developer APIs; its external digital surface is organized around an investor relations portal, a vendor relations portal (powered by third-party platforms such as GEP and Taulia), an LNG technology and licensing program, and a custom sustainability report builder.
finops:
- has_sources: true
  method: generated
  name: ConocoPhillips Finops
  primary_unit: ''
  service_category: Energy / Oil and Gas
  slug: conocophillips-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conocophillips.png
layout: provider
modified: '2026-07-25'
name: ConocoPhillips
nav: Providers
network: true
overview: 'ConocoPhillips is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Crude Oil, Energy, Exploration and Production, LNG, and Natural Gas.


  ConocoPhillips'' developer surface includes product news, engineering blog, and 13 more developer resources.'
plans:
- name: ConocoPhillips Plans Pricing
  plan_count: 1
  slug: conocophillips-plans-pricing
press:
- date: ''
  title: Schlumberger Announces Deployment of Reservoir ...
  url: https://www.slb.com/newsroom/press-release/2022/pr-2022-03-07-conocophillips-delfi
- date: ''
  title: Digitizing our business
  url: https://www.conocophillips.com/what-we-do/innovation-and-technology/digitizing-our-business/
- date: ''
  title: 'ConocoPhillips'' AI Strategy: Analysis of Dominance in Oil, ...'
  url: https://www.klover.ai/conocophillips-ai-strategy-analysis-of-dominance-in-oil-gas/
- date: ''
  title: 'NEWS RELEASE: ConocoPhillips to hold first-quarter ...'
  url: https://www.facebook.com/conocophillips/posts/news-release-conocophillips-to-hold-first-quarter-earnings-conference-call-on-th/1374676998027207/
- date: ''
  title: 'ConocoPhillips: Market Strategy and AI Energy Demand'
  url: https://www.monexa.ai/blog/conocophillips-market-strategy-ai-demand-marathon--COP-2025-02-18
random_paper: 30
rate_limits:
- limit_count: 1
  name: ConocoPhillips Rate Limits
  slug: conocophillips-rate-limits
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conocophillips/conocophillips-2026-06-20T174908.png
security:
- kind: domain-security
  name: ConocoPhillips Domain Security
  slug: conocophillips-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conocophillips
tags:
- Crude Oil
- Energy
- Exploration and Production
- LNG
- Natural Gas
- Oil and Gas
- Sustainability
- Upstream
- Vendor Portal
- Fortune 100
website: https://www.conocophillips.com
---
