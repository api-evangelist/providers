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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TimezoneDB Agentic Access
  operation_count: 3
  slug: timezonedb-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.timezonedb.com/v2.1
  baseurl_source: declared
  description: Operations for converting time between timezones
  name: TimezoneDB Conversion API
  slug: timezonedb-conversion-api
- baseURL: https://api.timezonedb.com/v2.1
  baseurl_source: declared
  description: Operations for listing and retrieving timezone information
  name: TimezoneDB Timezones API
  slug: timezonedb-timezones-api
artifact_total: 18
collections:
- collection_type: open
  name: TimezoneDB Conversion API
  slug: open-timezonedb-conversion-api
- collection_type: open
  name: TimezoneDB Conversion Timezones API
  slug: open-timezonedb-timezones-api
common:
- group: agent
  href: https://artifacts.apis.io/timezonedb/agentic-access/timezonedb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timezonedb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/timezonedb/security/timezonedb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timezonedb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/timezonedb/authentication/timezonedb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timezonedb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://timezonedb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://timezonedb.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://timezonedb.com/premium
- group: start
  title: ''
  type: Register
  url: https://timezonedb.com/register
- group: other
  title: ''
  type: X
  url: https://twitter.com/timezonedb
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/timezonedb/refs/heads/main/plans/timezonedb-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/timezonedb/refs/heads/main/rate-limits/timezonedb-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/timezonedb/refs/heads/main/finops/timezonedb-finops.yml
created: '2026-06-13'
description: TimezoneDB is a REST API providing timezone information for cities and coordinates worldwide. It supports looking up local time, GMT offset, and daylight saving time (DST) status by timezone name, geographic coordinates (latitude/longitude), city name, or IP address. The service also supports converting times between timezones and listing all 400+ supported timezones across 240+ countries. Responses are available in JSON or XML formats.
examples:
- key_count: 3
  name: Convert Time Zone
  slug: convert-time-zone
- key_count: 4
  name: Get Time Zone
  slug: get-time-zone
- key_count: 3
  name: List Time Zone
  slug: list-time-zone
finops:
- has_sources: false
  method: generated
  name: TimezoneDB Finops
  primary_unit: ''
  service_category: ''
  slug: timezonedb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/timezonedb.png
json_schemas:
- name: ConvertTimeZoneResponse
  property_count: 9
  slug: convert-time-zone-response
- name: GetTimeZoneResponse
  property_count: 17
  slug: get-time-zone-response
- name: ListTimeZoneResponse
  property_count: 3
  slug: list-time-zone-response
jsonld:
- class_count: 4
  name: Timezonedb Context
  property_count: 25
  slug: timezonedb-context
layout: provider
modified: '2026-06-13'
name: TimezoneDB
nav: Providers
network: true
overview: 'TimezoneDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Conversion API and Timezones API. Tagged areas include Timezone, Time, Geographic Coordinates, DST, and UTC Offset.


  The TimezoneDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TimezoneDB''s developer surface includes authentication, documentation, pricing, and 8 more developer resources.'
plans:
- name: TimezoneDB Plans Pricing
  plan_count: 3
  slug: timezonedb-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: TimezoneDB Rate Limits
  slug: timezonedb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TimezoneDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: timezonedb-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 70.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/timezonedb/timezonedb-2026-06-20T195402.png
security:
- kind: authentication
  name: TimezoneDB Authentication
  slug: timezonedb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TimezoneDB Domain Security
  slug: timezonedb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: timezonedb
tags:
- Timezone
- Time
- Geographic Coordinates
- DST
- UTC Offset
- Time Conversion
- Location
website: https://timezonedb.com/
---
