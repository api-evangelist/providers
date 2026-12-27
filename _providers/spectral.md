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
- description: Spectral is a flexible JSON/YAML linter and style guide enforcer with built-in support for OpenAPI (v3.1, v3.0, v2.0), Arazzo v1.0, and AsyncAPI v2.x. It enables teams to define custom rulesets to enf
  name: Spectral
  slug: spectral
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/spectral/plans/spectral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spectral-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spectral/rate-limits/spectral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spectral-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spectral/finops/spectral-finops.yml
  title: ''
  type: FinOps
  url: finops/spectral-finops.yml
- group: auth
  href: https://artifacts.apis.io/spectral/security/spectral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectral-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spectralcode
- group: company
  title: ''
  type: Website
  url: https://stoplight.io/open-source/spectral
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stoplight.io/docs/spectral
- group: build
  title: ''
  type: GitHub
  url: https://github.com/stoplightio/spectral
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stoplightio
- group: build
  title: ''
  type: NPMPackage
  url: https://www.npmjs.com/package/@stoplight/spectral-cli
- group: commercial
  title: ''
  type: License
  url: https://github.com/stoplightio/spectral/blob/main/LICENSE
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/stoplightio/spectral/releases
- group: other
  title: ''
  type: Contributing
  url: https://github.com/stoplightio/spectral/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: Integrations
  url: https://stoplight.io/integrations
- group: company
  title: ''
  type: Blog
  url: https://blog.stoplight.io/feed
created: '2026-03-25'
description: Spectral is an open-source API style guide enforcer and linter from Stoplight, providing a flexible JSON/YAML linting engine with built-in support for OpenAPI (v3.1, v3.0, v2.0), Arazzo v1.0, and AsyncAPI v2.x. Teams use Spectral to define, share, and enforce API design standards through custom rulesets, integrating into CI/CD pipelines, VS Code, and the Stoplight Platform for real-time style guide feedback.
examples:
- key_count: 3
  name: Spectral Openapi Ruleset Example
  slug: spectral-openapi-ruleset-example
finops:
- has_sources: false
  method: generated
  name: Spectral Finops
  primary_unit: request
  service_category: API
  slug: spectral-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spectral.png
json_schemas:
- name: Spectral Ruleset
  property_count: 5
  slug: spectral-ruleset
json_structures:
- name: Spectral Ruleset Structure
  property_count: 0
  slug: spectral-ruleset-structure
jsonld:
- class_count: 9
  name: Spectral Context
  property_count: 10
  slug: spectral-context
layout: provider
modified: '2026-05-02'
name: Spectral
nav: Providers
network: true
overview: 'Spectral is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Design, API Linting, API Style Guide, AsyncAPI, and JSON Schema.


  The Spectral catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spectral''s developer surface includes documentation, GitHub presence, release notes, engineering blog, and 11 more developer resources.'
plans:
- name: Spectral Plans Pricing
  plan_count: 3
  slug: spectral-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Spectral Rate Limits
  slug: spectral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spectral — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spectral-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Spectral API Rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 2
    info: 0
    warn: 2
  slug: spectral-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 22.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 26.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spectral/spectral-2026-06-20T194300.png
security:
- kind: domain-security
  name: Spectral Domain Security
  slug: spectral-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spectral
tags:
- API Design
- API Linting
- API Style Guide
- AsyncAPI
- JSON Schema
- OpenAPI
- Quality Assurance
website: https://stoplight.io/open-source/spectral
---
