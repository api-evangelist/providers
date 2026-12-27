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
api_count: 2
apis:
- description: 'Bunge operates customer-facing portals for industrial and food-service customers to manage orders, contracts, shipment tracking, and account information for oilseed, grain, and oil product purchases. '
  name: Bunge Customer Portal
  slug: bunge-customer-portal
- description: Bunge operates digital tools for grain origination relationships with farmers, enabling contract management, pricing, scale-ticket access, and settlement information for delivered grain. Access is res
  name: Bunge Farmer Portal
  slug: bunge-farmer-portal
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/bunge/security/bunge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunge-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bunge
- group: company
  title: ''
  type: Website
  url: https://www.bunge.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.bunge.com/
- group: other
  title: ''
  type: Sustainability
  url: https://www.bunge.com/sustainability
created: '2026-05-05'
description: Bunge Global SA is a multinational agribusiness and food company connecting farmers to consumers by sourcing, processing, and supplying oilseed and grain products. Operates across grain origination, oilseed processing, refined and specialty oils, milling, sugarcane and biofuel production, and fertilizer sales. In 2025 Bunge completed its merger with Viterra to create a major global agricultural trading and processing platform.
features:
- description: Sourcing oilseeds and grains from major growing regions worldwide.
  name: Grain Origination
- description: Crushing oilseeds to produce meal for livestock and oil for food and biofuels.
  name: Oilseed Processing
- description: Manufacturing bottled oils, margarines, and food-service oil products.
  name: Refined and Specialty Oils
- description: Wheat, corn, and rice milling for food and industrial customers.
  name: Milling
- description: Sugarcane processing for sugar and ethanol biofuel production.
  name: Sugar and Bioenergy
- description: Manufacturing and distributing fertilizer to South American farmers.
  name: Fertilizer
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bunge.png
integrations:
- description: 2025 merger combining Bunge and Viterra global grain trading operations.
  name: Viterra
- description: Subsidiary specialty oils and fats manufacturer for food industry.
  name: IOI Loders Croklaan
- description: Subsidiary supporting oilseed processing operations.
  name: Central Soya
- description: Specialty fats and margarine subsidiary.
  name: Walter Rau
layout: provider
modified: '2026-05-16'
name: Bunge
nav: Providers
network: true
overview: Bunge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agribusiness, Food, Manufacturing, Commodities, and Oilseeds.
random_paper: 9
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bunge/bunge-2026-06-20T173759.png
security:
- kind: domain-security
  name: Bunge Domain Security
  slug: bunge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunge
tags:
- Agribusiness
- Food
- Manufacturing
- Commodities
- Oilseeds
- Grain
- Biofuels
use_cases:
- description: Supplying food manufacturers with vegetable oils, flour, and ingredients.
  name: Food Manufacturing Supply
- description: Providing oilseed meal to livestock and poultry feed producers.
  name: Animal Feed Supply
- description: Supplying oilseed-derived feedstock to biodiesel and renewable diesel producers.
  name: Biofuel Feedstock
- description: Trading grains globally between origin and destination markets.
  name: Grain Trading
- description: Bottled oils, margarines, and shortenings sold via retail brands.
  name: Consumer Cooking Oils
website: https://www.bunge.com/
---
