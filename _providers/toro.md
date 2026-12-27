---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
- acting_count: 13
  human_in_the_loop: 1
  name: Toro Agentic Access
  operation_count: 34
  slug: toro-agentic-access
  summary_line: 34 operations · 13 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Toro myTurf Pro is a web-based equipment management solution for golf courses and sports fields that provides fleet tracking, maintenance scheduling, work orders, parts management, and equipment healt
  name: Toro myTurf
  slug: myturf
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Manage crew members and assignments
  name: Toro Crews API
  slug: toro-crews-api
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Manage customer accounts and contacts
  name: Toro Customers API
  slug: toro-customers-api
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Track and manage landscaping equipment
  name: Toro Equipment API
  slug: toro-equipment-api
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Generate and manage customer invoices
  name: Toro Invoices API
  slug: toro-invoices-api
- baseURL: https://api.intellidash.toro.com/v1
  baseurl_source: spec
  description: Control and monitor irrigation systems
  name: Toro Irrigation API
  slug: toro-irrigation-api
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Create and track landscaping jobs and work orders
  name: Toro Jobs API
  slug: toro-jobs-api
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Process and manage customer payments
  name: Toro Payments API
  slug: toro-payments-api
- baseURL: https://api.intellidash.toro.com/v1
  baseurl_source: spec
  description: Agronomic and operational reports
  name: Toro Reports API
  slug: toro-reports-api
- baseURL: https://api.horizon360.toro.com/v1
  baseurl_source: spec
  description: Manage crew and job scheduling
  name: Toro Schedules API
  slug: toro-schedules-api
- baseURL: https://api.intellidash.toro.com/v1
  baseurl_source: spec
  description: Environmental and soil sensor data
  name: Toro Sensors API
  slug: toro-sensors-api
- baseURL: https://api.intellidash.toro.com/v1
  baseurl_source: spec
  description: Irrigation zone management
  name: Toro Zones API
  slug: toro-zones-api
artifact_total: 39
collections:
- collection_type: open
  name: Toro Horizon360 Crews API
  slug: open-toro-crews-api
- collection_type: open
  name: Toro Horizon360 Crews Customers API
  slug: open-toro-customers-api
- collection_type: open
  name: Toro Horizon360 Crews Equipment API
  slug: open-toro-equipment-api
- collection_type: open
  name: Toro Horizon360
  slug: open-toro-horizon360
- collection_type: open
  name: Toro IntelliDash
  slug: open-toro-intellidash
- collection_type: open
  name: Toro Horizon360 Crews Invoices API
  slug: open-toro-invoices-api
- collection_type: open
  name: Toro Horizon360 Crews Irrigation API
  slug: open-toro-irrigation-api
- collection_type: open
  name: Toro Horizon360 Crews Jobs API
  slug: open-toro-jobs-api
- collection_type: open
  name: Toro Horizon360 Crews Payments API
  slug: open-toro-payments-api
- collection_type: open
  name: Toro Horizon360 Crews Reports API
  slug: open-toro-reports-api
- collection_type: open
  name: Toro Horizon360 Crews Schedules API
  slug: open-toro-schedules-api
- collection_type: open
  name: Toro Horizon360 Crews Sensors API
  slug: open-toro-sensors-api
- collection_type: open
  name: Toro Horizon360 Crews Zones API
  slug: open-toro-zones-api
common:
- group: commercial
  href: https://artifacts.apis.io/toro/plans/toro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toro/rate-limits/toro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toro/finops/toro-finops.yml
  title: ''
  type: FinOps
  url: finops/toro-finops.yml
- group: other
  href: https://artifacts.apis.io/toro/capabilities/toro-capability-edges.yml
  title: Toro Business Capability Map
  type: CapabilityMap
  url: capabilities/toro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toro/agentic-access/toro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toro/security/toro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toro/authentication/toro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toro-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.thetorocompany.com/
- group: other
  title: ''
  type: Developer
  url: https://www.thetorocompany.com/smart-connected-products
- group: company
  title: ''
  type: Blog
  url: https://newsroom.toro.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-toro-company
- group: design
  href: https://artifacts.apis.io/toro/rules/toro-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/toro-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/toro/vocabulary/toro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toro/json-ld/toro-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/toro-context.jsonld
created: '2025-02-25'
description: The Toro Company is a leading worldwide provider of innovative solutions for the outdoor environment, including turf and landscape maintenance, snow and ice management, underground utility construction, rental and specialty construction, and irrigation and outdoor lighting solutions. Toro offers smart connected products including IntelliDash for golf course management, Horizon360 for landscape business management, Lynx Central Control for irrigation, and myTurf Pro for equipment fleet management.
examples:
- key_count: 2
  name: Toro Get Irrigation Status Example
  slug: toro-get-irrigation-status-example
- key_count: 2
  name: Toro List Customers Example
  slug: toro-list-customers-example
finops:
- has_sources: true
  method: generated
  name: Toro Finops
  primary_unit: month
  service_category: Connected Products & Field Service SaaS
  slug: toro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toro.png
json_schemas:
- name: Customer
  property_count: 8
  slug: toro-customer
- name: Job
  property_count: 14
  slug: toro-job
json_structures:
- name: Toro Customer Structure
  property_count: 0
  slug: toro-customer-structure
jsonld:
- class_count: 55
  name: Toro Context
  property_count: 0
  slug: toro-context
layout: provider
modified: '2026-05-19'
name: Toro
nav: Providers
network: true
overview: 'Toro publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Crews API, Customers API, Equipment API, and 9 more. Tagged areas include Landscaping, Irrigation, Golf, Equipment, and Smart Connected Products.


  The Toro catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Toro''s developer surface includes authentication, engineering blog, and 12 more developer resources.'
plans:
- name: Toro Plans Pricing
  plan_count: 4
  slug: toro-plans-pricing
press:
- date: ''
  title: Tornado Infrastructure Equipment Securityholders Approve ...
  url: https://www.palmbeachdailynews.com/press-release/story/14829/tornado-infrastructure-equipment-securityholders-approve-arrangement-with-the-toro-company/
- date: ''
  title: Guillermo del Toro said, “I would rather die than use AI.”
  url: https://www.linkedin.com/posts/rosacamero_guillermo-del-toro-said-i-would-rather-activity-7393552851609731072-WI3A
- date: ''
  title: Autonomous Solutions
  url: https://www.thetorocompany.com/autonomous-solutions
- date: ''
  title: Guillermo del Toro Denounces AI While Accepting ' ...
  url: https://www.reddit.com/r/movies/comments/1pbvfzr/guillermo_del_toro_denounces_ai_while_accepting/
- date: ''
  title: tbh me anytime del Toro speaks, but the anti-ai stance is * ...
  url: https://www.facebook.com/groups/1404116417142065/posts/1817161845837518/
random_paper: 12
rate_limits:
- limit_count: 1
  name: Toro Rate Limits
  slug: toro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Toro — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: toro-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Toro API Rules
  rule_count: 19
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 14
  slug: toro-spectral-rules
score:
  band: thin
  composite: 30.0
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
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 57.1
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Toro Authentication
  slug: toro-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Toro Domain Security
  slug: toro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toro
tags:
- Landscaping
- Irrigation
- Golf
- Equipment
- Smart Connected Products
- Fleet Management
- Turf Management
- Fortune 1000
website: https://www.thetorocompany.com/
---
