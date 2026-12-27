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
- description: 'CF Industries exchanges orders, shipments, and invoices with distributors, rail carriers, and industrial customers through traditional EDI transactions and private B2B integrations rather than public '
  name: CF Industries EDI / B2B Supply Chain
  slug: cf-edi-b2b
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/cf-industries-holdings/plans/cf-industries-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cf-industries-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cf-industries-holdings/rate-limits/cf-industries-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cf-industries-holdings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cf-industries-holdings/finops/cf-industries-holdings-finops.yml
  title: ''
  type: FinOps
  url: finops/cf-industries-holdings-finops.yml
- group: auth
  href: https://artifacts.apis.io/cf-industries-holdings/security/cf-industries-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cf-industries-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cf-industries
- group: company
  title: ''
  type: Website
  url: https://www.cfindustries.com/
- group: company
  title: ''
  type: About
  url: https://www.cfindustries.com/about-us
- group: other
  title: ''
  type: WhatWeDo
  url: https://www.cfindustries.com/what-we-do
- group: other
  title: ''
  type: Products
  url: https://www.cfindustries.com/products
- group: company
  title: ''
  type: Investors
  url: https://www.cfindustries.com/investors
- group: company
  title: ''
  type: Newsroom
  url: https://www.cfindustries.com/newsroom
- group: other
  title: ''
  type: Sustainability
  url: https://www.cfindustries.com/sustainability
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/CF_Industries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cfindustries.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/cf-industries-holdings/privacy/cf-industries-holdings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cf-industries-holdings-privacy-policy.yml
created: '2026-03-23'
description: CF Industries Holdings is a Fortune 500 American manufacturer and distributor of nitrogen-based fertilizers (ammonia, urea, ammonium nitrate, UAN) and clean-energy products serving agricultural and industrial customers worldwide. CF operates one of the largest global ammonia production networks and is scaling clean (blue and green) ammonia for low-carbon energy. CF does not publish a public developer API program; programmatic data access is limited to investor-relations SEC filings feeds, press/news RSS, and partner EDI/B2B integrations with agricultural distributors, rail, terminal, and industrial customers.
finops:
- has_sources: true
  method: generated
  name: CF Industries Holdings Finops
  primary_unit: ''
  service_category: Manufacturing / Fertilizer
  slug: cf-industries-holdings-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cf-industries-holdings.png
layout: provider
modified: '2026-07-25'
name: CF Industries Holdings
nav: Providers
network: true
overview: CF Industries Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Ammonia, Chemicals, Clean Energy, and Fertilizer.
plans:
- name: CF Industries Holdings Plans Pricing
  plan_count: 1
  slug: cf-industries-holdings-plans-pricing
press:
- date: ''
  title: CF Industries Holdings, Inc. (CF) Presents at 21st Annual ...
  url: https://seekingalpha.com/article/4903814-cf-industries-holdings-inc-cf-presents-at-21st-annual-global-farm-to-market-conference
- date: ''
  title: CF Industries Reports Q1 2026 Earnings $615M $983M ...
  url: https://www.linkedin.com/posts/cf-industries_q1-earningspdf-activity-7460063535046373376-YhDK
- date: ''
  title: CF Industries Holdings, Inc. — AI Adoption Tracker
  url: https://wiresift.com/ai-adoption/cf
- date: ''
  title: 'CF Industries: A Leading Global Manufacturer of Hydrogen ...'
  url: https://www.cfindustries.com/
- date: ''
  title: CF Industries and NextEra Energy Resources announce a ...
  url: https://www.prnewswire.com/news-releases/cf-industries-and-nextera-energy-resources-announce-a-memorandum-of-understanding-for-a-green-hydrogen-project-in-oklahoma-to-support-decarbonization-of-the-agriculture-supply-chain-301806063.html
random_paper: 5
rate_limits:
- limit_count: 1
  name: CF Industries Holdings Rate Limits
  slug: cf-industries-holdings-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cf-industries-holdings/cf-industries-holdings-2026-06-20T174146.png
security:
- kind: domain-security
  name: CF Industries Holdings Domain Security
  slug: cf-industries-holdings-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cf-industries-holdings
tags:
- Agriculture
- Ammonia
- Chemicals
- Clean Energy
- Fertilizer
- Fortune 500
- Hydrogen
- Investor Relations
- Low-Carbon
- Manufacturing
- Nitrogen
- Supply Chain
website: https://www.cfindustries.com/
---
