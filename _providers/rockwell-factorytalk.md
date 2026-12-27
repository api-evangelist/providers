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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Rockwell FactoryTalk Agentic Access
  operation_count: 10
  slug: rockwell-factorytalk-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.factorytalk.example.com
  baseurl_source: declared
  description: Rockwell FactoryTalk Hub provides cloud-based industrial API services for connecting FactoryTalk software applications, enabling centralized identity management, software licensing, and connected fact
  name: Rockwell FactoryTalk Hub API
  slug: factorytalk-hub-api
- description: Rockwell Automation FactoryTalk Logix Designer provides programmatic access to Logix controller programming, allowing version control integration, CI/CD pipeline automation, and export of L5X controll
  name: Rockwell FactoryTalk Logix Designer API
  slug: logix-designer-api
- baseURL: https://api.factorytalk.example.com
  baseurl_source: declared
  description: Alarm and event management
  name: rockwell-factorytalk Alarms API
  slug: rockwell-factorytalk-alarms-api
- baseURL: https://api.factorytalk.example.com
  baseurl_source: declared
  description: Recipe management
  name: rockwell-factorytalk Recipes API
  slug: rockwell-factorytalk-recipes-api
- baseURL: https://api.factorytalk.example.com
  baseurl_source: declared
  description: The Tags API from rockwell-factorytalk — 3 operation(s) for tags.
  name: rockwell-factorytalk Tags API
  slug: rockwell-factorytalk-tags-api
- baseURL: https://api.factorytalk.example.com
  baseurl_source: declared
  description: Historical trend data retrieval
  name: rockwell-factorytalk TrendData API
  slug: rockwell-factorytalk-trenddata-api
artifact_total: 27
asyncapis:
- description: Rockwell FactoryTalk Hub provides real-time industrial event streaming via webhooks and subscriptions. Events include tag value changes, alarm activations, and device connectivity notifications for co
  name: Rockwell FactoryTalk Hub Real-Time Events API
  slug: rockwell-factorytalk-realtime-asyncapi
collections:
- collection_type: open
  name: Rockwell FactoryTalk Optix REST Alarms API
  slug: open-rockwell-factorytalk-alarms-api
- collection_type: open
  name: Rockwell FactoryTalk Optix REST API
  slug: open-rockwell-factorytalk-optix
- collection_type: open
  name: Rockwell FactoryTalk Optix REST Alarms Recipes API
  slug: open-rockwell-factorytalk-recipes-api
- collection_type: open
  name: Rockwell FactoryTalk Optix REST Alarms Tags API
  slug: open-rockwell-factorytalk-tags-api
- collection_type: open
  name: Rockwell FactoryTalk Optix REST Alarms TrendData API
  slug: open-rockwell-factorytalk-trenddata-api
common:
- group: other
  href: https://artifacts.apis.io/rockwell-factorytalk/capabilities/rockwell-factorytalk-capability-edges.yml
  title: Rockwell FactoryTalk Business Capability Map
  type: CapabilityMap
  url: capabilities/rockwell-factorytalk-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rockwell-factorytalk/plans/rockwell-factorytalk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rockwell-factorytalk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rockwell-factorytalk/rate-limits/rockwell-factorytalk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rockwell-factorytalk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rockwell-factorytalk/finops/rockwell-factorytalk-finops.yml
  title: ''
  type: FinOps
  url: finops/rockwell-factorytalk-finops.yml
- group: agent
  href: https://artifacts.apis.io/rockwell-factorytalk/agentic-access/rockwell-factorytalk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rockwell-factorytalk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-factorytalk/security/rockwell-factorytalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rockwell-factorytalk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-factorytalk/authentication/rockwell-factorytalk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rockwell-factorytalk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-factorytalk/scopes/rockwell-factorytalk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rockwell-factorytalk-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://www.rockwellautomation.com/en-us/products/software/factorytalk.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rockwellautomation.com/en/products/software/factorytalk/
