---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 12
apis:
- description: Feign Core is the base library that processes annotated Java interfaces into templated HTTP requests. It defines the contract, encoder, decoder, and client abstractions used across the entire OpenFeig
  name: Feign Core
  slug: feign-core
- description: Feign Jackson module provides Jackson-based JSON encoding and decoding for Feign-annotated client interfaces, the most common serialization choice in JVM applications.
  name: Feign Jackson
  slug: feign-jackson
- description: Feign Gson module provides Google Gson-based JSON encoding and decoding for Feign clients, useful in projects already standardized on Gson.
  name: Feign Gson
  slug: feign-gson
- description: Feign OkHttp module replaces the default JDK HTTP transport with Square's OkHttp client, adding HTTP/2, connection pooling, and modern transport features.
  name: Feign OkHttp
  slug: feign-okhttp
- description: Feign Apache HttpClient module integrates Apache HttpComponents (HC5) as the underlying HTTP transport for Feign clients.
  name: Feign Apache HttpClient
  slug: feign-httpclient
- description: Feign Java 11 HTTP module uses the JDK 11+ standard HttpClient as the transport, supporting HTTP/2 and asynchronous calls without external dependencies.
  name: Feign Java 11 HTTP
  slug: feign-java11
- description: Feign Ribbon module integrates Netflix Ribbon for client-side load balancing across a list of HTTP servers.
  name: Feign Ribbon
  slug: feign-ribbon
- description: Feign Hystrix module wraps Feign client calls in Netflix Hystrix commands, adding circuit breaking, fallbacks, and bulkhead isolation.
  name: Feign Hystrix
  slug: feign-hystrix
- description: Feign JAX-RS modules let developers reuse JAX-RS 1.x, 2.x, 3.x, and 4.x annotations on Feign client interfaces instead of Feign's native annotation set.
  name: Feign JAX-RS
  slug: feign-jaxrs
- description: Feign SLF4J module routes Feign request and response logging through the SLF4J facade, integrating with the host application's logging backend.
  name: Feign SLF4J
  slug: feign-slf4j
- description: Feign Form module adds support for application/x-www-form-urlencoded and multipart/form-data request bodies, including file uploads.
  name: Feign Form
  slug: feign-form
- description: Feign Micrometer module exposes Feign client metrics (timings, counts, errors) through Micrometer for shipment to Prometheus, Datadog, and other monitoring backends.
  name: Feign Micrometer
  slug: feign-micrometer
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/feign/plans/feign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feign-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/feign/rate-limits/feign-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/feign-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/feign/finops/feign-finops.yml
  title: ''
  type: FinOps
  url: finops/feign-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/OpenFeign/feign
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/OpenFeign/feign#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenFeign
- group: operate
  title: ''
  type: Issues
  url: https://github.com/OpenFeign/feign/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/OpenFeign/feign/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/OpenFeign/feign/blob/master/LICENSE
- group: other
  title: ''
  type: Maven Central
  url: https://central.sonatype.com/namespace/io.github.openfeign
- group: commercial
  href: https://artifacts.apis.io/feign/terms/feign-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feign-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/feign/data-license/feign-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feign-data-license.yml
created: '2026-03-27'
description: Feign (OpenFeign) is a declarative Java HTTP client binder inspired by Retrofit, JAX-RS, and WebSocket. It turns annotated interfaces into templated HTTP requests with pluggable encoders, decoders, error handlers, and HTTP transports. The OpenFeign organization maintains a large set of modules covering serialization (Jackson, Gson, Moshi, FastJSON2, JAXB, SAX, SOAP), HTTP transports (OkHttp, Apache HttpClient, Java 11 client, Ribbon), JAX-RS contracts, resilience (Hystrix), logging (SLF4J), form encoding, GraphQL, and metrics.
finops:
- has_sources: false
  method: generated
  name: Feign Finops
  primary_unit: request
  service_category: API
  slug: feign-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/feign.png
layout: provider
modified: '2026-04-28'
name: Feign
nav: Providers
network: true
overview: 'Feign is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include HTTP Client, Java, JVM, Open Source, and REST.


  Feign''s developer surface includes documentation, release notes, and 10 more developer resources.'
plans:
- name: Feign Plans Pricing
  plan_count: 3
  slug: feign-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Feign Rate Limits
  slug: feign-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 26.2
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feign/feign-2026-06-20T181136.png
slug: feign
tags:
- HTTP Client
- Java
- JVM
- Open Source
- REST
- SDK
---
