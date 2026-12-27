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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Taxi - Describe How Your APIs and Data Relate Agentic Access
  operation_count: 11
  slug: taxi-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- description: TaxiQL is a declarative query language for federated data retrieval across multiple APIs and data sources. Queries specify the desired data structure using semantic types and Taxi automatically discov
  name: TaxiQL Query API
  slug: taxiql-query-api
- description: Orbital is the companion data platform for Taxi that hosts TaxiQL queries, provides a schema registry, and executes federated data integrations across APIs, databases, and streams using Taxi annotatio
  name: Orbital Platform
  slug: orbital-platform
- description: Interactive web-based editor for writing Taxi schemas and TaxiQL queries with live diagram generation and query execution preview.
  name: Taxi Playground
  slug: taxi-playground
- baseURL: https://api.taxilang.org
  baseurl_source: spec
  description: Convert existing specs to Taxi format
  name: Taxi - Describe How Your APIs and Data Relate Conversion API
  slug: taxi-conversion-api
- baseURL: https://api.taxilang.org
  baseurl_source: spec
  description: TaxiQL query execution
  name: Taxi - Describe How Your APIs and Data Relate Queries API
  slug: taxi-queries-api
- baseURL: https://api.taxilang.org
  baseurl_source: spec
  description: Taxi schema management and compilation
  name: Taxi - Describe How Your APIs and Data Relate Schemas API
  slug: taxi-schemas-api
- baseURL: https://api.taxilang.org
  baseurl_source: spec
  description: Service registry operations
  name: Taxi - Describe How Your APIs and Data Relate Services API
  slug: taxi-services-api
- baseURL: https://api.taxilang.org
  baseurl_source: spec
  description: Type registry and discovery
  name: Taxi - Describe How Your APIs and Data Relate Types API
  slug: taxi-types-api
artifact_total: 26
collections:
- collection_type: open
  name: Taxi Language Conversion API
  slug: open-taxi-conversion-api
- collection_type: open
  name: Taxi Language API
  slug: open-taxi-language
- collection_type: open
  name: Taxi Language Conversion Queries API
  slug: open-taxi-queries-api
- collection_type: open
  name: Taxi Language Conversion Schemas API
  slug: open-taxi-schemas-api
- collection_type: open
  name: Taxi Language Conversion Services API
  slug: open-taxi-services-api
- collection_type: open
  name: Taxi Language Conversion Types API
  slug: open-taxi-types-api
common:
- group: commercial
  href: https://artifacts.apis.io/taxi/plans/taxi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taxi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taxi/rate-limits/taxi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taxi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taxi/finops/taxi-finops.yml
  title: ''
  type: FinOps
  url: finops/taxi-finops.yml
- group: agent
  href: https://artifacts.apis.io/taxi/agentic-access/taxi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taxi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/taxi/security/taxi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taxi
- group: company
  title: ''
  type: Website
  url: https://taxilang.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taxilang.org/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/taxilang
- group: other
  title: ''
  type: Playground
  url: https://playground.taxilang.org
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/taxi-lang/shared_invite
- group: docs
  href: https://artifacts.apis.io/taxi/openapi/_original/taxi-language-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/taxi-language-openapi.yml
- group: docs
  href: https://artifacts.apis.io/taxi/json-schema/taxi-schema-definition-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/taxi-schema-definition-schema.json
- group: design
  href: https://artifacts.apis.io/taxi/json-structure/taxi-schema-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/taxi-schema-structure.json
- group: design
  href: https://artifacts.apis.io/taxi/json-ld/taxi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taxi-context.jsonld
- group: design
  href: https://artifacts.apis.io/taxi/vocabulary/taxi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taxi-vocabulary.yml
created: '2026-01-05'
description: Taxi is an open-source language (Apache 2.0) for describing APIs, data models, and how data relates across an entire ecosystem. TaxiQL is a declarative query language that lets consumers define the data they want while Taxi handles orchestration across REST APIs, databases, Kafka topics, gRPC services, and S3 buckets. Taxi eliminates manual integration code by using semantic type annotations to automatically discover data paths and adapt to evolving API schemas.
examples:
- key_count: 2
  name: Taxi - Describe How Your APIs and Data Relate Compile Schema Example
  slug: taxi-compile-schema-example
- key_count: 2
  name: Taxi - Describe How Your APIs and Data Relate Execute Query Example
  slug: taxi-execute-query-example
finops:
- has_sources: true
  method: generated
  name: Taxi - Describe How Your APIs and Data Relate Finops
  primary_unit: subscription-month
  service_category: Data Integration
  slug: taxi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taxi.png
json_schemas:
- name: Taxi Schema Definition
  property_count: 6
  slug: taxi-schema-definition
json_structures:
- name: Taxi - Describe How Your APIs and Data Relate Schema Structure
  property_count: 0
  slug: taxi-schema-structure
jsonld:
- class_count: 24
  name: Taxi Context
  property_count: 0
  slug: taxi-context
layout: provider
modified: '2026-05-19'
name: Taxi - Describe How Your APIs and Data Relate
nav: Providers
network: true
overview: 'Taxi - Describe How Your APIs and Data Relate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Conversion API, Queries API, Schemas API, and 5 more. Tagged areas include API Description, Data Integration, Open Source, Query Language, and Schema.


  The Taxi - Describe How Your APIs and Data Relate catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Taxi - Describe How Your APIs and Data Relate''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: Taxi - Describe How Your APIs and Data Relate Plans Pricing
  plan_count: 7
  slug: taxi-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Taxi - Describe How Your APIs and Data Relate Rate Limits
  slug: taxi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Taxi - Describe How Your APIs and Data Relate — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: taxi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Taxi - Describe How Your APIs and Data Relate API Rules
  rule_count: 16
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 13
  slug: taxi-spectral-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.67
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 56.7
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taxi/taxi-2026-06-20T194934.png
security:
- kind: domain-security
  name: Taxi - Describe How Your APIs and Data Relate Domain Security
  slug: taxi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taxi
tags:
- API Description
- Data Integration
- Open Source
- Query Language
- Schema
- Semantic
website: https://taxilang.org/
---
