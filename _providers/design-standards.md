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
- description: Rules, capabilities, vocabulary, and linked-data description for an organizational design standards program covering products, interfaces, and APIs.
  name: Design Standards Program
  slug: program
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/design-standards/rules/design-standards-rules.yml
  title: ''
  type: Spectral
  url: rules/design-standards-rules.yml
- group: other
  href: https://artifacts.apis.io/design-standards/hosts/design-standards-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/design-standards-hosts.yml
- group: commercial
  href: https://artifacts.apis.io/design-standards/plans/design-standards-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/design-standards-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/design-standards/rate-limits/design-standards-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/design-standards-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/design-standards/finops/design-standards-finops.yml
  title: ''
  type: FinOps
  url: finops/design-standards-finops.yml
- group: docs
  title: ''
  type: Reference
  url: https://opensource.zalando.com/restful-api-guidelines/
- group: docs
  title: ''
  type: Reference
  url: https://www.w3.org/TR/WCAG21/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-evangelist
coverage:
  checked: '2026-12-21'
  detail: 'Marked dead 2026-12-21: not a company: the record describes design frameworks and guidelines in general, with no organisation or website behind it.'
  evidence:
  - status: topic, not a provider
    url: https://apis.io/providers/design-standards/
  reason: defunct
  state: none
created: '2025-01-01'
description: Design Standards encompasses the frameworks, guidelines, and best practices used in product, interface, and system design to ensure consistency, usability, and accessibility. Includes API design guidelines, naming and format conventions, accessibility conformance, deprecation policy, and governance practices.
finops:
- has_sources: false
  method: generated
  name: Design Standards Finops
  primary_unit: request
  service_category: API
  slug: design-standards-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/design-standards.png
jsonld:
- class_count: 0
  name: Design Standards Context
  property_count: 0
  slug: design-standards
layout: provider
modified: '2026-04-28'
name: Design Standards
nav: Providers
network: true
overview: 'Design Standards is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accessibility, Design Standards, Design Systems, UX, and API Guidelines.


  The Design Standards catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Design Standards Plans Pricing
  plan_count: 3
  slug: design-standards-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Design Standards Rate Limits
  slug: design-standards-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Design Standards API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: design-standards-rules
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 7.9
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 11.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/design-standards/design-standards-2026-06-20T175933.png
slug: design-standards
tags:
- Accessibility
- Design Standards
- Design Systems
- UX
- API Guidelines
- Governance
---
