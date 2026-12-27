---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    openapi_examples: partial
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DiscGolfAPI Agentic Access
  operation_count: 6
  slug: discgolfapi-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://io.discgolfapi.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Country coverage index.
  name: DiscGolfAPI Countries API
  slug: discgolfapi-countries-api
- baseURL: https://io.discgolfapi.com/v1
  baseurl_source: declared
  description: Course list and course detail endpoints.
  name: DiscGolfAPI Courses API
  slug: discgolfapi-courses-api
- baseURL: https://io.discgolfapi.com/v1
  baseurl_source: declared
  description: Dataset manifest and publication metadata.
  name: DiscGolfAPI Metadata API
  slug: discgolfapi-metadata-api
- baseURL: https://io.discgolfapi.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Region, state and subdivision coverage index.
  name: DiscGolfAPI Regions API
  slug: discgolfapi-regions-api
- baseURL: https://io.discgolfapi.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Recent public data updates.
  name: DiscGolfAPI Updates API
  slug: discgolfapi-updates-api
artifact_total: 26
collections:
- collection_type: open
  name: DiscGolf Countries API
  slug: open-discgolfapi-countries-api
- collection_type: open
  name: DiscGolf Countries Courses API
  slug: open-discgolfapi-courses-api
- collection_type: open
  name: DiscGolf Countries Metadata API
  slug: open-discgolfapi-metadata-api
- collection_type: open
  name: DiscGolf Countries Regions API
  slug: open-discgolfapi-regions-api
- collection_type: open
  name: DiscGolf Countries Updates API
  slug: open-discgolfapi-updates-api
- collection_type: open
  name: DiscGolfAPI
  slug: open-discgolfapi
common:
- group: commercial
  href: https://artifacts.apis.io/discgolfapi/plans/discgolfapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/discgolfapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/discgolfapi/rate-limits/discgolfapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/discgolfapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/discgolfapi/finops/discgolfapi-finops.yml
  title: ''
  type: FinOps
  url: finops/discgolfapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/discgolfapi/agentic-access/discgolfapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/discgolfapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/discgolfapi/security/discgolfapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/discgolfapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/discgolfapi/security/discgolfapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discgolfapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://discgolfapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://discgolfapi.com/docs/
- group: other
  title: ''
  type: APIsJSON
  url: https://discgolfapi.com/apis.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://discgolfapi.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://discgolfapi.com/terms/
- group: commercial
  title: ''
  type: License
  url: https://discgolfapi.com/licence/
- group: operate
  title: ''
  type: Contact
  url: https://discgolfapi.com/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://discgolfapi.com/llms.txt
- group: other
  title: ''
  type: RobotsTxt
  url: https://discgolfapi.com/robots.txt
- group: docs
  title: ''
  type: Schema
  url: https://discgolfapi.com/schema/
- group: other
  title: ''
  type: Coverage
  url: https://discgolfapi.com/coverage/
- group: operate
  title: ''
  type: ChangeLog
  url: https://discgolfapi.com/changelog/
- group: other
  title: ''
  type: Use Our Data
  url: https://discgolfapi.com/use-our-data/
- group: commercial
  href: https://artifacts.apis.io/discgolfapi/terms/discgolfapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/discgolfapi-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/discgolfapi/data-license/discgolfapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/discgolfapi-data-license.yml
created: '2026-05-03'
description: DiscGolfAPI is a free, read-only public API that publishes structured JSON data about disc golf courses for developers, clubs, publishers, apps, and AI systems. It provides machine-readable course records with names, locations, countries, regions, hole counts where known, coordinates where available, operational and access fields, confidence and verification signals, update timestamps, and attribution/licence metadata. DiscGolfAPI is infrastructure and reference data — not a review site, rating platform, or social network.
examples:
- key_count: 4
  name: DiscGolfAPI Get Course Example
  slug: discgolfapi-get-course-example
- key_count: 4
  name: DiscGolfAPI List Courses Example
  slug: discgolfapi-list-courses-example
- key_count: 4
  name: DiscGolfAPI Manifest Example
  slug: discgolfapi-manifest-example
finops:
- has_sources: false
  method: generated
  name: DiscGolfAPI Finops
  primary_unit: request
  service_category: Open Data API
  slug: discgolfapi-finops
  template: true
image: https://discgolfapi.com/wp-content/themes/blocksy-child/assets/blue.png
json_schemas:
- name: DiscGolfAPI Course
  property_count: 22
  slug: discgolfapi-course
- name: DiscGolfAPI Manifest
  property_count: 7
  slug: discgolfapi-manifest
json_structures:
- name: DiscGolfAPI Course Structure
  property_count: 0
  slug: discgolfapi-course-structure
jsonld:
- class_count: 0
  name: Discgolfapi Context
  property_count: 56
  slug: discgolfapi-context
layout: provider
modified: '2026-05-19'
name: DiscGolfAPI
nav: Providers
network: true
overview: 'DiscGolfAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Countries API, Courses API, Metadata API, and 2 more. Tagged areas include Disc Golf, Sports, Courses, Open Data, and Recreation.


  The DiscGolfAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  DiscGolfAPI''s developer surface includes documentation, changelog, and 19 more developer resources.'
plans:
- name: DiscGolfAPI Plans Pricing
  plan_count: 2
  slug: discgolfapi-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: DiscGolfAPI Rate Limits
  slug: discgolfapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DiscGolfAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: discgolfapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: DiscGolfAPI API Rules
  rule_count: 15
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 8
  slug: discgolfapi-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.3
      score: 20.6
      weight: 0.15
    base: 38.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 27.3
    contract_quality: 74.2
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/discgolfapi/discgolfapi-2026-06-20T180032.png
security:
- kind: domain-security
  name: DiscGolfAPI Domain Security
  slug: discgolfapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DiscGolfAPI Vulnerability Disclosure
  slug: discgolfapi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: discgolfapi
tags:
- Disc Golf
- Sports
- Courses
- Open Data
- Recreation
website: https://discgolfapi.com/
---
