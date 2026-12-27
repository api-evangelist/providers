---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: StreetLight Data Agentic Access
  operation_count: 32
  slug: streetlight-data-agentic-access
  summary_line: 32 operations · 16 acting
api_count: 2
apis:
- baseURL: https://insight.streetlightdata.com/api/v2/
  baseurl_source: declared
  description: The Analyses API from StreetLight Data, for analyses.
  name: StreetLight Data Analyses API
  slug: streetlight-data-analyses-api
- baseURL: https://api.streetlightdata.com/satc/v1
  baseurl_source: declared
  description: The Date Ranges API from StreetLight Data, for date ranges.
  name: StreetLight Data Date Ranges API
  slug: streetlight-data-date-ranges-api
- baseURL: https://api.streetlightdata.com/satc/v1
  baseurl_source: declared
  description: The Debug API from StreetLight Data, for debug.
  name: StreetLight Data Debug API
  slug: streetlight-data-debug-api
- baseURL: https://insight.streetlightdata.com/api/v2/
  baseurl_source: declared
  description: The Downloads API from StreetLight Data, for downloads.
  name: StreetLight Data Downloads API
  slug: streetlight-data-downloads-api
- baseURL: https://api.streetlightdata.com/satc/v1
  baseurl_source: declared
  description: The Geometry API from StreetLight Data, for geometry.
  name: StreetLight Data Geometry API
  slug: streetlight-data-geometry-api
- baseURL: https://api.streetlightdata.com/satc/v1
  baseurl_source: declared
  description: The Metrics API from StreetLight Data, for metrics.
  name: StreetLight Data Metrics API
  slug: streetlight-data-metrics-api
- baseURL: https://api.streetlightdata.com/satc/v1
  baseurl_source: declared
  description: The Segment Count API from StreetLight Data, for segment count.
  name: StreetLight Data Segment Count API
  slug: streetlight-data-segment-count-api
- baseURL: https://insight.streetlightdata.com/api/v2/
  baseurl_source: declared
  description: The Tags API from StreetLight Data, for tags.
  name: StreetLight Data Tags API
  slug: streetlight-data-tags-api
- baseURL: https://api.streetlightdata.com/satc/v1
  baseurl_source: declared
  description: The Usage API from StreetLight Data, for usage.
  name: StreetLight Data Usage API
  slug: streetlight-data-usage-api
- baseURL: https://insight.streetlightdata.com/api/v2/
  baseurl_source: declared
  description: The Zones API from StreetLight Data, for zones.
  name: StreetLight Data Zones API
  slug: streetlight-data-zones-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/streetlight-data/agentic-access/streetlight-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streetlight-data-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/streetlight-data/rate-limits/streetlight-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/streetlight-data-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/streetlight-data/rules/streetlight-data-rules.yml
  title: ''
  type: Spectral
  url: rules/streetlight-data-rules.yml
- group: design
  href: https://artifacts.apis.io/streetlight-data/json-ld/streetlight-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streetlight-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/streetlight-data/vocabulary/streetlight-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streetlight-data-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/streetlight-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/streetlight-data/data-model/streetlight-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streetlight-data-data-model.yml
- group: design
  href: https://artifacts.apis.io/streetlight-data/conventions/streetlight-data-conventions.yml
  title: ''
  type: Conventions
  url: conventions/streetlight-data-conventions.yml
- group: auth
  href: https://artifacts.apis.io/streetlight-data/authentication/streetlight-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streetlight-data-authentication.yml
- group: design
  href: https://artifacts.apis.io/streetlight-data/errors/streetlight-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streetlight-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streetlight-data/conformance/streetlight-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streetlight-data-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streetlight-data/llms/streetlight-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streetlight-data-llms.txt
- group: agent
  href: https://artifacts.apis.io/streetlight-data/well-known/streetlight-data-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streetlight-data-well-known.yml
- group: other
  href: https://artifacts.apis.io/streetlight-data/hosts/streetlight-data-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streetlight-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/streetlight-data/vendors/streetlight-data-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/streetlight-data-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.streetlightdata.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.streetlightdata.com/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.streetlightdata.com/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.streetlightdata.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.streetlightdata.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.streetlightdata.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developer.streetlightdata.com/
- group: auth
  href: https://artifacts.apis.io/streetlight-data/security/streetlight-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streetlight-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.streetlightdata.com/
created: '2026-12-22'
description: StreetLight Data provides transportation data solutions, offering real‑time and historical traffic, mobility, and infrastructure analytics for governments, businesses, and consultants. Their platform delivers large‑scale datasets via APIs and batch downloads, supporting planning, congestion management, freight logistics, safety studies, and EV charging deployment. StreetLight Data’s services enable data‑driven decisions to improve mobility, reduce emissions, and enhance transportation system efficiency.
image: https://www.streetlightdata.com/wp-content/uploads/2025/01/Facebook-LinkedIn-1-1024x538.png
json_schemas:
- name: analysisUpdateSuccess
  property_count: 3
  slug: streetlight-data-analysis-update-success
- name: createSuccess
  property_count: 3
  slug: streetlight-data-create-success
- name: DayType
  property_count: 0
  slug: streetlight-data-day-type
- name: geojson_point
  property_count: 2
  slug: streetlight-data-geojson-point
- name: geojson_polygon
  property_count: 2
  slug: streetlight-data-geojson-polygon
- name: GeometryResponse
  property_count: 6
  slug: streetlight-data-geometry-response
- name: metricsExample
  property_count: 0
  slug: streetlight-data-metrics-example
- name: MetricsFieldName
  property_count: 0
  slug: streetlight-data-metrics-field-name
- name: MetricsResponse
  property_count: 9
  slug: streetlight-data-metrics-response
- name: QueryDateRange
  property_count: 2
  slug: streetlight-data-query-date-range
- name: QueryDateRanges
  property_count: 0
  slug: streetlight-data-query-date-ranges
- name: zones
  property_count: 2
  slug: streetlight-data-zones
jsonld:
- class_count: 27
  name: Streetlight Data Context
  property_count: 34
  slug: streetlight-data-context
layout: provider
modified: '2026-12-22'
name: StreetLight Data
nav: Providers
network: true
overview: 'StreetLight Data publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analyses API, Date Ranges API, Debug API, and 7 more. Tagged areas include Company, Transportation, Data, and Analytics.


  The StreetLight Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StreetLight Data''s developer surface includes authentication, pricing, getting-started guide, changelog, engineering blog, API reference, documentation, and 17 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 3
  name: StreetLight Data Rate Limits
  slug: streetlight-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: StreetLight Data API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 8
  slug: streetlight-data-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StreetLight Data Authentication
  slug: streetlight-data-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StreetLight Data Domain Security
  slug: streetlight-data-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: streetlight-data-geometry-fetch
  slug: streetlight-data-geometry-fetch
  url: https://artifacts.apis.io/streetlight-data/skills/streetlight-data-geometry-fetch.md
- name: streetlight-data-run-analysis
  slug: streetlight-data-run-analysis
  url: https://artifacts.apis.io/streetlight-data/skills/streetlight-data-run-analysis.md
- name: streetlight-data-tag-an-analysis
  slug: streetlight-data-tag-an-analysis
  url: https://artifacts.apis.io/streetlight-data/skills/streetlight-data-tag-an-analysis.md
- name: streetlight-data-zone-management
  slug: streetlight-data-zone-management
  url: https://artifacts.apis.io/streetlight-data/skills/streetlight-data-zone-management.md
slug: streetlight-data
tags:
- Company
- Transportation
- Data
- Analytics
website: https://www.streetlightdata.com/
---
