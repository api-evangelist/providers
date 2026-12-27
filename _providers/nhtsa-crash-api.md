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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NHTSA Crash API Agentic Access
  operation_count: 6
  slug: nhtsa-crash-api-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://crashviewer.nhtsa.dot.gov/CrashAPI
  baseurl_source: spec
  description: Case list and case detail lookups
  name: NHTSA Crash API Cases API
  slug: nhtsa-crash-api-cases-api
- baseURL: https://crashviewer.nhtsa.dot.gov/CrashAPI
  baseurl_source: spec
  description: Crash queries by location, vehicle, and occupant
  name: NHTSA Crash API Crashes API
  slug: nhtsa-crash-api-crashes-api
- baseURL: https://crashviewer.nhtsa.dot.gov/CrashAPI
  baseurl_source: spec
  description: Fatality Analysis Reporting System datasets and queries
  name: NHTSA Crash API FARS API
  slug: nhtsa-crash-api-fars-api
- description: Child Seat search and list endpoints
  name: NHTSA Crash API Child Seats API
  slug: nhtsa-crash-api-childseats-api
- description: Equipment search and list endpoints
  name: NHTSA Crash API Equipment API
  slug: nhtsa-crash-api-equipment-api
- description: Early Warning Report endpoints
  name: NHTSA Crash API Ewr API
  slug: nhtsa-crash-api-ewr-api
- description: Foreign Campaign search and list endpoints
  name: NHTSA Crash API Foreign Campaigns API
  slug: nhtsa-crash-api-foreigncampaigns-api
- description: Recalls, Investigations, Complaints, and Manufacturer Communications
  name: NHTSA Crash API Safety Issues API
  slug: nhtsa-crash-api-safetyissues-api
- description: Tire search and list endpoints
  name: NHTSA Crash API Tires API
  slug: nhtsa-crash-api-tires-api
- description: Vehicle search and list endpoints
  name: NHTSA Crash API Vehicles API
  slug: nhtsa-crash-api-vehicles-api
artifact_total: 23
collections:
- collection_type: open
  name: NHTSA Crash Data Cases API
  slug: open-nhtsa-crash-api-cases-api
- collection_type: open
  name: NHTSA Crash Data Cases Crashes API
  slug: open-nhtsa-crash-api-crashes-api
- collection_type: open
  name: NHTSA Crash Data Cases FARS API
  slug: open-nhtsa-crash-api-fars-api
- collection_type: open
  name: NHTSA Crash Data API
  slug: open-nhtsa-crash-api-nhtsa-crash-data-api
common:
- group: design
  href: https://artifacts.apis.io/nhtsa-crash-api/errors/nhtsa-crash-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nhtsa-crash-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nhtsa-crash-api/rules/nhtsa-crash-api-rules.yml
  title: ''
  type: Spectral
  url: rules/nhtsa-crash-api-rules.yml
- group: design
  href: https://artifacts.apis.io/nhtsa-crash-api/json-ld/nhtsa-crash-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nhtsa-crash-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/nhtsa-crash-api/vocabulary/nhtsa-crash-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nhtsa-crash-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nhtsa-crash-api/data-model/nhtsa-crash-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nhtsa-crash-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/nhtsa-crash-api/conformance/nhtsa-crash-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nhtsa-crash-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/nhtsa-crash-api/hosts/nhtsa-crash-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nhtsa-crash-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/nhtsa-crash-api/vendors/nhtsa-crash-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nhtsa-crash-api-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/nhtsa-crash-api/plans/nhtsa-crash-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nhtsa-crash-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nhtsa-crash-api/rate-limits/nhtsa-crash-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nhtsa-crash-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nhtsa-crash-api/finops/nhtsa-crash-api-finops.yml
  title: ''
  type: FinOps
  url: finops/nhtsa-crash-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/nhtsa-crash-api/agentic-access/nhtsa-crash-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nhtsa-crash-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nhtsa-crash-api/security/nhtsa-crash-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhtsa-crash-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nhtsa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://crashviewer.nhtsa.dot.gov/CrashAPI
- group: operate
  title: ''
  type: Support
  url: https://www.nhtsa.gov/contact
- group: docs
  title: ''
  type: APIReference
  url: https://api.nhtsa.gov/
created: '2026-03-16'
description: The NHTSA Crash Data API provides access to the National Highway Traffic Safety Administration's crash data including crash reports, vehicle information, and safety statistics collected through the Fatality Analysis Reporting System (FARS) and Crash Report Sampling System (CRSS).
finops:
- has_sources: false
  method: generated
  name: NHTSA Crash API Finops
  primary_unit: request
  service_category: API
  slug: nhtsa-crash-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nhtsa-crash-api.png
json_schemas:
- name: ApiResponse
  property_count: 0
  slug: nhtsa-crash-api-api-response
- name: CrashApiResponse
  property_count: 3
  slug: nhtsa-crash-api-crash-api-response
jsonld:
- class_count: 1
  name: Nhtsa Crash Api Context
  property_count: 3
  slug: nhtsa-crash-api-context
layout: provider
modified: '2026-05-19'
name: NHTSA Crash API
nav: Providers
network: true
overview: 'NHTSA Crash API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cases API, Crashes API, FARS API, and 7 more. Tagged areas include Crash Data, Government, NHTSA, Traffic Safety, and Transportation.


  The NHTSA Crash API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NHTSA Crash API''s developer surface includes documentation, support, API reference, and 14 more developer resources.'
plans:
- name: NHTSA Crash API Plans Pricing
  plan_count: 3
  slug: nhtsa-crash-api-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: NHTSA Crash API Rate Limits
  slug: nhtsa-crash-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: NHTSA Crash API API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 5
  slug: nhtsa-crash-api-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 28.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 30.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nhtsa-crash-api/nhtsa-crash-api-2026-06-20T190316.png
security:
- kind: domain-security
  name: NHTSA Crash API Domain Security
  slug: nhtsa-crash-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nhtsa-crash-api
tags:
- Crash Data
- Government
- NHTSA
- Traffic Safety
- Transportation
website: https://www.nhtsa.gov/
---
