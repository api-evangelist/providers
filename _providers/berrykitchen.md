---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://berrykitchen.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.showstoppersalon.com/pages/plan-your-tour/ — a different registrable domain (berrykitchen.com -> showstoppersalon.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://berrykitchen.com
- group: auth
  href: https://artifacts.apis.io/berrykitchen/security/berrykitchen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berrykitchen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/berrykitchen/llms/berrykitchen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/berrykitchen-llms.txt
- group: other
  title: East Ventures portfolio profile
  type: CompanyProfile
  url: https://east.vc/portfolio/berrykitchen
- group: other
  title: e27 startup profile
  type: CompanyProfile
  url: https://e27.co/startups/berrykitchen/
created: '2026-07-17'
description: BerryKitchen (Berry Kitchen) was an Indonesian online catering and prepared-meal company founded in Jakarta in 2012 by Cynthia Tenggara. It took online orders for lunch boxes and bento meals aimed at office workers across Jabodetabek, and ran the full chain itself - supplier sourcing, cooking, packaging and last-mile delivery - rather than acting as a marketplace. It was backed by East Ventures and 500 Startups (now 500 Global) and was acquired by Yummy Corp in 2019, with the team folded into Yummy Corp's Yummybox unit and the founder subsequently exiting. BerryKitchen never published a public API, developer portal or SDKs, and its domain is no longer operated by the company, so this profile is catalogued for historical and VC portfolio-graph purposes only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/berrykitchen.png
layout: provider
modified: '2026-07-20'
name: BerryKitchen
nav: Providers
network: true
overview: BerryKitchen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Catering, Food Delivery, and E-Commerce.
random_paper: 10
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/berrykitchen/berrykitchen-2026-07-25T202748.png
security:
- kind: domain-security
  name: BerryKitchen Domain Security
  slug: berrykitchen-domain-security
  summary_line: TLSv1.3
slug: berrykitchen
tags:
- Company
- Food and Beverage
- Catering
- Food Delivery
- E-Commerce
- Indonesia
- Southeast Asia
- Acquired
website: https://berrykitchen.com
---
