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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Retrofit is a type-safe HTTP client for the JVM that turns annotated Java/Kotlin interfaces into HTTP API calls. Supports all HTTP methods via annotations. Built on OkHttp with support for synchronous
  name: Retrofit
  slug: retrofit-core
- description: Pluggable serialization converters for Retrofit supporting Gson, Moshi, Jackson, Kotlinx Serialization, JAXB, Protocol Buffers (Wire), SimpleXML, and Scalars.
  name: Retrofit Converters
  slug: retrofit-converters
- description: Pluggable call adapters that allow Retrofit interfaces to return RxJava Observables (v1, v2, v3), Java 8 CompletableFuture, Guava ListenableFuture, and Scala Future types.
  name: Retrofit Call Adapters
  slug: retrofit-adapters
- description: Provides behavior-simulating implementations of Retrofit interfaces for local testing without requiring a network connection.
  name: Retrofit Mock
  slug: retrofit-mock
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/retrofit/rules/retrofit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/retrofit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/retrofit/json-ld/retrofit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/retrofit-context.jsonld
- group: design
  href: https://artifacts.apis.io/retrofit/vocabulary/retrofit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/retrofit-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/retrofit/hosts/retrofit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/retrofit-hosts.yml
- group: build
  href: https://artifacts.apis.io/retrofit/integrations/retrofit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/retrofit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/retrofit/vendors/retrofit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/retrofit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/retrofit/security/retrofit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retrofit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/retrofit/plans/retrofit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/retrofit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/retrofit/rate-limits/retrofit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/retrofit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/retrofit/finops/retrofit-finops.yml
  title: ''
  type: FinOps
  url: finops/retrofit-finops.yml
- group: company
  title: ''
  type: Website
  url: https://lysine.dev/retrofit/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/square/retrofit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/square
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/square/retrofit/blob/trunk/CHANGELOG.md
- group: operate
  title: ''
  type: Issues
  url: https://github.com/square/retrofit/issues
- group: other
  title: ''
  type: Maven
  url: https://search.maven.org/artifact/com.squareup.retrofit2/retrofit
- group: commercial
  title: ''
  type: License
  url: https://github.com/square/retrofit/blob/trunk/LICENSE.txt
- group: commercial
  href: https://artifacts.apis.io/retrofit/terms/retrofit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/retrofit-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/retrofit/data-license/retrofit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/retrofit-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Retrofit is a client library, not a provider of a public API service.
  evidence:
  - status: 200
    url: https://lysine.dev/retrofit/
  reason: not-a-software-company
  state: none
created: '2026-03-27'
description: Retrofit is a type-safe HTTP client library for Android, Java, and Kotlin, developed by Square. It simplifies network communication by allowing developers to define REST API interfaces with annotations, which Retrofit then turns into concrete HTTP calls. Built on top of OkHttp, it supports synchronous and asynchronous execution, multiple converters (JSON, XML, Protobuf, Moshi, Gson, etc.), and call adapters for RxJava, Kotlin coroutines, and Java 8 CompletableFuture. The library includes features such as request/response logging, customizable converters, and easy integration with popular serialization frameworks. Retrofit is widely used in mobile and server‑side applications to reduce boilerplate code and improve maintainability of network layers.
finops:
- has_sources: false
  method: generated
  name: Retrofit Finops
  primary_unit: request
  service_category: API
  slug: retrofit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/retrofit.png
json_schemas:
- name: Retrofit Library
  property_count: 10
  slug: retrofit-library
json_structures:
- name: Retrofit Library Structure
  property_count: 0
  slug: retrofit-library-structure
jsonld:
- class_count: 11
  name: Retrofit Context
  property_count: 4
  slug: retrofit-context
layout: provider
modified: '2026-05-02'
name: Retrofit
nav: Providers
network: true
overview: 'Retrofit is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Android, HTTP Client, Java, Kotlin, and Library.


  The Retrofit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Retrofit''s developer surface includes GitHub presence, changelog, and 17 more developer resources.'
plans:
- name: Retrofit Plans Pricing
  plan_count: 3
  slug: retrofit-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Retrofit Rate Limits
  slug: retrofit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Retrofit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: retrofit-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 18.4
      score: 4.6
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.7
    catalog_earned_first_party: 0.0
    catalog_gap: 57.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 26.2
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/retrofit/retrofit-2026-06-20T193038.png
security:
- kind: domain-security
  name: Retrofit Domain Security
  slug: retrofit-domain-security
  summary_line: TLSv1.3
slug: retrofit
tags:
- Android
- HTTP Client
- Java
- Kotlin
- Library
- Mobile
- Open Source
- SDK
- Square
website: https://lysine.dev/retrofit/
---
