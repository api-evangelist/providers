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
- description: Restfox is a lightweight, offline-first web HTTP client for testing REST APIs, similar to Postman but browser-based. It supports HTTP, WebSocket, and GraphQL protocols, with features including environ
  name: Restfox
  slug: restfox
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/restfox/plans/restfox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restfox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restfox/rate-limits/restfox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restfox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/restfox/finops/restfox-finops.yml
  title: ''
  type: FinOps
  url: finops/restfox-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/flawiddsouza/Restfox/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/flawiddsouza/Restfox/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/restfox/security/restfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restfox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restfox.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.restfox.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flawiddsouza/Restfox
- group: other
  title: ''
  type: Docker
  url: https://hub.docker.com/r/flawiddsouza/restfox
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/flawiddsouza/Restfox/releases
- group: commercial
  href: https://artifacts.apis.io/restfox/terms/restfox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/restfox-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/restfox/data-license/restfox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/restfox-data-license.yml
created: '2026-03-27'
description: Restfox is an offline-first, minimalistic HTTP and socket testing client for the web and desktop. It is an open-source alternative to Postman, supporting HTTP/REST, WebSocket, and GraphQL testing with environment variables, response history, a plugin system, and cross-platform deployment as a web app, desktop client, or Docker container.
examples:
- key_count: 4
  name: Restfox Http Get Example
  slug: restfox-http-get-example
- key_count: 4
  name: Restfox Websocket Example
  slug: restfox-websocket-example
finops:
- has_sources: false
  method: generated
  name: Restfox Finops
  primary_unit: request
  service_category: API
  slug: restfox-finops
  template: true
graphqls:
- description: Restfox is a lightweight, offline-first web HTTP client for testing REST APIs, similar to Postman but browser-based. It supports HTTP, WebSocket, and GraphQL protocols, with features including environ
  name: Restfox GraphQL API
  slug: restfox-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/restfox.png
json_schemas:
- name: Restfox Collection
  property_count: 7
  slug: restfox-collection
json_structures:
- name: Restfox Collection Structure
  property_count: 0
  slug: restfox-collection-structure
jsonld:
- class_count: 26
  name: Restfox Context
  property_count: 0
  slug: restfox-context
layout: provider
modified: '2026-05-02'
name: Restfox
nav: Providers
network: true
overview: 'Restfox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Testing, HTTP Client, Browser, Desktop, and Open Source.


  The Restfox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Restfox''s developer surface includes documentation, release notes, and 11 more developer resources.'
plans:
- name: Restfox Plans Pricing
  plan_count: 3
  slug: restfox-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Restfox Rate Limits
  slug: restfox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Restfox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: restfox-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 0.5
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.12
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 19.1
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/restfox/restfox-2026-06-20T193021.png
security:
- kind: domain-security
  name: Restfox Domain Security
  slug: restfox-domain-security
  summary_line: TLSv1.3
slug: restfox
tags:
- API Testing
- HTTP Client
- Browser
- Desktop
- Open Source
- GraphQL
- WebSocket
website: https://restfox.dev/
---
