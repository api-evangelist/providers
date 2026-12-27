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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OpenVan.camp Agentic Access
  operation_count: 51
  slug: openvan-camp-agentic-access
  summary_line: 51 operations · 1 acting
api_count: 1
apis:
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Exchange rates relative to EUR.
  name: OpenVan.camp Currency Rates API
  slug: openvan-camp-currency-rates-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: 'Customs rules on entry by car: banned goods, cash declaration, alcohol, tobacco, fuel in a canister — each with a verbatim official quote and source.'
  name: OpenVan.camp Customs API
  slug: openvan-camp-customs-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Power plug types (IEC A–N), mains voltage and frequency by country, plus the campsite hook-up connector in Europe.
  name: OpenVan.camp Electricity API
  slug: openvan-camp-electricity-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Vanlife events, exhibitions, festivals, meetups, road trips and related source articles.
  name: OpenVan.camp Events API
  slug: openvan-camp-events-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Ferry and river crossing lines and ports from OpenStreetMap, hand-checked operator sites and timetable digests from open GTFS feeds.
  name: OpenVan.camp Ferries API
  slug: openvan-camp-ferries-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Current retail fuel prices by country.
  name: OpenVan.camp Fuel Prices API
  slug: openvan-camp-fuel-prices-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Public holidays, school holidays by region and official peak traffic days by country.
  name: OpenVan.camp Holidays API
  slug: openvan-camp-holidays-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: 'License plates of the world: formats, region codes, validation and ready plate images (SVG/PNG).'
  name: OpenVan.camp License Plates API
  slug: openvan-camp-license-plates-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: 'Whole-trip plans: route, day-by-day overnights, budget and per-country rules — the OpenVan roadbook.'
  name: OpenVan.camp Roadbook API
  slug: openvan-camp-roadbook-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Aggregated vanlife news stories translated into multiple languages.
  name: OpenVan.camp Stories API
  slug: openvan-camp-stories-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Toll road reference by country and toll cost estimates for a route.
  name: OpenVan.camp Toll Roads API
  slug: openvan-camp-toll-roads-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: 'Current travel situation: UK FCDO travel advice level, GDACS natural disasters and NASA FIRMS active fires. Situation now, not a forecast.'
  name: OpenVan.camp Travel Hazards API
  slug: openvan-camp-travel-hazards-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Food price index by country, relative to world average.
  name: OpenVan.camp Van Basket API
  slug: openvan-camp-vanbasket-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: Weather suitability data for van travel.
  name: OpenVan.camp Van Sky API
  slug: openvan-camp-vansky-api
- baseURL: https://openvan.camp
  baseurl_source: declared
  description: 'Visa and border rules: entry mode, length of stay, counting window, temporary vehicle import.'
  name: OpenVan.camp Visa API
  slug: openvan-camp-visa-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/openvan-camp/capabilities/openvan-camp-capability-edges.yml
  title: OpenVan.camp Business Capability Map
  type: CapabilityMap
  url: capabilities/openvan-camp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openvan-camp/agentic-access/openvan-camp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openvan-camp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openvan-camp/rules/openvan-camp-rules.yml
  title: ''
  type: Spectral
  url: rules/openvan-camp-rules.yml
- group: design
  href: https://artifacts.apis.io/openvan-camp/json-ld/openvan-camp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openvan-camp-context.jsonld
- group: design
  href: https://artifacts.apis.io/openvan-camp/vocabulary/openvan-camp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openvan-camp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openvan-camp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openvan-camp/data-model/openvan-camp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openvan-camp-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://openvan.camp/en/security-policy
- group: design
  href: https://artifacts.apis.io/openvan-camp/errors/openvan-camp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openvan-camp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openvan-camp/conformance/openvan-camp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openvan-camp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openvan-camp/llms/openvan-camp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openvan-camp-llms.txt
- group: other
  href: https://artifacts.apis.io/openvan-camp/a2a/openvan-camp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openvan-camp-a2a.yml
- group: auth
  href: https://artifacts.apis.io/openvan-camp/well-known/openvan-camp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openvan-camp-security.txt
- group: agent
  href: https://artifacts.apis.io/openvan-camp/well-known/openvan-camp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openvan-camp-well-known.yml
- group: other
  href: https://artifacts.apis.io/openvan-camp/hosts/openvan-camp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openvan-camp-hosts.yml
- group: build
  href: https://artifacts.apis.io/openvan-camp/packages/openvan-camp-packages.yml
  title: ''
  type: Packages
  url: packages/openvan-camp-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openvan.camp/en/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@openvancamp/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openvan.camp/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://openvan.camp/en/news/opening/plans-develop-carrowkeel-camping-caravan-park
- group: company
  title: ''
  type: Newsroom
  url: https://openvan.camp/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kopaev/
- group: docs
  title: ''
  type: Documentation
  url: https://openvan.camp/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://openvan.camp/en/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://openvan.camp/en/developers
- group: auth
  href: https://artifacts.apis.io/openvan-camp/security/openvan-camp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openvan-camp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openvan-camp/security/openvan-camp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openvan-camp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openvan.camp/
created: '2026-11-19'
description: 'openvan-camp is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://openvan.camp/storage/og-images/static/home-en.png?v=1791725922
json_schemas:
- name: FerryScheduleResponse
  property_count: 8
  slug: openvan-camp-ferry-schedule-response
- name: HazardsCountryResponse
  property_count: 7
  slug: openvan-camp-hazards-country-response
- name: TollCountryResponse
  property_count: 11
  slug: openvan-camp-toll-country-response
- name: TollRouteResponse
  property_count: 12
  slug: openvan-camp-toll-route-response
- name: VanSkyCity
  property_count: 30
  slug: openvan-camp-van-sky-city
- name: VanSkyClimateResponse
  property_count: 13
  slug: openvan-camp-van-sky-climate-response
jsonld:
- class_count: 58
  name: Openvan Camp Context
  property_count: 232
  slug: openvan-camp-context
layout: provider
modified: '2026-11-19'
name: OpenVan.camp
nav: Providers
network: true
overview: 'OpenVan.camp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Currency Rates API, Customs API, Electricity API, and 12 more. Tagged areas include Fuel, Weather, Event, Tools, and Maps.


  The OpenVan.camp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenVan.camp''s developer surface includes pricing, documentation, changelog, API reference, and 24 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: OpenVan.camp API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 10
  slug: openvan-camp-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.09
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 25.0
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OpenVan.camp Domain Security
  slug: openvan-camp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenVan.camp Vulnerability Disclosure
  slug: openvan-camp-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: openvan-camp-create-roadbook-and-check-status
  slug: openvan-camp-create-roadbook-and-check-status
  url: https://artifacts.apis.io/openvan-camp/skills/openvan-camp-create-roadbook-and-check-status.md
- name: openvan-camp-fuel-cost
  slug: openvan-camp-fuel-cost
  url: https://artifacts.apis.io/openvan-camp/skills/openvan-camp-fuel-cost.md
slug: openvan-camp
tags:
- Fuel
- Weather
- Event
- Tools
- Maps
- AI Chat
- Classifieds
- Travel Data
website: https://openvan.camp/
---
