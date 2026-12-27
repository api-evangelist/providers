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
    agent_skills: partial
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RapiDoc Agentic Access
  operation_count: 3
  slug: rapidoc-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://rapidocweb.com
  baseurl_source: spec
  description: RapiDoc web component configuration attributes for general settings, colors and fonts, navigation bar, layout, sections, schema, and API server options.
  name: RapiDoc Configuration API
  slug: rapidoc-configuration-api
artifact_total: 20
collections:
- collection_type: open
  name: RapiDoc Configuration API
  slug: open-rapidoc-configuration-api
- collection_type: open
  name: RapiDoc API
  slug: open-rapidoc-rapidoc
common:
- group: commercial
  href: https://artifacts.apis.io/rapidoc/plans/rapidoc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapidoc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rapidoc/rate-limits/rapidoc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rapidoc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rapidoc/finops/rapidoc-finops.yml
  title: ''
  type: FinOps
  url: finops/rapidoc-finops.yml
- group: company
  title: ''
  type: Website
  url: https://rapidocweb.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rapi-doc/RapiDoc/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/rapi-doc/RapiDoc/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/rapi-doc/RapiDoc/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/rapi-doc/RapiDoc/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/rapidoc/agentic-access/rapidoc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rapidoc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rapidoc/security/rapidoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidoc-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rapidoc-app
- group: docs
  title: RapiDoc API Reference
  type: Documentation
  url: https://rapidocweb.com/api.html
- group: build
  title: RapiDoc Examples and Demos
  type: Examples
  url: https://rapidocweb.com/examples.html
- group: start
  title: RapiDoc Quick Start
  type: GettingStarted
  url: https://rapidocweb.com/quickstart.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/rapi-doc/RapiDoc
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/rapidoc
- group: design
  href: https://artifacts.apis.io/rapidoc/vocabulary/rapidoc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rapidoc-vocabulary.yml
created: '2025-01-08'
description: RapiDoc is a web component that allows developers to easily integrate interactive documentation for their APIs. It provides a user-friendly interface for exploring and testing API endpoints, displaying detailed information about request and response parameters, and offering code examples in multiple programming languages. RapiDoc also supports authentication methods, response validation, and custom theming options to tailor the documentation to a specific brand or project.
examples:
- key_count: 3
  name: RapiDoc Basic Embed Example
  slug: rapidoc-basic-embed-example
- key_count: 3
  name: RapiDoc Branded Embed Example
  slug: rapidoc-branded-embed-example
- key_count: 3
  name: RapiDoc Javascript Api Example
  slug: rapidoc-javascript-api-example
finops:
- has_sources: false
  method: generated
  name: RapiDoc Finops
  primary_unit: request
  service_category: API
  slug: rapidoc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rapidoc.png
json_schemas:
- name: RapiDoc Web Component Configuration
  property_count: 55
  slug: rapidoc-configuration
- name: RapiDoc Events
  property_count: 5
  slug: rapidoc-events
- name: RapiDoc Slots
  property_count: 9
  slug: rapidoc-slots
json_structures:
- name: RapiDoc Configuration Structure
  property_count: 0
  slug: rapidoc-configuration-structure
- name: RapiDoc Events Structure
  property_count: 0
  slug: rapidoc-events-structure
- name: RapiDoc Slots Structure
  property_count: 0
  slug: rapidoc-slots-structure
jsonld:
- class_count: 0
  name: Rapidoc Context
  property_count: 6
  slug: rapidoc-context
layout: provider
modified: '2026-09-16'
name: RapiDoc
nav: Providers
network: true
overview: 'RapiDoc publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Configuration API. Tagged areas include Documentation, Platform, Web Components, and OpenAPI.


  The RapiDoc catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RapiDoc''s developer surface includes documentation, code examples, getting-started guide, and 14 more developer resources.'
plans:
- name: RapiDoc Plans Pricing
  plan_count: 3
  slug: rapidoc-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: RapiDoc Rate Limits
  slug: rapidoc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RapiDoc — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rapidoc-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: RapiDoc API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 3
  slug: rapidoc-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 1.69
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 33.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 64.7
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rapidoc/rapidoc-2026-06-20T192601.png
security:
- kind: domain-security
  name: RapiDoc Domain Security
  slug: rapidoc-domain-security
  summary_line: TLSv1.3
slug: rapidoc
tags:
- Documentation
- Platform
- Web Components
- OpenAPI
website: https://rapidocweb.com
---
