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
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: UtilityAPI Agentic Access
  operation_count: 27
  slug: utilityapi-agentic-access
  summary_line: 27 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Customer billing accounts and billing summaries
  name: UtilityAPI Accounting API
  slug: utilityapi-accounting-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Submitted authorizations from utility customers
  name: UtilityAPI Authorizations API
  slug: utilityapi-authorizations-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Utility billing information
  name: UtilityAPI Bills API
  slug: utilityapi-bills-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Webhook events and notifications
  name: UtilityAPI Events API
  slug: utilityapi-events-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Raw or formatted data files linked to other objects
  name: UtilityAPI Files API
  slug: utilityapi-files-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Customer-facing authorization forms management
  name: UtilityAPI Forms API
  slug: utilityapi-forms-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Meter usage intervals
  name: UtilityAPI Intervals API
  slug: utilityapi-intervals-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Utility services and meter data for authorized customers
  name: UtilityAPI Meters API
  slug: utilityapi-meters-api
- baseURL: https://utilityapi.com/api/v2
  baseurl_source: declared
  description: Authorization form templates for formatting customer authorization forms
  name: UtilityAPI Templates API
  slug: utilityapi-templates-api
artifact_total: 35
collections:
- collection_type: open
  name: Utility Accounting API
  slug: open-utilityapi-accounting-api
- collection_type: open
  name: Utility Accounting Authorizations API
  slug: open-utilityapi-authorizations-api
- collection_type: open
  name: Utility Accounting Bills API
  slug: open-utilityapi-bills-api
- collection_type: open
  name: Utility Accounting Events API
  slug: open-utilityapi-events-api
- collection_type: open
  name: Utility Accounting Files API
  slug: open-utilityapi-files-api
- collection_type: open
  name: Utility Accounting Forms API
  slug: open-utilityapi-forms-api
- collection_type: open
  name: Utility Accounting Intervals API
  slug: open-utilityapi-intervals-api
- collection_type: open
  name: Utility Accounting Meters API
  slug: open-utilityapi-meters-api
- collection_type: open
  name: Utility Accounting Templates API
  slug: open-utilityapi-templates-api
- collection_type: open
  name: UtilityAPI
  slug: open-utilityapi
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/utilityapi/overview
- group: commercial
  href: https://artifacts.apis.io/utilityapi/plans/utilityapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/utilityapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/utilityapi/rate-limits/utilityapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/utilityapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/utilityapi/finops/utilityapi-finops.yml
  title: ''
  type: FinOps
  url: finops/utilityapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/utilityapi/agentic-access/utilityapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/utilityapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/utilityapi/security/utilityapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utilityapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/utilityapi/authentication/utilityapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utilityapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utilityapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/utilityapi
- group: company
  title: ''
  type: Website
  url: https://utilityapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://utilityapi.com/docs
- group: start
  title: ''
  type: Signup
  url: https://utilityapi.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://utilityapi.com/pricing
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/utilityapi/refs/heads/main/openapi/utilityapi-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/utilityapi/refs/heads/main/vocabulary/utilityapi-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://utilityapi.com/blog
created: '2025-05-02'
description: UtilityAPI collects, standardizes, and shares utility data seamlessly and securely, providing a platform for accessing energy and utility billing data, meter intervals, and authorization workflows for energy companies, cleantech firms, and developers.
examples:
- key_count: 2
  name: UtilityAPI List Bills Example
  slug: utilityapi-list-bills-example
- key_count: 2
  name: UtilityAPI List Intervals Example
  slug: utilityapi-list-intervals-example
- key_count: 2
  name: UtilityAPI List Meters Example
  slug: utilityapi-list-meters-example
finops:
- has_sources: false
  method: generated
  name: UtilityAPI Finops
  primary_unit: request
  service_category: API
  slug: utilityapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/utilityapi.png
json_schemas:
- name: Bill
  property_count: 8
  slug: utilityapi-bill
- name: Interval
  property_count: 6
  slug: utilityapi-interval
- name: Meter
  property_count: 9
  slug: utilityapi-meter
json_structures:
- name: UtilityAPI Meter Structure
  property_count: 0
  slug: utilityapi-meter-structure
jsonld:
- class_count: 18
  name: Utilityapi Context
  property_count: 2
  slug: utilityapi-context
layout: provider
modified: '2026-05-19'
name: UtilityAPI
nav: Providers
network: true
overview: 'UtilityAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounting API, Authorizations API, Bills API, and 6 more. Tagged areas include Energy, Utilities, Green Button, Billing Data, and Meter Data.


  The UtilityAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  UtilityAPI''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: UtilityAPI Plans Pricing
  plan_count: 3
  slug: utilityapi-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: UtilityAPI Rate Limits
  slug: utilityapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UtilityAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: utilityapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: UtilityAPI API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: utilityapi-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.5
    catalog_earned_first_party: 0.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 75.0
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/utilityapi/utilityapi-2026-06-20T200729.png
security:
- kind: authentication
  name: UtilityAPI Authentication
  slug: utilityapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UtilityAPI Domain Security
  slug: utilityapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: utilityapi
tags:
- Energy
- Utilities
- Green Button
- Billing Data
- Meter Data
- Clean Energy
website: https://utilityapi.com/
---
