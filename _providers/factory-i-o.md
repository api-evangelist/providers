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
    openapi_examples: verified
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: FACTORY I/O Agentic Access
  operation_count: 15
  slug: factory-i-o-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 1
apis:
- description: 'The web server in Factory I/O exposes a REST API for reading and writing simulation values from external clients. The web server uses conventional HTTP response codes to indicate success or failure: 2'
  name: FACTORY I/O Web API
  slug: factory-i-o
- baseURL: http://localhost:7410
  baseurl_source: spec
  description: Operations for reading and writing tag values by ID
  name: FACTORY I/O Tag Values API
  slug: factory-i-o-tag-values-api
- baseURL: http://localhost:7410
  baseurl_source: spec
  description: Operations for reading and writing tag values by name
  name: FACTORY I/O Tag Values by Name API
  slug: factory-i-o-tag-values-by-name-api
- baseURL: http://localhost:7410
  baseurl_source: spec
  description: Operations for listing and querying scene tags
  name: FACTORY I/O Tags API
  slug: factory-i-o-tags-api
artifact_total: 22
collections:
- collection_type: open
  name: FACTORY I/O Web Tag Values API
  slug: open-factory-i-o-tag-values-api
- collection_type: open
  name: FACTORY I/O Web Tag Values Tag Values by Name API
  slug: open-factory-i-o-tag-values-by-name-api
- collection_type: open
  name: FACTORY I/O Web Tag Values Tags API
  slug: open-factory-i-o-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/factory-i-o/plans/factory-i-o-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factory-i-o-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/factory-i-o/rate-limits/factory-i-o-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factory-i-o-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/factory-i-o/finops/factory-i-o-finops.yml
  title: ''
  type: FinOps
  url: finops/factory-i-o-finops.yml
- group: agent
  href: https://artifacts.apis.io/factory-i-o/agentic-access/factory-i-o-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factory-i-o-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/factory-i-o/security/factory-i-o-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factory-i-o-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factoryio.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.factoryio.com/
- group: company
  title: ''
  type: Blog
  url: https://factoryio.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RealGames
created: '2025-03-01'
description: FACTORY I/O is a software simulation tool that allows users to create and simulate industrial automation systems in a virtual environment. It provides a realistic and interactive platform for training, testing, and troubleshooting automation processes without the need for physical equipment. Users can design their own control systems, program PLCs, and observe the behavior of machines and processes in real-time.
examples:
- key_count: 2
  name: FACTORY I/O Get Tag Values Example
  slug: factory-i-o-get-tag-values-example
- key_count: 2
  name: FACTORY I/O List Tags Example
  slug: factory-i-o-list-tags-example
- key_count: 2
  name: FACTORY I/O Set Tag Values Example
  slug: factory-i-o-set-tag-values-example
finops:
- has_sources: false
  method: generated
  name: FACTORY I/O Finops
  primary_unit: request
  service_category: API
  slug: factory-i-o-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/factory-i-o.png
json_schemas:
- name: Tag
  property_count: 10
  slug: factory-i-o-tag
- name: TagValueResult
  property_count: 5
  slug: factory-i-o-tag-value
json_structures:
- name: FACTORY I/O Tag Structure
  property_count: 0
  slug: factory-i-o-tag-structure
- name: FACTORY I/O Tag Value Structure
  property_count: 0
  slug: factory-i-o-tag-value-structure
jsonld:
- class_count: 6
  name: Factory I O Context
  property_count: 11
  slug: factory-i-o-context
layout: provider
modified: '2026-04-28'
name: FACTORY I/O
nav: Providers
network: true
overview: 'FACTORY I/O publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Tag Values API, Tag Values by Name API, Tags API, and 1 more. Tagged areas include Industrial Automation, Simulation, and Software Simulation.


  The FACTORY I/O catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  FACTORY I/O''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: FACTORY I/O Plans Pricing
  plan_count: 3
  slug: factory-i-o-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: FACTORY I/O Rate Limits
  slug: factory-i-o-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FACTORY I/O — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: factory-i-o-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: FACTORY I/O API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 4
  slug: factory-i-o-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 55.5
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/factory-i-o/factory-i-o-2026-06-20T181011.png
security:
- kind: domain-security
  name: FACTORY I/O Domain Security
  slug: factory-i-o-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: factory-i-o
tags:
- Industrial Automation
- Simulation
- Software Simulation
website: https://factoryio.com
---
