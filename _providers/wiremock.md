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
    error_semantics: false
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
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 6
  name: WireMock Agentic Access
  operation_count: 33
  slug: wiremock-agentic-access
  summary_line: 33 operations · 21 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Near misses allow querying of received requests or request patterns according to similarity
  name: WireMock Near Misses API
  slug: wiremock-near-misses-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Stub mapping record and snapshot functions
  name: WireMock Recordings API
  slug: wiremock-recordings-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Logged requests and responses received by the mock service
  name: WireMock Requests API
  slug: wiremock-requests-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Scenarios support modelling of stateful behaviour
  name: WireMock Scenarios API
  slug: wiremock-scenarios-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Operations on stub mappings
  name: WireMock Stub Mappings API
  slug: wiremock-stub-mappings-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Global operations
  name: WireMock System API
  slug: wiremock-system-api
artifact_total: 25
collections:
- collection_type: open
  name: WireMock Admin API
  slug: open-wiremock-admin-api
- collection_type: open
  name: WireMock Admin Near Misses API
  slug: open-wiremock-near-misses-api
- collection_type: open
  name: WireMock Admin Near Misses Recordings API
  slug: open-wiremock-recordings-api
- collection_type: open
  name: WireMock Admin Near Misses Requests API
  slug: open-wiremock-requests-api
- collection_type: open
  name: WireMock Admin Near Misses Scenarios API
  slug: open-wiremock-scenarios-api
- collection_type: open
  name: WireMock Admin Near Misses Stub Mappings API
  slug: open-wiremock-stub-mappings-api
- collection_type: open
  name: WireMock Admin Near Misses System API
  slug: open-wiremock-system-api
common:
- group: commercial
  href: https://artifacts.apis.io/wiremock/plans/wiremock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wiremock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wiremock/rate-limits/wiremock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wiremock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wiremock/finops/wiremock-finops.yml
  title: ''
  type: FinOps
  url: finops/wiremock-finops.yml
- group: other
  href: https://artifacts.apis.io/wiremock/capabilities/wiremock-capability-edges.yml
  title: WireMock Business Capability Map
  type: CapabilityMap
  url: capabilities/wiremock-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wiremock/agentic-access/wiremock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wiremock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wiremock/security/wiremock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiremock-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wiremock
- group: company
  title: WireMock
  type: Website
  url: https://wiremock.org/
- group: docs
  title: WireMock Documentation
  type: Documentation
  url: https://wiremock.org/docs/
- group: docs
  title: WireMock Admin API Reference
  type: Reference
  url: https://wiremock.org/docs/standalone/admin-api-reference/
- group: build
  title: WireMock GitHub Repository
  type: GitHubRepository
  url: https://github.com/wiremock/wiremock
- group: build
  title: WireMock GitHub Organization
  type: GitHubOrganization
  url: https://github.com/wiremock
- group: build
  title: WireMock Python Client
  type: SDKs
  url: https://github.com/wiremock/python-wiremock
- group: build
  title: WireMock JavaScript Client
  type: SDKs
  url: https://github.com/wiremock/wiremock-js
- group: build
  title: WireMock.Net
  type: SDKs
  url: https://github.com/wiremock/WireMock.Net
- group: build
  title: WireMock Go Client
  type: SDKs
  url: https://github.com/wiremock/go-wiremock
- group: build
  title: WireMock PHP Client
  type: SDKs
  url: https://github.com/wiremock/wiremock-php
- group: build
  title: WireMock Kotlin Client
  type: SDKs
  url: https://github.com/wiremock/kotlin-wiremock
- group: other
  title: WireMock Docker
  type: Docker
  url: https://github.com/wiremock/wiremock-docker
- group: other
  title: WireMock Helm Charts
  type: HelmChart
  url: https://github.com/wiremock/helm-charts
- group: build
  title: WireMock npm Package
  type: SDKs
  url: https://github.com/wiremock/wiremock-npm
- group: design
  title: WireMock JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wiremock/refs/heads/main/json-ld/wiremock-context.jsonld
- group: design
  title: WireMock Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wiremock/refs/heads/main/vocabulary/wiremock-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://wiremock.org/llms.txt
created: '2025-01-08'
description: WireMock is an open source tool for mocking HTTP services and APIs. It enables developers to build stable, predictable development environments by creating mock APIs that simulate the behavior of real services. WireMock provides a comprehensive admin API for managing stub mappings, recording real traffic, verifying requests, and modeling stateful behavior through scenarios. The project is governed by the WireMock community on GitHub and supports Java, Python, JavaScript, .NET, Go, PHP, and Kotlin clients.
examples:
- key_count: 5
  name: WireMock Create Stub Mapping Example
  slug: wiremock-create-stub-mapping-example
- key_count: 7
  name: WireMock Scenario Stub Example
  slug: wiremock-scenario-stub-example
finops:
- has_sources: false
  method: generated
  name: WireMock Finops
  primary_unit: request
  service_category: API
  slug: wiremock-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wiremock.png
json_schemas:
- name: Stub Mapping
  property_count: 11
  slug: wiremock-stub-mapping
json_structures:
- name: WireMock Stub Mapping Structure
  property_count: 0
  slug: wiremock-stub-mapping-structure
jsonld:
- class_count: 30
  name: Wiremock Context
  property_count: 0
  slug: wiremock-context
layout: provider
modified: '2026-05-19'
name: WireMock
nav: Providers
network: true
overview: 'WireMock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Near Misses API, Recordings API, Requests API, and 3 more. Tagged areas include API Mocking, Mock Servers, Mocking, Platform, and Stubs.


  The WireMock catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WireMock''s developer surface includes documentation and 23 more developer resources.'
plans:
- name: WireMock Plans Pricing
  plan_count: 3
  slug: wiremock-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: WireMock Rate Limits
  slug: wiremock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WireMock — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wiremock-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: WireMock API Rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 5
  slug: wiremock-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 53.8
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 30.2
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
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wiremock/wiremock-2026-06-20T201523.png
security:
- kind: domain-security
  name: WireMock Domain Security
  slug: wiremock-domain-security
  summary_line: TLSv1.3
slug: wiremock
tags:
- API Mocking
- Mock Servers
- Mocking
- Platform
- Stubs
- Testing
website: https://wiremock.org/
---
