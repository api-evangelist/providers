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
- description: 'The Jakarta JSON Binding specification for marshaling Java objects to JSON and unmarshaling JSON back into Java objects. Provides a default mapping algorithm and customization through annotations and '
  name: Jakarta JSON Binding
  slug: json-b
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/json-binding/plans/json-binding-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/json-binding-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/json-binding/rate-limits/json-binding-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/json-binding-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/json-binding/finops/json-binding-finops.yml
  title: ''
  type: FinOps
  url: finops/json-binding-finops.yml
- group: auth
  href: https://artifacts.apis.io/json-binding/security/json-binding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/json-binding-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jakarta.ee/specifications/jsonb/
- group: docs
  title: ''
  type: Documentation
  url: https://jakarta.ee/specifications/jsonb/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jakartaee/jsonb-api
created: '2025-01-01'
description: Jakarta JSON Binding (JSON-B) defines a standard binding layer for converting Java objects to and from JSON documents. It specifies a default mapping algorithm for serializing and deserializing existing Java classes to and from JSON, while enabling developers to customize the mapping process through a Java API. JSON-B 3.0 is the stable release shipped with Jakarta EE 10, with version 3.1 under development for Jakarta EE 12.
finops:
- has_sources: false
  method: generated
  name: JSON Binding Finops
  primary_unit: request
  service_category: API
  slug: json-binding-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/json-binding.png
layout: provider
modified: '2026-04-28'
name: JSON Binding
nav: Providers
network: true
overview: 'JSON Binding is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Java, JSON, JSON Binding, Jakarta EE, and Serialization.


  JSON Binding''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: JSON Binding Plans Pricing
  plan_count: 3
  slug: json-binding-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: JSON Binding Rate Limits
  slug: json-binding-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/json-binding/json-binding-2026-06-20T183814.png
security:
- kind: domain-security
  name: JSON Binding Domain Security
  slug: json-binding-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: json-binding
tags:
- Java
- JSON
- JSON Binding
- Jakarta EE
- Serialization
website: https://jakarta.ee/specifications/jsonb/
---
