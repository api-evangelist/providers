---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 3
apis:
- description: The Rome2Rio Search API returns multi-modal door-to-door travel routes between any origin and destination worldwide. Given origin and destination as place names or coordinates, it returns a ranked lis
  name: Rome2Rio Search API
  slug: search
- description: 'The Rome2Rio Autocomplete API provides place-name suggestions as a user types, returning a ranked list of matching locations (cities, airports, train stations, addresses) that can be passed as origin '
  name: Rome2Rio Autocomplete API
  slug: autocomplete
- description: The Rome2Rio Geocode API resolves a place-name or address string to a canonical Rome2Rio place record with geographic coordinates, place type, and country, enabling precise origin and destination inpu
  name: Rome2Rio Geocode API
  slug: geocode
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/rome2rio/llms/rome2rio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rome2rio-llms.txt
- group: other
  href: https://artifacts.apis.io/rome2rio/hosts/rome2rio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rome2rio-hosts.yml
- group: other
  href: https://artifacts.apis.io/rome2rio/vendors/rome2rio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rome2rio-vendors.yml
- group: build
  href: https://artifacts.apis.io/rome2rio/packages/rome2rio-packages.yml
  title: ''
  type: SDKs
  url: packages/rome2rio-packages.yml
- group: build
  href: https://artifacts.apis.io/rome2rio/packages/rome2rio-packages.yml
  title: ''
  type: Packages
  url: packages/rome2rio-packages.yml
- group: commercial
  href: https://artifacts.apis.io/rome2rio/plans/rome2rio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rome2rio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rome2rio/rate-limits/rome2rio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rome2rio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rome2rio/finops/rome2rio-finops.yml
  title: ''
  type: FinOps
  url: finops/rome2rio-finops.yml
- group: auth
  href: https://artifacts.apis.io/rome2rio/security/rome2rio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rome2rio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rome2rio.com/
- group: company
  title: ''
  type: About
  url: https://www.rome2rio.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rome2rio.com/documentation/1-4/search/
- group: company
  title: ''
  type: Blog
  url: https://www.rome2rio.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.rome2rio.com/en/support/tickets/new
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.rome2rio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rome2rio.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rome2rio.com/about/terms/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rome2rio
- group: other
  title: ''
  type: Advertise
  url: https://www.rome2rio.com/advertise/
- group: other
  title: ''
  type: GetListed
  url: https://www.rome2rio.com/get-listed/
created: '2026-06-13'
description: Rome2Rio is a multi-modal travel planning platform founded in Melbourne, Australia in 2011, and part of the Omio Group since 2019. It covers 240+ countries, 10 million+ locations, and 20,000+ transport operators, enabling door-to-door route discovery across flights, trains, buses, ferries, and driving. Developers can access route search, geocoding, and autocomplete capabilities through the Rome2Rio REST API, which returns JSON responses covering routes, segments, duration, and operator information for any two points worldwide.
finops:
- has_sources: false
  method: generated
  name: Rome2Rio Finops
  primary_unit: request
  service_category: API
  slug: rome2rio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rome2rio.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: Rome2Rio
nav: Providers
network: true
overview: 'Rome2Rio is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Multi-Modal, Transportation, Routes, and Transit.


  The Rome2Rio catalog on APIs.io includes 1 JSON-LD context.


  Rome2Rio''s developer surface includes documentation, engineering blog, support, GitHub presence, and 16 more developer resources.'
plans:
- name: Rome2Rio Plans Pricing
  plan_count: 2
  slug: rome2rio-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Rome2Rio Rate Limits
  slug: rome2rio-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 17.9
      score: 7.4
      weight: 0.15
    base: 15.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 14.0
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rome2Rio Domain Security
  slug: rome2rio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rome2rio
tags:
- Travel
- Multi-Modal
- Transportation
- Routes
- Transit
- Flights
- Trains
- Bus
- Ferries
- Navigation
website: https://www.rome2rio.com/
---
