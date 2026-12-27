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
  href: https://artifacts.apis.io/tractable/security/tractable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tractable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tractable.ai
- group: company
  title: ''
  type: About
  url: https://tractable.ai/en/about
- group: other
  title: ''
  type: Products
  url: https://tractable.ai/en/products
- group: other
  title: ''
  type: Solutions
  url: https://tractable.ai/en/solutions
- group: other
  title: ''
  type: Insurers
  url: https://tractable.ai/en/insurers
- group: other
  title: ''
  type: PropertyProducts
  url: https://tractable.ai/en/products/property
- group: other
  title: ''
  type: Dealerships
  url: https://tractable.ai/en/dealerships
- group: other
  title: ''
  type: Repairers
  url: https://tractable.ai/en/repairers
- group: other
  title: ''
  type: Recyclers
  url: https://tractable.ai/en/recyclers
- group: other
  title: ''
  type: FleetAndRentals
  url: https://tractable.ai/en/fleet-rentals
- group: other
  title: ''
  type: CaseStudies
  url: https://tractable.ai/en/case-studies
- group: company
  title: ''
  type: News
  url: https://tractable.ai/news
- group: company
  title: ''
  type: Press
  url: https://tractable.ai/press
- group: company
  title: ''
  type: Careers
  url: https://tractable.ai/en/careers
- group: operate
  title: ''
  type: Contact
  url: https://tractable.ai/en/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tractable
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tractableai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@tractableai
- group: company
  title: ''
  type: Blog
  url: https://tractable.ai/feed/
created: '2026-05-24'
description: Tractable is a London-headquartered artificial intelligence company founded in 2014 by Alexandre Dalyac, Razvan Ranca, and Adrien Cohen that applies computer vision and deep learning to automate visual damage assessment for auto and property insurance claims. The platform analyzes photos of vehicles and buildings down to the pixel to produce accident first-notice- of-loss (FNOL) triage decisions, AI-generated preliminary repair estimates, automated claim review for fraud and consistency, subrogation packet analysis, and property repair-cost estimation and underwriting condition assessment. Tractable's flagship offerings include Auto Estimator, Auto Damage Appraiser, Auto Salvage, Property Estimator, Property Underwriter, and the LumaScanner fixed-operations vehicle scanning product. The company serves insurers, dealerships, repair networks, recyclers, and fleet and rental operators including GEICO, Aviva, Mitchell, Tokio Marine, Admiral, Sompo, Aioi Nissay Dowa, and LKQ. Tractable
  reached unicorn status in June 2021 and secured a $65M investment from SoftBank Vision Fund 2 in July 2023, scaling to over 300 employees across offices in London, Warsaw, Paris, Milan, Spain, Romania, New York, Toronto, Tokyo, and Bangkok. The product is delivered through flexible desktop and API integrations with FNOL, estimatics, and claim review systems, but the developer surface is gated to enterprise partners — there is no public developer portal, self-service API key, OpenAPI specification, SDK release, or open-source repository, and no publicly published authentication, endpoint, pricing, or rate-limit documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tractable.png
layout: provider
modified: '2026-05-24'
name: Tractable
nav: Providers
network: true
overview: 'Tractable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Claims, Auto Insurance, and Property Insurance.


  Tractable''s developer surface includes product news, YouTube channel, engineering blog, and 17 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 16.6
      score: 0.9
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.11
  coverage:
    artifact_dirs: 5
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tractable/tractable-2026-06-20T195521.png
security:
- kind: domain-security
  name: Tractable Domain Security
  slug: tractable-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tractable
tags:
- Insurance
- Insurtech
- Claims
- Auto Insurance
- Property Insurance
- Computer Vision
- Deep Learning
- Artificial Intelligence
- Damage Assessment
- FNOL
- Subrogation
- Underwriting
- Vehicle Inspection
- Fleet Management
- Salvage
website: https://tractable.ai
---
