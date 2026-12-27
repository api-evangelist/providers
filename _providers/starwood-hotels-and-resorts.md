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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Starwood Hotels and Resorts Agentic Access
  operation_count: 3
  slug: starwood-hotels-and-resorts-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: The Starwood Preferred Guest (SPG) Loyalty API provided programmatic access to the SPG loyalty program, enabling partners to query member point balances, redeem Starpoints, look up member status and t
  name: SPG Loyalty API
  slug: spg-loyalty-api
- description: The Starwood Property Data API provided detailed information about individual hotel properties including room types, amenities, dining options, meeting and event spaces, photos, geo-coordinates, and c
  name: Property Data API
  slug: property-data-api
- baseURL: https://www.starwoodhotels.com/api
  baseurl_source: declared
  description: Rate and availability operations
  name: Starwood Hotels and Resorts Availability API
  slug: starwood-hotels-and-resorts-availability-api
- baseURL: https://www.starwoodhotels.com/api
  baseurl_source: declared
  description: Hotel search and property operations
  name: Starwood Hotels and Resorts Hotels API
  slug: starwood-hotels-and-resorts-hotels-api
- baseURL: https://www.starwoodhotels.com/api
  baseurl_source: declared
  description: Property detail operations
  name: Starwood Hotels and Resorts Properties API
  slug: starwood-hotels-and-resorts-properties-api
artifact_total: 20
collections:
- collection_type: open
  name: Starwood Hotel Search API
  slug: open-starwood-hotel-search
- collection_type: open
  name: Starwood Hotel Search Availability API
  slug: open-starwood-hotels-and-resorts-availability-api
- collection_type: open
  name: Starwood Hotel Search Availability Hotels API
  slug: open-starwood-hotels-and-resorts-hotels-api
- collection_type: open
  name: Starwood Hotel Search Availability Properties API
  slug: open-starwood-hotels-and-resorts-properties-api
common:
- group: commercial
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/plans/starwood-hotels-and-resorts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starwood-hotels-and-resorts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/rate-limits/starwood-hotels-and-resorts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/starwood-hotels-and-resorts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/finops/starwood-hotels-and-resorts-finops.yml
  title: ''
  type: FinOps
  url: finops/starwood-hotels-and-resorts-finops.yml
- group: agent
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/agentic-access/starwood-hotels-and-resorts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/starwood-hotels-and-resorts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/security/starwood-hotels-and-resorts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starwood-hotels-and-resorts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.starwoodhotels.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/StayExpert/starwood
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/starwoodhotels
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/starwood
- group: company
  title: ''
  type: Blog
  url: https://www.starwoodhotels.com/corporate/
- group: other
  title: ''
  type: Acquisition
  url: https://marriott.gcs-web.com/news-releases/news-release-details/marriott-international-completes-acquisition-starwood-hotels
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starwoodhotels.com/corporate/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starwoodhotels.com/corporate/privacy.html
- group: docs
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/openapi/_original/starwood-hotel-search-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/starwood-hotel-search-openapi.yml
- group: docs
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/json-schema/starwood-hotel-search-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/starwood-hotel-search-schema.json
- group: design
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/json-structure/starwood-hotel-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/starwood-hotel-structure.json
- group: design
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/json-ld/starwood-hotels-and-resorts-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starwood-hotels-and-resorts-context.jsonld
- group: design
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/vocabulary/starwood-hotels-and-resorts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starwood-hotels-and-resorts-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/starwood-hotels-and-resorts/rules/starwood-hotels-and-resorts-rules.yml
  title: ''
  type: SpectralRules
  url: rules/starwood-hotels-and-resorts-rules.yml
description: Starwood Hotels & Resorts Worldwide was a global hotel and leisure company headquartered in Stamford, Connecticut. Prior to its acquisition by Marriott International in September 2016, Starwood operated and franchised hotels, resorts, and residences under iconic brands including Sheraton, Westin, W Hotels, St. Regis, Le Méridien, Four Points, Tribute Portfolio, Design Hotels, Element, and Aloft. The company also operated the Starwood Preferred Guest (SPG) loyalty program, which was later merged into Marriott Bonvoy. At the time of acquisition, Starwood managed over 1,300 properties in approximately 100 countries. Starwood exposed APIs for hotel search, property data, and loyalty program integration that were consumed by travel platforms and partners.
examples:
- key_count: 2
  name: Starwood Search Hotels Example
  slug: starwood-search-hotels-example
finops:
- has_sources: true
  method: generated
  name: Starwood Hotels and Resorts Finops
  primary_unit: ''
  service_category: Hospitality / Hotels
  slug: starwood-hotels-and-resorts-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/starwood-hotels-and-resorts.png
json_schemas:
- name: Hotel
  property_count: 21
  slug: starwood-hotel-search
json_structures:
- name: Starwood Hotel Structure
  property_count: 0
  slug: starwood-hotel-structure
jsonld:
- class_count: 23
  name: Starwood Hotels And Resorts Context
  property_count: 8
  slug: starwood-hotels-and-resorts-context
layout: provider
modified: '2026-09-16'
name: Starwood Hotels and Resorts
nav: Providers
network: true
overview: 'Starwood Hotels and Resorts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Availability API, Hotels API, Properties API, and 2 more. Tagged areas include Hotels, Travel, Hospitality, Loyalty, and Rewards.


  The Starwood Hotels and Resorts catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Starwood Hotels and Resorts'' developer surface includes engineering blog and 18 more developer resources.'
plans:
- name: Starwood Hotels and Resorts Plans Pricing
  plan_count: 1
  slug: starwood-hotels-and-resorts-plans-pricing
press:
- date: ''
  title: 'Document 4 - file: exhibit991-pressreleasexan.htm'
  url: https://www.sec.gov/Archives/edgar/data/1524358/000152435826000004/exhibit991-pressreleasexan.htm
- date: ''
  title: SH HOTELS & RESORTS BECOMES STARWOOD ...
  url: https://www.prnewswire.com/news-releases/sh-hotels--resorts-becomes-starwood-hotels-marking-a-decade-of-transformation-and-growth-302392494.html
- date: ''
  title: Starwood Hotels Return and Expansion
  url: https://www.facebook.com/groups/marriottmy/posts/4046549028966977/
- date: ''
  title: Starwood Hotels new logo and its future under Barry ...
  url: https://www.linkedin.com/posts/ivin-oommen-0a1a58173_the-official-new-logo-of-starwood-hotels-activity-7303608764274778113-PTy_
- date: ''
  title: CT-STARWOOD-HOTELS | Business Wire - Via Ritzau
  url: https://via.ritzau.dk/pressemeddelelse/3177140/ct-starwood-hotels?publisherId=90456
random_paper: 6
rate_limits:
- limit_count: 1
  name: Starwood Hotels and Resorts Rate Limits
  slug: starwood-hotels-and-resorts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Starwood Hotels and Resorts — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: starwood-hotels-and-resorts-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Starwood Hotels and Resorts API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 9
  slug: starwood-hotels-and-resorts-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 58.6
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/starwood-hotels-and-resorts/starwood-hotels-and-resorts-2026-06-20T194521.png
security:
- kind: domain-security
  name: Starwood Hotels and Resorts Domain Security
  slug: starwood-hotels-and-resorts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: starwood-hotels-and-resorts
tags:
- Hotels
- Travel
- Hospitality
- Loyalty
- Rewards
- Content
website: https://www.starwoodhotels.com
---
