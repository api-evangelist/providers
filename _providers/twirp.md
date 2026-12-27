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
api_count: 1
apis:
- description: Twirp is a simple RPC framework with protobuf service definitions. Define your service in a .proto file and Twirp generates servers and clients implementing the Twirp wire protocol. Services are expos
  name: Twirp RPC Framework
  slug: twirp-framework
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/twirp/plans/twirp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twirp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/twirp/rate-limits/twirp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/twirp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/twirp/finops/twirp-finops.yml
  title: ''
  type: FinOps
  url: finops/twirp-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/twitchtv/twirp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/twitchtv/twirp/releases
- group: company
  title: ''
  type: Website
  url: https://twitchtv.github.io/twirp/
- group: docs
  title: ''
  type: Documentation
  url: https://twitchtv.github.io/twirp/docs/intro.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/twitchtv
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/twitchtv/twirp
- group: other
  title: ''
  type: Wire Protocol
  url: https://github.com/twitchtv/twirp/blob/main/PROTOCOL.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/twitchtv/twirp/blob/main/LICENSE
- group: other
  title: ''
  type: Contributing
  url: https://github.com/twitchtv/twirp/blob/main/CONTRIBUTING.md
- group: docs
  href: https://artifacts.apis.io/twirp/json-schema/twirp-error-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twirp-error-schema.json
- group: design
  href: https://artifacts.apis.io/twirp/json-ld/twirp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twirp-context.jsonld
- group: design
  href: https://artifacts.apis.io/twirp/vocabulary/twirp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twirp-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/twirp/data-license/twirp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/twirp-data-license.yml
created: '2026-03-27'
description: Twirp is a simple RPC framework built on Protocol Buffers, created by Twitch, that generates routing and serialization code from Protobuf service definitions for Go and other languages. Similar to gRPC but runs on the standard library's net/http Server without custom HTTP server or transport implementations. Supports both binary Protobuf and JSON serialization, making debugging easy. Uses HTTP POST for all requests with URLs in the format /twirp/[Package].[Service]/[Method]. Protocol version 7 is the current stable version. Licensed under Apache 2.0.
finops:
- has_sources: false
  method: generated
  name: Twirp Finops
  primary_unit: request
  service_category: API
  slug: twirp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twirp.png
json_schemas:
- name: Twirp Error
  property_count: 3
  slug: twirp-error
json_structures:
- name: Twirp Error Structure
  property_count: 0
  slug: twirp-error-structure
jsonld:
- class_count: 0
  name: Twirp Context
  property_count: 5
  slug: twirp-context
layout: provider
modified: '2026-05-03'
name: Twirp
nav: Providers
network: true
overview: 'Twirp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Protocol Buffers, RPC, Go, SDK, and Open Source.


  The Twirp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Twirp''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: Twirp Plans Pricing
  plan_count: 3
  slug: twirp-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Twirp Rate Limits
  slug: twirp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Twirp — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: twirp-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: base
      contribution: 3.02
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 23.5
    contract_quality: 7.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twirp/twirp-2026-06-20T195851.png
slug: twirp
tags:
- Protocol Buffers
- RPC
- Go
- SDK
- Open Source
- Protobuf
website: https://twitchtv.github.io/twirp/
---