- group: company
  title: ''
  type: Website
  url: https://www.rockwellautomation.com/en-us/
- group: operate
  title: ''
  type: Support
  url: https://www.rockwellautomation.com/en-us/support/
- group: company
  title: ''
  type: Blog
  url: https://www.rockwellautomation.com/en-us/company/news/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rockwellautomation.com/en-us/company/about-us/legal-notices/privacy-and-cookies-policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rockwellautomation
- group: docs
  href: https://artifacts.apis.io/rockwell-factorytalk/openapi/_original/rockwell-factorytalk-optix-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/rockwell-factorytalk-optix-openapi.yml
- group: docs
  href: https://artifacts.apis.io/rockwell-factorytalk/asyncapi/rockwell-factorytalk-realtime-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/rockwell-factorytalk-realtime-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/rockwell-factorytalk/json-schema/rockwell-factorytalk-tag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rockwell-factorytalk-tag-schema.json
- group: design
  href: https://artifacts.apis.io/rockwell-factorytalk/json-ld/rockwell-factorytalk-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/rockwell-factorytalk-context.jsonld
- group: design
  href: https://artifacts.apis.io/rockwell-factorytalk/json-structure/rockwell-factorytalk-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/rockwell-factorytalk-structure.json
- group: design
  href: https://artifacts.apis.io/rockwell-factorytalk/vocabulary/rockwell-factorytalk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rockwell-factorytalk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rockwell-factorytalk/rules/rockwell-factorytalk-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/rockwell-factorytalk-rules.yml
description: Rockwell FactoryTalk is a portfolio of software products by Rockwell Automation that supports the design, operation, and maintenance of industrial control systems and connected manufacturing operations.
examples:
- key_count: 5
  name: Factorytalk List Alarms Example
  slug: factorytalk-list-alarms-example
- key_count: 5
  name: Factorytalk Read Tag Values Example
  slug: factorytalk-read-tag-values-example
finops:
- has_sources: true
  method: generated
  name: Rockwell FactoryTalk Finops
  primary_unit: ''
  service_category: Industrial Automation Software
  slug: rockwell-factorytalk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rockwell-factorytalk.png
json_schemas:
- name: Rockwell FactoryTalk Tag
  property_count: 9
  slug: rockwell-factorytalk-tag
json_structures:
- name: Rockwell FactoryTalk Structure
  property_count: 0
  slug: rockwell-factorytalk-structure
jsonld:
- class_count: 0
  name: Rockwell Factorytalk Context
  property_count: 26
  slug: rockwell-factorytalk-context
layout: provider
modified: '2026-09-16'
name: Rockwell FactoryTalk
nav: Providers
network: true
overview: 'Rockwell FactoryTalk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Hub API, rockwell-factorytalk Alarms API, rockwell-factorytalk Recipes API, and 3 more. Tagged areas include Automation, Manufacturing, Cloud, and Recipes.


  The Rockwell FactoryTalk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Rockwell FactoryTalk''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: Rockwell FactoryTalk Plans Pricing
  plan_count: 1
  slug: rockwell-factorytalk-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Rockwell FactoryTalk Rate Limits
  slug: rockwell-factorytalk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Rockwell FactoryTalk — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: rockwell-factorytalk-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rockwell FactoryTalk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rockwell-factorytalk-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Rockwell FactoryTalk API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 5
  slug: rockwell-factorytalk-rules
scopes:
- name: Rockwell FactoryTalk Scopes
  scope_count: 3
  slug: rockwell-factorytalk-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 61.3
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rockwell-factorytalk/rockwell-factorytalk-2026-06-20T193201.png
security:
- kind: authentication
  name: Rockwell FactoryTalk Authentication
  slug: rockwell-factorytalk-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Rockwell FactoryTalk Domain Security
  slug: rockwell-factorytalk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rockwell-factorytalk
tags:
- Automation
- Manufacturing
- Cloud
- Recipes
website: https://www.rockwellautomation.com/en-us/
---
