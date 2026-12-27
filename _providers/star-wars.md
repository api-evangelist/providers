---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Star Wars API Agentic Access
  operation_count: 12
  slug: star-wars-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://swapi.info/api
  baseurl_source: declared
  conformant_ops: 1
  description: Star Wars films
  name: Star Wars API Films API
  slug: star-wars-films-api
- baseURL: https://swapi.info/api
  baseurl_source: declared
  conformant_ops: 1
  description: People and characters in the Star Wars universe
  name: Star Wars API People API
  slug: star-wars-people-api
- baseURL: https://swapi.info/api
  baseurl_source: declared
  conformant_ops: 1
  description: Planets in the Star Wars universe
  name: Star Wars API Planets API
  slug: star-wars-planets-api
- baseURL: https://swapi.info/api
  baseurl_source: declared
  conformant_ops: 0
  description: Species in the Star Wars universe
  name: Star Wars API Species API
  slug: star-wars-species-api
- baseURL: https://swapi.info/api
  baseurl_source: declared
  conformant_ops: 1
  description: Starships in the Star Wars universe
  name: Star Wars API Starships API
  slug: star-wars-starships-api
- baseURL: https://swapi.info/api
  baseurl_source: declared
  conformant_ops: 1
  description: Vehicles in the Star Wars universe
  name: Star Wars API Vehicles API
  slug: star-wars-vehicles-api
artifact_total: 31
collections:
- collection_type: open
  name: Star Wars REST API (SWAPI) Films API
  slug: open-star-wars-films-api
- collection_type: open
  name: Star Wars REST API (SWAPI) Films People API
  slug: open-star-wars-people-api
- collection_type: open
  name: Star Wars REST API (SWAPI) Films Planets API
  slug: open-star-wars-planets-api
- collection_type: open
  name: Star Wars REST API (SWAPI) Films Species API
  slug: open-star-wars-species-api
- collection_type: open
  name: Star Wars REST API (SWAPI) Films Starships API
  slug: open-star-wars-starships-api
- collection_type: open
  name: Star Wars REST API (SWAPI) Films Vehicles API
  slug: open-star-wars-vehicles-api
common:
- group: agent
  href: https://artifacts.apis.io/star-wars/agentic-access/star-wars-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/star-wars-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/star-wars/security/star-wars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/star-wars-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swapi.info
- group: docs
  title: ''
  type: Documentation
  url: https://swapi.info/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SivaramPg/swapi.info
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swapi.info
- group: other
  title: ''
  type: Playground
  url: https://swapi.info/playground
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/star-wars/refs/heads/main/plans/star-wars-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/star-wars/refs/heads/main/rate-limits/star-wars-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/star-wars/refs/heads/main/finops/star-wars-finops.yml
created: '2026-06-13'
description: The Star Wars REST API (SWAPI / swapi.info) is the world's first quantified and programmatically-accessible data source for all the data from the Star Wars canon universe. It provides structured JSON access to films, characters (people), starships, vehicles, planets, and species from the Star Wars universe via a simple HTTP GET API. The API requires no authentication, has no rate limits, and is completely free and open source. Originally created by Paul Hallett as swapi.co and later swapi.dev, the current maintained iteration at swapi.info was rebuilt by Sivaram P as a CDN-powered, file-based API serving over one million daily requests with sub-50ms global response times via Vercel and Cloudflare.
examples:
- key_count: 14
  name: Film
  slug: film
- key_count: 16
  name: Person
  slug: person
- key_count: 14
  name: Planet
  slug: planet
- key_count: 15
  name: Species
  slug: species
- key_count: 18
  name: Starship
  slug: starship
- key_count: 16
  name: Vehicle
  slug: vehicle
finops:
- has_sources: false
  method: generated
  name: Star Wars API Finops
  primary_unit: ''
  service_category: ''
  slug: star-wars-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/star-wars.png
json_schemas:
- name: Film
  property_count: 14
  slug: film
- name: Person
  property_count: 16
  slug: person
- name: Planet
  property_count: 14
  slug: planet
- name: Species
  property_count: 15
  slug: species
- name: Starship
  property_count: 18
  slug: starship
- name: Vehicle
  property_count: 16
  slug: vehicle
jsonld:
- class_count: 6
  name: Star Wars Context
  property_count: 56
  slug: star-wars-context
layout: provider
modified: '2026-06-13'
name: Star Wars API
nav: Providers
network: true
overview: 'Star Wars API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Films API, People API, Planets API, and 3 more. Tagged areas include Star Wars, Science Fiction, Entertainment, Film, and Characters.


  The Star Wars API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Star Wars API''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Star Wars API Plans Pricing
  plan_count: 1
  slug: star-wars-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Star Wars API Rate Limits
  slug: star-wars-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Star Wars API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: star-wars-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 29.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.8
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/star-wars/star-wars-2026-06-20T194509.png
security:
- kind: domain-security
  name: Star Wars API Domain Security
  slug: star-wars-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: star-wars
tags:
- Star Wars
- Science Fiction
- Entertainment
- Film
- Characters
- Planets
- Starships
- Species
- Open Source
website: https://swapi.info
---
