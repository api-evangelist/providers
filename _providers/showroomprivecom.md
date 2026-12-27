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
  href: https://artifacts.apis.io/showroomprivecom/security/showroomprivecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/showroomprivecom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.showroomprive.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.showroomprive.com/politique_confidentialite.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.showroomprive.com/contratcgv.aspx
- group: commercial
  href: https://artifacts.apis.io/showroomprivecom/terms/showroomprivecom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/showroomprivecom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/showroomprivecom/privacy/showroomprivecom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/showroomprivecom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/showroomprivecom/eligibility/showroomprivecom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/showroomprivecom-eligibility.yml
created: '2026-07-17'
description: Showroomprive.com is a French online private-sales (flash-sales) e-commerce platform operated by Showroomprive.com SAS, a subsidiary of SRP Groupe SA, based in La Plaine Saint-Denis. It sells discounted apparel, beauty, home, sports, and travel products from major brands, and also runs a third-party seller marketplace. The company exposes a private marketplace / seller API reached through partner onboarding and surfaced by third-party integration platforms such as ChannelEngine and Commercium, but it publishes no public developer portal, API documentation, or OpenAPI. Added to the API Evangelist network as an Accel portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/showroomprivecom.png
layout: provider
modified: '2026-07-21'
name: Showroomprive.com
nav: Providers
network: true
overview: Showroomprive.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Retail, and Marketplace.
random_paper: 3
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/showroomprivecom/showroomprivecom-2026-09-02T155343.png
security:
- kind: domain-security
  name: Showroomprive.com Domain Security
  slug: showroomprivecom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: showroomprivecom
tags:
- Company
- Consumer
- E-Commerce
- Retail
- Marketplace
- Fashion
- Flash Sales
- France
website: http://www.showroomprive.com
---
