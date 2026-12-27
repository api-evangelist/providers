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
    markdown_negotiation: true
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Orbital Agentic Access
  operation_count: 18
  slug: orbital-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 2
apis:
- baseURL: https://localhost:9022
  baseurl_source: spec
  description: The Caches API from Orbital — 1 operation(s) for caches.
  name: Orbital Caches API
  slug: orbital-caches-api
- baseURL: https://localhost:9022
  baseurl_source: spec
  description: The Connections API from Orbital — 2 operation(s) for connections.
  name: Orbital Connections API
  slug: orbital-connections-api
- baseURL: https://localhost:9022
  baseurl_source: spec
  description: The Schemas API from Orbital — 2 operation(s) for schemas.
  name: Orbital Schemas API
  slug: orbital-schemas-api
- baseURL: https://localhost:9022
  baseurl_source: spec
  description: The Services API from Orbital — 2 operation(s) for services.
  name: Orbital Services API
  slug: orbital-services-api
- baseURL: https://localhost:9022
  baseurl_source: spec
  description: The Taxiql API from Orbital — 1 operation(s) for taxiql.
  name: Orbital Taxiql API
  slug: orbital-taxiql-api
- baseURL: https://localhost:9022
  baseurl_source: spec
  description: The Types API from Orbital — 2 operation(s) for types.
  name: Orbital Types API
  slug: orbital-types-api
artifact_total: 27
collections:
- collection_type: open
  name: Orbital Query Caches API
  slug: open-orbital-caches-api
- collection_type: open
  name: Orbital Query Caches Connections API
  slug: open-orbital-connections-api
- collection_type: open
  name: Orbital Query API
  slug: open-orbital-query-api
- collection_type: open
  name: Orbital Schema Management API
  slug: open-orbital-schema-management-api
- collection_type: open
  name: Orbital Query Caches Schemas API
  slug: open-orbital-schemas-api
- collection_type: open
  name: Orbital Query Caches Services API
  slug: open-orbital-services-api
- collection_type: open
  name: Orbital Query Caches Taxiql API
  slug: open-orbital-taxiql-api
- collection_type: open
  name: Orbital Query Caches Types API
  slug: open-orbital-types-api
common:
- group: commercial
  href: https://artifacts.apis.io/orbital/plans/orbital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orbital/rate-limits/orbital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbital/finops/orbital-finops.yml
  title: ''
  type: FinOps
  url: finops/orbital-finops.yml
- group: agent
  href: https://artifacts.apis.io/orbital/agentic-access/orbital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orbital-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orbital/security/orbital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbital-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orbital-finance
- group: company
  title: Orbital - Automated integration for modern dev teams.
  type: Website
  url: https://orbitalhq.com/
- group: docs
  title: Getting started - Orbital
  type: Documentation
  url: https://orbitalhq.com/docs
- group: operate
  title: Changelog - Orbital
  type: ChangeLog
  url: https://orbitalhq.com/changelog
- group: commercial
  title: Pricing - Orbital
  type: Pricing
  url: https://orbitalhq.com/pricing
- group: company
  title: Blog - Orbital
  type: Blog
  url: https://orbitalhq.com/blog
- group: agent
  title: ''
  type: LlmsText
  url: https://orbitalhq.com/llms.txt
created: '2026-01-05'
description: Orbital is a data gateway and integration platform that connects APIs, databases, event streams, and other data sources without requiring glue code or manual integration maintenance. The platform delivers self-repairing integrations through instant, on-the-fly orchestration that automatically adapts as APIs and schemas evolve, eliminating the need to write resolvers, generate API clients, or maintain YAML mapping files.
finops:
- has_sources: false
  method: generated
  name: Orbital Finops
  primary_unit: request
  service_category: API
  slug: orbital-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orbital.png
json_schemas:
- name: Orbital Cache
  property_count: 3
  slug: cache
- name: Orbital Connection
  property_count: 6
  slug: connection
- name: Orbital Query
  property_count: 5
  slug: query
- name: Orbital Schema
  property_count: 8
  slug: schema
- name: Orbital Service
  property_count: 7
  slug: service
- name: Orbital Type
  property_count: 5
  slug: type
jsonld:
- class_count: 35
  name: Orbital Context
  property_count: 0
  slug: orbital-context
layout: provider
modified: '2026-05-19'
name: Orbital
nav: Providers
network: true
overview: 'Orbital publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Caches API, Connections API, Schemas API, and 3 more. Tagged areas include Data and Gateways.


  The Orbital catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orbital''s developer surface includes documentation, changelog, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Orbital Plans Pricing
  plan_count: 3
  slug: orbital-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Orbital Rate Limits
  slug: orbital-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Orbital — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: orbital-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.9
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
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 64.3
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/orbital/orbital-2026-06-20T191159.png
security:
- kind: domain-security
  name: Orbital Domain Security
  slug: orbital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbital
tags:
- Data
- Gateways
website: https://orbitalhq.com/
---
