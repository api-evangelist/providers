---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Strike Mission surf‑trip planning service. Provides endpoints for surf forecasts, guides, and related data.
  name: Strike Mission API
  slug: strike-mission-api
- baseURL: https://www.strikemission.app
  baseurl_source: declared
  description: Strike Mission API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Strike Mission API
  slug: strikemission-app-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/strikemission-app/plans/strikemission-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strikemission-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/strikemission-app/rules/strikemission-app-rules.yml
  title: ''
  type: Spectral
  url: rules/strikemission-app-rules.yml
- group: design
  href: https://artifacts.apis.io/strikemission-app/vocabulary/strikemission-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/strikemission-app-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/strikemission-app/changelog/strikemission-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strikemission-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/strikemission-app/conformance/strikemission-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strikemission-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strikemission-app/llms/strikemission-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strikemission-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/strikemission-app/well-known/strikemission-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strikemission-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/strikemission-app/hosts/strikemission-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strikemission-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/strikemission-app/vendors/strikemission-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strikemission-app-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.strikemission.app/press
- group: start
  title: ''
  type: Login
  url: https://www.strikemission.app/login
- group: auth
  href: https://artifacts.apis.io/strikemission-app/security/strikemission-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strikemission-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strikemission.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.strikemission.app/docs/methodology.md
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strikemission.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.strikemission.app/blog
- group: company
  title: ''
  type: About
  url: https://www.strikemission.app/about
coverage:
  checked: '2026-11-26'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.strikemission.app/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Strike Mission is a surf‑trip planning service that provides a proprietary “Strike Score” – a 0‑100 rating of surf conditions for specific spots on specific days. The platform aggregates forecast data, applies spot‑specific parameters and physics‑aware calculations, and presents a single actionable number to help surfers decide when and where to surf. It also offers guides, alerts, and a free trial, aiming to simplify surf‑trip decision‑making for both casual and experienced surfers.
image: https://www.strikemission.app/opengraph-image?900ad64eb25b25b1
layout: provider
modified: '2026-11-25'
name: Strike Mission
nav: Providers
network: true
overview: 'Strike Mission is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Surfing, Planning, Score, Forecast, and Travel.


  The Strike Mission catalog on APIs.io includes 1 Spectral governance ruleset.


  Strike Mission''s developer surface includes changelog, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Strike Mission Plans Pricing
  plan_count: 2
  slug: strikemission-app-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Strike Mission API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: strikemission-app-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 23.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 22.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
security:
- kind: domain-security
  name: Strike Mission Domain Security
  slug: strikemission-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: strikemission-app
tags:
- Surfing
- Planning
- Score
- Forecast
- Travel
website: https://strikemission.app/
---
