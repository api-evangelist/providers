---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cities Database API Agentic Access
  operation_count: 1
  slug: cities-database-api-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://airlabs.co/api/v9
  baseurl_source: declared
  description: The Cities API from Cities Database API — 1 operation(s) for cities.
  name: Cities Database API Cities API
  slug: cities-database-api-cities-api
artifact_total: 14
collections:
- collection_type: postman
  name: AirLabs Database Cities API
  slug: postman-cities-database-api-cities-api
- collection_type: open
  name: AirLabs Database Cities API
  slug: open-cities-database-api-cities-api
- collection_type: open
  name: AirLabs Cities Database API
  slug: open-cities-database-api
common:
- group: commercial
  href: https://artifacts.apis.io/cities-database-api/plans/cities-database-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cities-database-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cities-database-api/rate-limits/cities-database-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cities-database-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cities-database-api/finops/cities-database-api-finops.yml
  title: ''
  type: FinOps
  url: finops/cities-database-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://airlabs.co/blog/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cities-database-api/overview
- group: agent
  href: https://artifacts.apis.io/cities-database-api/agentic-access/cities-database-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cities-database-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cities-database-api/security/cities-database-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cities-database-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cities-database-api/authentication/cities-database-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cities-database-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://airlabs.co/
- group: docs
  title: ''
  type: Documentation
  url: https://airlabs.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://airlabs.co/pricing
- group: start
  title: ''
  type: Signup
  url: https://airlabs.co/signup
- group: start
  title: ''
  type: Login
  url: https://airlabs.co/login
- group: other
  title: ''
  type: Account
  url: https://airlabs.co/account
- group: auth
  title: ''
  type: Authentication
  url: https://airlabs.co/account/api-key
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airlabs.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airlabs.co/terms
- group: operate
  title: ''
  type: Support
  url: https://airlabs.co/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://airlabs.co/status
- group: design
  href: https://artifacts.apis.io/cities-database-api/json-ld/cities-database-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cities-database-api-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cities-database-api/json-schema/cities-database-api-city-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cities-database-api-city-schema.json
- group: design
  href: https://artifacts.apis.io/cities-database-api/rules/cities-database-api-rules.yml
  title: ''
  type: Spectral
  url: rules/cities-database-api-rules.yml
created: '2024-03-30'
description: The Cities Database API by AirLabs provides a global reference dataset of cities keyed to IATA metropolitan area codes, ISO country codes, and geographic coordinates. The API is consumed alongside the AirLabs Airports, Airlines, and Flights APIs to power travel search, mapping, geocoding, and clustering experiences. Authentication uses an api_key query parameter obtained from the AirLabs account dashboard. All responses are JSON arrays of city objects.
finops:
- has_sources: false
  method: generated
  name: Cities Database API Finops
  primary_unit: request
  service_category: API
  slug: cities-database-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cities-database-api.png
json_schemas:
- name: AirLabs City
  property_count: 12
  slug: cities-database-api-city
jsonld:
- class_count: 13
  name: Cities Database Api Context
  property_count: 0
  slug: cities-database-api-context
layout: provider
modified: '2026-10-06'
name: Cities Database API
nav: Providers
network: true
overview: 'Cities Database API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Cities API. Tagged areas include Cities, Data, Geography, Location, and Reference Data.


  The Cities Database API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cities Database API''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: Cities Database API Plans Pricing
  plan_count: 3
  slug: cities-database-api-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Cities Database API Rate Limits
  slug: cities-database-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cities Database API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cities-database-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cities Database API API Rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: cities-database-api-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 32.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 61.9
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cities-database-api/cities-database-api-2026-06-20T174409.png
security:
- kind: authentication
  name: Cities Database API Authentication
  slug: cities-database-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cities Database API Domain Security
  slug: cities-database-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cities-database-api
tags:
- Cities
- Data
- Geography
- Location
- Reference Data
- Travel
website: https://airlabs.co/
---
