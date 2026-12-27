---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Capability area (endpointsModeled - no documented public REST endpoint). Generates idiomatic client-library SDKs from an OpenAPI Specification or Postman Collection in TypeScript/JavaScript, Python, J
  name: Konfig SDK Generation
  provenance: unpublished
  slug: konfig-sdk-generation
- description: Capability area (endpointsModeled). Tests and publishes generated SDKs to package registries (npm, PyPI, Maven Central/Sonatype, and others) via konfig test and konfig publish, and automatically repub
  name: Konfig SDK Publishing and Updates
  provenance: unpublished
  slug: konfig-sdk-publishing
- description: Capability area (endpointsModeled). Generates branded, interactive API reference documentation and markdown pages from the same OpenAPI spec, embedding language-specific SDK snippets that stay in sync
  name: Konfig Documentation Portal
  provenance: unpublished
  slug: konfig-documentation-portal
- description: Capability area (endpointsModeled). Builds interactive, runnable demos and markdown-based tutorials on top of the generated SDKs so API consumers can onboard and try live calls from the developer port
  name: Konfig Demos and Tutorials
  provenance: unpublished
  slug: konfig-demos-tutorials
- description: Capability area (endpointsModeled). A configurable linter that inspects an OpenAPI Specification for errors and quality issues before SDK and docs generation, so client libraries are produced from a c
  name: Konfig OpenAPI Linting
  provenance: unpublished
  slug: konfig-linting
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/konfig-api/security/konfig-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konfig-api-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/konfig-dev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/konfig-sdks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/konfig
- group: company
  title: ''
  type: Website
  url: https://konfigthis.com
- group: docs
  title: ''
  type: Documentation
  url: https://konfigthis.com/docs
- group: commercial
  href: https://artifacts.apis.io/konfig-api/plans/konfig-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/konfig-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/konfig-api/rate-limits/konfig-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/konfig-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/konfig-api/finops/konfig-api-finops.yml
  title: ''
  type: FinOps
  url: finops/konfig-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://konfigthis.com/blog
created: '2026-07-11'
description: Konfig is an SDK and API documentation generator that turns an OpenAPI Specification or Postman Collection into production-ready client libraries, interactive reference docs, demos, and tutorials. It generates and publishes idiomatic SDKs across TypeScript/JavaScript, Python, Java, C#, PHP, Ruby, Go, Swift, Kotlin, Objective-C, and Dart, republishing them automatically whenever the spec changes, and adds spec linting and generated SDK tests to keep client libraries in sync across the API lifecycle. Konfig is driven from a CLI (konfig-cli) and a konfig.yaml config that calls Konfig's hosted generation backend - it is a developer-tooling platform, not a hosted public REST API of its own. Konfig was sunset in December 2024 and its full codebase was open-sourced (MIT) at github.com/konfig-dev/konfig; the marketing site, docs, and 491 generated SDK repositories at github.com/konfig-sdks remain online.
finops:
- has_sources: true
  method: generated
  name: Konfig Finops
  primary_unit: ''
  service_category: Developer Tools and SDK Generation
  slug: konfig-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/konfig-api.png
layout: provider
modified: '2026-07-11'
name: Konfig
nav: Providers
network: true
overview: 'Konfig publishes no API. The 5 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include SDK Generation, Client Library, API Documentation, Developer Tools, and API Lifecycle.


  Konfig''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Konfig Plans Pricing
  plan_count: 3
  slug: konfig-api-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Konfig Rate Limits
  slug: konfig-api-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konfig-api/konfig-api-2026-07-25T224153.png
security:
- kind: domain-security
  name: Konfig Domain Security
  slug: konfig-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: konfig-api
tags:
- SDK Generation
- Client Library
- API Documentation
- Developer Tools
- API Lifecycle
- OpenAPI
- Code Generation
website: https://konfigthis.com
---
