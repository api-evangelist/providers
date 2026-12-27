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
- description: Interactive engineering tools for bearing selection, bearing life calculation, tolerance lookup, lubrication, gear force calculations, and precision bearing selection. Accessible through Timken's engi
  name: Timken Engineering Tools
  slug: engineering-tools
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/timken/plans/timken-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timken-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/timken/rate-limits/timken-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/timken-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/timken/finops/timken-finops.yml
  title: ''
  type: FinOps
  url: finops/timken-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://news.timken.com/news-releases?pagetemplate=rss
- group: auth
  href: https://artifacts.apis.io/timken/security/timken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timken-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-timken-company
- group: company
  title: ''
  type: Website
  url: https://www.timken.com/
- group: docs
  title: ''
  type: Documentation
  url: https://engineering.timken.com/
- group: build
  title: ''
  type: Engineering Tools
  url: https://engineering.timken.com/engineering-tools/
- group: other
  title: ''
  type: Catalog
  url: https://www.timken.com/resources/
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/timken/refs/heads/main/json-schema/timken-bearing-schema.json
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/timken/refs/heads/main/json-structure/timken-bearing-structure.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/timken/refs/heads/main/json-ld/timken-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/timken/refs/heads/main/vocabulary/timken-vocabulary.yml
created: '2026-05-03'
description: The Timken Company is a global manufacturer of engineered bearings and industrial motion products including ball bearings, tapered roller bearings, seals, lubrication systems, gear drives, belts, clutches, couplings, and related motion control products serving aerospace, automotive, industrial, and energy markets.
examples:
- key_count: 3
  name: Timken Bearing Example
  slug: timken-bearing-example
finops:
- has_sources: false
  method: generated
  name: Timken Finops
  primary_unit: request
  service_category: API
  slug: timken-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/timken.png
json_schemas:
- name: Timken Bearing
  property_count: 13
  slug: timken-bearing
json_structures:
- name: Timken Bearing Structure
  property_count: 0
  slug: timken-bearing-structure
jsonld:
- class_count: 21
  name: Timken Context
  property_count: 5
  slug: timken-context
layout: provider
modified: '2026-10-06'
name: Timken
nav: Providers
network: true
overview: 'Timken is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bearings, Industrial, Manufacturing, Motion Control, and Fortune 1000.


  The Timken catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Timken''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Timken Plans Pricing
  plan_count: 3
  slug: timken-plans-pricing
press:
- date: ''
  title: Timken Details Strategy and Announces 2028 Financial ...
  url: https://www.prnewswire.com/news-releases/timken-details-strategy-and-announces-2028-financial-targets-at-investor-day-302777953.html
- date: ''
  title: Timken Reports Fourth-Quarter and Full-Year 2025 Results
  url: https://investors.timken.com/financial-news/press-release/2026/Timken-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx
- date: ''
  title: 'Timken: Putting career development in motion with AI ...'
  url: https://www.sap.com/asset/dynamic/2026/01/56419c3f-3a7f-0010-bca6-c68f7e60039b.html
- date: ''
  title: 'Press Release: Timken Reports First-Quarter 2026 Results'
  url: https://www.moomoo.com/news/post/69462214/press-release-timken-reports-first-quarter-2026-results
- date: ''
  title: The Timken Company
  url: https://www.facebook.com/timken/?locale=ro_RO
random_paper: 8
rate_limits:
- limit_count: 5
  name: Timken Rate Limits
  slug: timken-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Timken — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: timken-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 21.3
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/timken/timken-2026-06-20T195401.png
security:
- kind: domain-security
  name: Timken Domain Security
  slug: timken-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timken
tags:
- Bearings
- Industrial
- Manufacturing
- Motion Control
- Fortune 1000
website: https://www.timken.com/
---
