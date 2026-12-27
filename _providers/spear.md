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
- description: Spear is a developer platform focused on API development workflows, providing tools for API design, collaboration, and delivery through a unified workspace experience.
  name: Spear
  slug: spear
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/spear/plans/spear-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spear-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spear/rate-limits/spear-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spear-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spear/finops/spear-finops.yml
  title: ''
  type: FinOps
  url: finops/spear-finops.yml
- group: auth
  href: https://artifacts.apis.io/spear/security/spear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spear-domain-security.yml
- group: company
  title: Website | Spear
  type: Website
  url: https://spear.dev
- group: agent
  title: ''
  type: LlmsText
  url: https://spear.dev/llms.txt
created: '2024-01-01'
description: Spear is a developer platform focused on API development workflows, providing tools for API design, collaboration, and delivery. The platform enables teams to build, test, and ship APIs faster through a unified workspace experience.
examples:
- key_count: 3
  name: Spear Workspace Example
  slug: spear-workspace-example
finops:
- has_sources: false
  method: generated
  name: Spear Finops
  primary_unit: request
  service_category: API
  slug: spear-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spear.png
json_schemas:
- name: Spear Workspace
  property_count: 8
  slug: spear-workspace
json_structures:
- name: Spear Workspace Structure
  property_count: 0
  slug: spear-workspace-structure
jsonld:
- class_count: 3
  name: Spear Context
  property_count: 10
  slug: spear-context
layout: provider
modified: '2026-05-02'
name: Spear
nav: Providers
network: true
overview: 'Spear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Development, Collaboration, Developer Tools, and Platform.


  The Spear catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Spear Plans Pricing
  plan_count: 3
  slug: spear-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Spear Rate Limits
  slug: spear-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spear — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spear-jsonschema-spectral-rules
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/spear/spear-2026-06-20T194252.png
security:
- kind: domain-security
  name: Spear Domain Security
  slug: spear-domain-security
  summary_line: TLSv1.3
slug: spear
tags:
- API Development
- Collaboration
- Developer Tools
- Platform
website: https://spear.dev
---
