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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/caleres/security/caleres-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caleres-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.caleres.com
- group: other
  title: ''
  type: Brands
  url: https://www.caleres.com/brands
- group: other
  title: ''
  type: Famous Footwear
  url: https://www.famousfootwear.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Caleres
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caleres
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.caleres.com/
created: '2024-01-01'
description: Caleres is an American footwear company headquartered in Clayton, Missouri, established in 1878 (rebranded from Brown Shoe Company in 2015). It designs, develops, sources, manufactures, and distributes footwear through its Famous Footwear retail segment (approximately 900 U.S. locations) and Brand Portfolio segment which includes Sam Edelman, Stuart Weitzman, Allen Edmonds, Naturalizer, Vionic, LifeStride, Dr. Scholl's, Rykä, Franco Sarto, and Blowfish Malibu. Caleres does not currently publish a public developer API program; integrations are typically handled through B2B EDI and partner channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caleres.png
layout: provider
modified: '2026-04-23'
name: Caleres
nav: Providers
network: true
overview: Caleres is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Footwear, Retail, Consumer Brand, E-Commerce, and Apparel.
press:
- date: ''
  title: Caleres details global footwear business and risks
  url: https://www.stocktitan.net/sec-filings/CAL/10-k-caleres-inc-files-annual-report-c5f2aed40ed8.html
- date: ''
  title: Caleres Partners With Bluecore Across its Portfolio of Brands
  url: https://www.globenewswire.com/news-release/2023/10/11/2758295/0/en/caleres-partners-with-bluecore-across-its-portfolio-of-brands.html
- date: ''
  title: How applied AI boosts business for Caleres, FleetPride, and ...
  url: https://www.linkedin.com/posts/simonlouellet_coveoai-relevance-ecommerce-activity-7331717966339653632-z6CR
- date: ''
  title: Caleres Case Study - Tango Analytics
  url: https://tangoanalytics.com/case-studies/caleres/
- date: ''
  title: Caleres Q4 net sales rise 8.7% to USD 695.06 million, Brand ...
  url: https://www.sahmcapital.com/news/content/caleres-q4-net-sales-rise-87-to-usd-69506-million-brand-portfolio-sales-jump-203-to-usd-36125-million-2026-03-19
random_paper: 15
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caleres/caleres-2026-06-20T173844.png
security:
- kind: domain-security
  name: Caleres Domain Security
  slug: caleres-domain-security
  summary_line: TLSv1.3 · DMARC
slug: caleres
tags:
- Footwear
- Retail
- Consumer Brand
- E-Commerce
- Apparel
- Fashion
website: https://www.caleres.com
---
