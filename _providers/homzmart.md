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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://homzmart.com/blog
- group: auth
  href: https://artifacts.apis.io/homzmart/security/homzmart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homzmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homzmart/security/homzmart-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/homzmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homzmart/security/homzmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homzmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homzmart.com
created: '2026-07-17'
description: Homzmart is a Cairo, Egypt-based online marketplace for furniture, home decor, appliances, and workspace products that connects thousands of local manufacturers, brands, and merchants with consumers across Egypt and the wider MENA region. Founded in 2019 by Mahmoud Ibrahim and Ibrahim Mohamed, the platform lists more than 55,000 products and layers in flexible financing, delivery, and assembly services. Homzmart runs consumer web and mobile storefronts alongside merchant-facing "Sell With Us" and "Homzmart For Business" programs, and has raised roughly $40M in venture funding including a $15M Series A, with 500 Global among its backers. No public developer API program, SDK, or API documentation was found during enrichment; the company publishes a vulnerability-disclosure page and standard trust/policy pages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homzmart.png
layout: provider
modified: '2026-10-06'
name: Homzmart
nav: Providers
network: true
overview: 'Homzmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Furniture, Marketplace, and Home Goods.


  Homzmart''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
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
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homzmart/homzmart-2026-08-07T170311.png
security:
- kind: domain-security
  name: Homzmart Domain Security
  slug: homzmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Homzmart Vulnerability Disclosure
  slug: homzmart-vulnerability-disclosure
  summary_line: Hackerone
slug: homzmart
tags:
- Company
- E-Commerce
- Furniture
- Marketplace
- Home Goods
- Retail
- MENA
- Egypt
website: https://homzmart.com
---
