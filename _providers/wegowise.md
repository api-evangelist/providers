---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: WegoWise Agentic Access
  operation_count: 33
  slug: wegowise-agentic-access
  summary_line: 33 operations · 16 acting
api_count: 1
apis:
- description: The WegoPro API for multifamily and commercial property portfolios. Provides endpoints for buildings, apartments, areas, meters, raw data, and monthly normalized usage data. The primary API for proper
  name: WegoWise Pro API
  slug: wegowise-pro
- description: 'The WegoData API for data-only accounts. Enables meter management and automated utility data import without the full building structure hierarchy. Supports all utility types: Electric, Gas, Oil, Water'
  name: WegoWise Data API
  slug: wegowise-data
- description: Public endpoints accessible without authentication. Provides a list of utility companies supported for automated data import, useful for finding utility_company_id values when configuring meters.
  name: WegoWise Public API
  slug: wegowise-public
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Manage apartment and unit records within buildings
  name: WegoWise Apartments API
  slug: wegowise-apartments-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Manage commercial building area records
  name: WegoWise Areas API
  slug: wegowise-areas-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Manage building records in a portfolio
  name: WegoWise Buildings API
  slug: wegowise-buildings-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Manage development (property portfolio group) records
  name: WegoWise Developments API
  slug: wegowise-developments-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Track utility meters for buildings, apartments, and areas
  name: WegoWise Meters API
  slug: wegowise-meters-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Retrieve and submit raw and aggregated utility usage datapoints
  name: WegoWise Usage Data API
  slug: wegowise-usage-data-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  conformant_ops: 0
  description: Public list of supported utility companies
  name: WegoWise Utility Companies API
  slug: wegowise-utility-companies-api
- baseURL: https://www.wegowise.com
  baseurl_source: spec
  description: Manage automated utility data import credentials
  name: WegoWise Utility Logins API
  slug: wegowise-utility-logins-api
artifact_total: 34
collections:
- collection_type: open
  name: WegoWise Apartments API
  slug: open-wegowise-apartments-api
- collection_type: open
  name: WegoWise Apartments Areas API
  slug: open-wegowise-areas-api
- collection_type: open
  name: WegoWise Apartments Buildings API
  slug: open-wegowise-buildings-api
- collection_type: open
  name: WegoWise Apartments Developments API
  slug: open-wegowise-developments-api
- collection_type: open
  name: WegoWise Apartments Meters API
  slug: open-wegowise-meters-api
- collection_type: open
  name: WegoWise Apartments Usage Data API
  slug: open-wegowise-usage-data-api
- collection_type: open
  name: WegoWise Apartments Utility Companies API
  slug: open-wegowise-utility-companies-api
- collection_type: open
  name: WegoWise Apartments Utility Logins API
  slug: open-wegowise-utility-logins-api
- collection_type: open
  name: WegoWise API
  slug: open-wegowise
common:
- group: commercial
  href: https://artifacts.apis.io/wegowise/plans/wegowise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wegowise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wegowise/rate-limits/wegowise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wegowise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wegowise/finops/wegowise-finops.yml
  title: ''
  type: FinOps
  url: finops/wegowise-finops.yml
- group: agent
  href: https://artifacts.apis.io/wegowise/agentic-access/wegowise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wegowise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wegowise/security/wegowise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wegowise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wegowise/authentication/wegowise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wegowise-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wegowise
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wegowise-inc
- group: docs
  title: ''
  type: Documentation
  url: https://www.wegowise.com/api
- group: company
  title: ''
  type: Website
  url: https://www.wegowise.com
- group: other
  title: ''
  type: Product Tour
  url: https://www.wegowise.com/tour
- group: other
  title: ''
  type: Energy Service Providers
  url: https://www.wegowise.com/customer-profiles/energy-service-providers
- group: auth
  title: ''
  type: Compliance
  url: https://www.wegowise.com/compliance
- group: company
  title: ''
  type: Blog
  url: http://blog.wegowise.com/
- group: design
  href: https://artifacts.apis.io/wegowise/rules/wegowise-rules.yml
  title: ''
  type: SpectralRules
  url: rules/wegowise-rules.yml
- group: design
  href: https://artifacts.apis.io/wegowise/vocabulary/wegowise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wegowise-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wegowise/json-ld/wegowise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wegowise-context.jsonld
created: '2025-05-02'
description: WegoWise (now Comply by Measurabl) is a building energy and water benchmarking platform enabling property owners, managers, and energy service providers to programmatically manage building portfolios, track utility meter data, and benchmark energy and water performance. The REST API supports building management, apartment and commercial area tracking, utility meter data import, and normalized monthly usage analytics across multifamily and commercial properties.
examples:
- key_count: 4
  name: WegoWise Building Data Example
  slug: wegowise-building-data-example
- key_count: 4
  name: WegoWise List Buildings Example
  slug: wegowise-list-buildings-example
finops:
- has_sources: true
  method: generated
  name: WegoWise Finops
  primary_unit: ''
  service_category: Building Energy / Benchmarking SaaS
  slug: wegowise-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wegowise.png
json_schemas:
- name: WegoWise Building
  property_count: 11
  slug: wegowise-building
- name: WegoWise Utility Meter
  property_count: 10
  slug: wegowise-meter
json_structures:
- name: WegoWise Building Structure
  property_count: 0
  slug: wegowise-building-structure
jsonld:
- class_count: 0
  name: Wegowise Context
  property_count: 24
  slug: wegowise-context
layout: provider
modified: '2026-05-19'
name: WegoWise
nav: Providers
network: true
overview: 'WegoWise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Apartments API, Areas API, Buildings API, and 8 more. Tagged areas include Benchmarking, Building Energy, Energy Efficiency, Multifamily, and Property Management.


  The WegoWise catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WegoWise''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: WegoWise Plans Pricing
  plan_count: 1
  slug: wegowise-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: WegoWise Rate Limits
  slug: wegowise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WegoWise — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wegowise-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: WegoWise API Rules
  rule_count: 12
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 10
  slug: wegowise-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.2
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.58
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 74.0
    developer_ergonomics: 22.1
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wegowise/wegowise-2026-06-20T201345.png
security:
- kind: authentication
  name: WegoWise Authentication
  slug: wegowise-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WegoWise Domain Security
  slug: wegowise-domain-security
  summary_line: TLSv1.2
slug: wegowise
tags:
- Benchmarking
- Building Energy
- Energy Efficiency
- Multifamily
- Property Management
- Utility Data
website: https://www.wegowise.com
---
