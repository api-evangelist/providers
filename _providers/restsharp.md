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
api_count: 1
apis:
- description: RestSharp is a simple REST and HTTP API client library for .NET, wrapping HttpClient with a fluent API for making HTTP requests with automatic serialization and deserialization of request and response
  name: RestSharp
  slug: restsharp
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/restsharp/plans/restsharp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restsharp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restsharp/rate-limits/restsharp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restsharp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/restsharp/finops/restsharp-finops.yml
  title: ''
  type: FinOps
  url: finops/restsharp-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://restsharp.dev/blog/
- group: auth
  href: https://artifacts.apis.io/restsharp/security/restsharp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restsharp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restsharp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://restsharp.dev/docs/intro/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/restsharp
- group: build
  title: ''
  type: NuGet Package
  url: https://www.nuget.org/packages/RestSharp
- group: commercial
  title: ''
  type: License
  url: https://github.com/restsharp/RestSharp/blob/dev/LICENSE.txt
- group: operate
  title: ''
  type: Support
  url: https://github.com/restsharp/RestSharp/issues
- group: commercial
  href: https://artifacts.apis.io/restsharp/terms/restsharp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/restsharp-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/restsharp/data-license/restsharp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/restsharp-data-license.yml
created: '2026-03-27'
description: RestSharp is a simple REST and HTTP API client library for .NET that wraps HttpClient with a fluent API for making HTTP requests with automatic serialization and deserialization of request and response bodies. Supports JSON, XML, and CSV formats, OAuth1/OAuth2 authentication, async operations, and multi-part form uploads. Available on NuGet as RestSharp (9,800+ GitHub stars, Apache-2.0 license, .NET Foundation project).
examples:
- key_count: 6
  name: RestSharp Bearer Auth Example
  slug: restsharp-bearer-auth-example
- key_count: 6
  name: RestSharp Get Request Example
  slug: restsharp-get-request-example
- key_count: 6
  name: RestSharp Post Json Example
  slug: restsharp-post-json-example
finops:
- has_sources: false
  method: generated
  name: RestSharp Finops
  primary_unit: request
  service_category: API
  slug: restsharp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/restsharp.png
json_schemas:
- name: RestClientOptions
  property_count: 12
  slug: restsharp-rest-client-options
- name: RestRequest
  property_count: 6
  slug: restsharp-rest-request
json_structures:
- name: RestSharp Rest Client Options Structure
  property_count: 0
  slug: restsharp-rest-client-options-structure
- name: RestSharp Rest Request Structure
  property_count: 0
  slug: restsharp-rest-request-structure
jsonld:
- class_count: 25
  name: Restsharp Context
  property_count: 4
  slug: restsharp-context
layout: provider
modified: '2026-10-06'
name: RestSharp
nav: Providers
network: true
overview: 'RestSharp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include .NET, Apache License, C#, HTTP Client, and NuGet.


  The RestSharp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RestSharp''s developer surface includes engineering blog, documentation, support, and 10 more developer resources.'
plans:
- name: RestSharp Plans Pricing
  plan_count: 3
  slug: restsharp-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: RestSharp Rate Limits
  slug: restsharp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RestSharp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: restsharp-jsonschema-spectral-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 21.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 20.0
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/restsharp/restsharp-2026-06-20T193032.png
security:
- kind: domain-security
  name: RestSharp Domain Security
  slug: restsharp-domain-security
  summary_line: TLSv1.3
slug: restsharp
tags:
- .NET
- Apache License
- C#
- HTTP Client
- NuGet
- Open Source
- SDK
website: https://restsharp.dev/
---
