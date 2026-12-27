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
- description: RushCare Service Connect is a technology platform that provides a single portal integrated with OEMs, third-party repair software systems, and real-time telematics providers. It integrates with Peterb
  name: RushCare Service Connect
  slug: rushcare-service-connect
- description: RushCare Parts Connect is a technology platform for managing commercial vehicle parts procurement and supply chain operations across Rush Truck Centers locations.
  name: RushCare Parts Connect
  slug: rushcare-parts-connect
- description: RushCare Telematics provides fleet visibility and vehicle data monitoring powered by Geotab, the world's largest provider of premium quality telematics hardware. The platform offers an open SDK for in
  name: RushCare Telematics
  slug: rushcare-telematics
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/rush-enterprises/plans/rush-enterprises-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rush-enterprises-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rush-enterprises/rate-limits/rush-enterprises-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rush-enterprises-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rush-enterprises/finops/rush-enterprises-finops.yml
  title: ''
  type: FinOps
  url: finops/rush-enterprises-finops.yml
- group: auth
  href: https://artifacts.apis.io/rush-enterprises/security/rush-enterprises-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rush-enterprises-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rush-enterprises-inc
- group: company
  title: ''
  type: Website
  url: https://www.rushenterprises.com
- group: company
  title: ''
  type: Website
  url: https://www.rushtruckcenters.com
- group: other
  title: ''
  type: Technology
  url: https://rushcare.rushtruckcenters.com/
- group: company
  title: ''
  type: About
  url: https://www.rushenterprises.com/our-story
- group: company
  title: ''
  type: Investors
  url: https://investors.rushenterprises.com
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rush-enterprises/refs/heads/main/vocabulary/rush-enterprises-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rush-enterprises/refs/heads/main/json-ld/rush-enterprises-context.jsonld
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rush-enterprises/refs/heads/main/json-schema/rush-enterprises-vehicle-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rush-enterprises/refs/heads/main/json-schema/rush-enterprises-service-event-schema.json
- group: company
  title: ''
  type: Blog
  url: https://www.rushtruckcenters.com/blog
created: '2026-03-21'
description: Rush Enterprises is the largest network of commercial vehicle dealerships in North America, operating Rush Truck Centers with more than 200 locations across the United States. The company offers new and used commercial vehicles, all-makes parts, vehicle technology solutions, collision repair, alternative fuel systems, vehicle and equipment leasing, and financial services. Rush Enterprises provides fleet technology through RushCare, including Service Connect (integrated with OEMs like Peterbilt, International, Hino, and Cummins), Parts Connect, and telematics solutions powered by Geotab.
examples:
- key_count: 9
  name: Rush Enterprises Service Event Example
  slug: rush-enterprises-service-event-example
- key_count: 10
  name: Rush Enterprises Vehicle Example
  slug: rush-enterprises-vehicle-example
finops:
- has_sources: false
  method: generated
  name: Rush Enterprises Finops
  primary_unit: request
  service_category: API
  slug: rush-enterprises-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rush-enterprises.png
json_schemas:
- name: Rush Enterprises Service Event
  property_count: 10
  slug: rush-enterprises-service-event
- name: Rush Enterprises Commercial Vehicle
  property_count: 10
  slug: rush-enterprises-vehicle
json_structures:
- name: Rush Enterprises Service Event Structure
  property_count: 0
  slug: rush-enterprises-service-event-structure
- name: Rush Enterprises Vehicle Structure
  property_count: 0
  slug: rush-enterprises-vehicle-structure
jsonld:
- class_count: 0
  name: Rush Enterprises Context
  property_count: 19
  slug: rush-enterprises-context
layout: provider
modified: '2026-05-02'
name: Rush Enterprises
nav: Providers
network: true
overview: 'Rush Enterprises is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Vehicles, Fleet Management, Telematics, Truck Dealerships, and Transportation.


  The Rush Enterprises catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rush Enterprises'' developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Rush Enterprises Plans Pricing
  plan_count: 3
  slug: rush-enterprises-plans-pricing
press:
- date: ''
  title: 'Q&A: Rush Execs Talk Industry Challenges and Trends'
  url: https://www.truckinginfo.com/news/qa-rush-ceo-and-ceo-talk-industry-challenges-and-trends
- date: ''
  title: Rush Enterprises signals Class 8 sales up 15% in Q2 as it ...
  url: https://seekingalpha.com/news/4582247-rush-enterprises-signals-class-8-sales-up-15-percent-in-q2-as-it-targets-june-close-for-gulf
- date: ''
  title: Is AI's Cooler View of Rush Enterprises' Growth Rewriting ...
  url: https://simplywall.st/stocks/us/capital-goods/nasdaq-rush.a/rush-enterprises/news/is-ais-cooler-view-of-rush-enterprises-growth-rewriting-the
- date: ''
  title: RUSH ENTERPRISES, INC
  url: https://investor.rushenterprises.com/static-files/c6ec57d1-bc1d-4edb-b52f-f9255962bb8e
- date: ''
  title: Norton Rose Fulbright represents Rush Enterprises in joint ...
  url: https://www.nortonrosefulbright.com/en-us/news/9cac52b2/norton-rose-fulbright-represents-rush-enterprises-in-joint-venture-with-cummins-inc
random_paper: 19
rate_limits:
- limit_count: 5
  name: Rush Enterprises Rate Limits
  slug: rush-enterprises-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rush Enterprises — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rush-enterprises-jsonschema-spectral-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rush-enterprises/rush-enterprises-2026-06-20T193300.png
security:
- kind: domain-security
  name: Rush Enterprises Domain Security
  slug: rush-enterprises-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rush-enterprises
tags:
- Commercial Vehicles
- Fleet Management
- Telematics
- Truck Dealerships
- Transportation
- Fortune 1000
website: https://www.rushenterprises.com
---
