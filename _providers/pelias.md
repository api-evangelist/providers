---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pelias Agentic Access
  operation_count: 5
  slug: pelias-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: Real-time type-ahead geocoding for user input
  name: Pelias Autocomplete API
  phrasing_intents:
  - id: autocomplete
    intent: Search places as I type
    question: How do I show autocomplete suggestions for an address as the user types?
  phrasing_ops: 1
  slug: pelias-autocomplete-api
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: Convert text or addresses into geographic coordinates
  name: Pelias Forward Geocoding API
  phrasing_intents:
  - id: searchGeocode
    intent: Geocode a free-form address text
    question: How do I turn a street address written as text into latitude and longitude?
  - id: structuredGeocode
    intent: Geocode an address from its components
    question: Can I geocode an address by supplying the house number, city and postal code separately?
  phrasing_ops: 2
  slug: pelias-forward-geocoding-api
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: Retrieve details for a known place by ID
  name: Pelias Place Lookup API
  phrasing_intents:
  - id: lookupPlace
    intent: Look up places by Pelias GID
    question: How do I get the details of a place from its Pelias global ID?
  phrasing_ops: 1
  slug: pelias-place-lookup-api
- baseURL: https://api.geocode.earth/v1
  baseurl_source: declared
  description: Convert geographic coordinates into places and addresses
  name: Pelias Reverse Geocoding API
  phrasing_intents:
  - id: reverseGeocode
    intent: Find the address or place at a coordinate
    question: What is the address at a given latitude and longitude?
  phrasing_ops: 1
  slug: pelias-reverse-geocoding-api
artifact_total: 19
collections:
- collection_type: open
  name: Pelias Geocoding Autocomplete API
  slug: open-pelias-autocomplete-api
- collection_type: open
  name: Pelias Geocoding Autocomplete Forward Geocoding API
  slug: open-pelias-forward-geocoding-api
- collection_type: open
  name: Pelias Geocoding Autocomplete Place Lookup API
  slug: open-pelias-place-lookup-api
- collection_type: open
  name: Pelias Geocoding Autocomplete Reverse Geocoding API
  slug: open-pelias-reverse-geocoding-api
common:
- group: other
  href: https://artifacts.apis.io/pelias/capabilities/pelias-capability-edges.yml
  title: Pelias Business Capability Map
  type: CapabilityMap
  url: capabilities/pelias-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pelias/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/pelias/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pelias/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/pelias/pelias/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pelias/pelias/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/pelias/agentic-access/pelias-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pelias-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pelias/security/pelias-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelias-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pelias.io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/pelias/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pelias
- group: commercial
  title: ''
  type: License
  url: https://github.com/pelias/pelias/blob/master/LICENSE
- group: other
  title: ''
  type: HostedService
  url: https://geocode.earth
- group: operate
  title: ''
  type: Status
  url: https://github.com/pelias/pelias/issues
- group: operate
  title: ''
  type: Support
  url: https://gitter.im/pelias/pelias
created: '2026-06-13'
description: Pelias is a modular, open-source geocoding search engine built on Elasticsearch that converts addresses and place names into geographic coordinates (forward geocoding) and geographic coordinates into places and addresses (reverse geocoding). Powered entirely by open data from OpenStreetMap, OpenAddresses, Who's on First, and Geonames, it is freely available under the MIT license and can be self-hosted or accessed via hosted services.
examples:
- key_count: 3
  name: Autocomplete
  slug: autocomplete
- key_count: 3
  name: Reverse
  slug: reverse
- key_count: 3
  name: Search
  slug: search
- key_count: 3
  name: Structured
  slug: structured
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://pelias.io/images/pelias-logo.png
json_schemas:
- name: Pelias Geocoding Response
  property_count: 4
  slug: geocoding-response
layout: provider
modified: '2026-06-13'
name: Pelias
nav: Providers
network: true
overview: 'Pelias publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Autocomplete API, Forward Geocoding API, Place Lookup API, and 1 more. Tagged areas include Geocoding, Reverse Geocoding, Geospatial, Open Source, and Elasticsearch.


  The Pelias catalog on APIs.io includes 1 Spectral governance ruleset.


  Pelias'' developer surface includes documentation, status page, support, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 5
  slug: plans
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Pelias — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: pelias-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 1.53
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 24.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 52.7
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 40.0
  previous_composite: 24.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pelias/pelias-2026-06-20T191527.png
security:
- kind: domain-security
  name: Pelias Domain Security
  slug: pelias-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pelias
tags:
- Geocoding
- Reverse Geocoding
- Geospatial
- Open Source
- Elasticsearch
- OpenStreetMap
- Addresses
- Places
- Autocomplete
website: https://pelias.io
---
