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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Abstract REST API provides programmatic access to design projects, branches, commits, files, collections, and component libraries managed within the Abstract platform. Access is provided via the a
  name: Abstract API
  slug: abstract-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/abstract/security/abstract-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abstract-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goabstract.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.abstract.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/goabstract
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abstract-app
- group: company
  title: ''
  type: Blog
  url: https://www.goabstract.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goabstract.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goabstract.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/goabstract
- group: commercial
  href: https://artifacts.apis.io/abstract/plans/abstract-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abstract-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abstract/rate-limits/abstract-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abstract-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abstract/finops/abstract-finops.yml
  title: ''
  type: FinOps
  url: finops/abstract-finops.yml
created: '2026-06-13'
description: Abstract is a design version control and collaboration platform that brings git-inspired branching, merging, and change history to design teams. It provides a REST API and JavaScript SDK for managing projects, branches, commits, files, collections, and design component libraries across teams, integrating with Sketch and other design tools.
finops:
- has_sources: false
  method: generated
  name: Abstract Finops
  primary_unit: ''
  service_category: ''
  slug: abstract-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abstract.png
json_schemas:
- name: Abstract API Schemas
  property_count: 0
  slug: abstract-api
jsonld:
- class_count: 19
  name: Abstract Api Context
  property_count: 3
  slug: abstract-api
layout: provider
modified: '2026-06-13'
name: Abstract
nav: Providers
network: true
overview: 'Abstract is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Version Control, Collaboration, Sketch, and Design Systems.


  The Abstract catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Abstract''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Abstract Plans Pricing
  plan_count: 5
  slug: abstract-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Abstract Rate Limits
  slug: abstract-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Abstract — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: abstract-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abstract/abstract-2026-06-20T163425.png
security:
- kind: domain-security
  name: Abstract Domain Security
  slug: abstract-domain-security
  summary_line: TLSv1.3 · DMARC
slug: abstract
tags:
- Design
- Version Control
- Collaboration
- Sketch
- Design Systems
- Developer Tools
website: https://www.goabstract.com
---
