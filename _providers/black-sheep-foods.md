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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/black-sheep-foods/security/black-sheep-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/black-sheep-foods-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/black-sheep-foods/well-known/black-sheep-foods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/black-sheep-foods-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://blacksheepfoods.com/
- group: company
  title: ''
  type: Blog
  url: https://blacksheepfoods.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blacksheepfoods.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blacksheepfoods.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/black-sheep-foods/terms/black-sheep-foods-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/black-sheep-foods-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/black-sheep-foods/privacy/black-sheep-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/black-sheep-foods-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/black-sheep-foods/eligibility/black-sheep-foods-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/black-sheep-foods-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/black-sheep-foods/data-license/black-sheep-foods-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/black-sheep-foods-data-license.yml
created: '2026-07-17'
description: Black Sheep Foods is a San Francisco food-technology company making plant-based meat that targets the flavors and textures of premium and heritage animal proteins — starting with its signature meat-free lamb, plus steak bites, built on a proprietary pea-protein DualTexture blend. Originally launched as a restaurant and retail brand (served at Bay Area restaurants and sold as vegan ground lamb), the company has increasingly positioned itself as a B2B ingredient supplier, licensing its DualTexture protein platform for hybrid and fully plant-based meat products. It is venture-backed (investors include Bessemer Venture Partners and AgFunder) and pitches a sustainability story of far lower land, water, and greenhouse-gas footprint than conventionally raised lamb. This is a consumer/ ingredient food-tech business with no first-party public developer API; its web presence runs on Shopify.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/black-sheep-foods.png
layout: provider
modified: '2026-07-18'
name: Black Sheep Foods
nav: Providers
network: true
overview: 'Black Sheep Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Food Technology, Plant-Based Meat, and Alternative Protein.


  Black Sheep Foods'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/black-sheep-foods/black-sheep-foods-2026-08-07T162610.png
security:
- kind: domain-security
  name: Black Sheep Foods Domain Security
  slug: black-sheep-foods-domain-security
  summary_line: TLSv1.3 · HSTS
slug: black-sheep-foods
tags:
- Company
- Deep Tech
- Food Technology
- Plant-Based Meat
- Alternative Protein
- Food and Beverage
- Consumer Packaged Goods
- Sustainability
website: https://blacksheepfoods.com/
---
