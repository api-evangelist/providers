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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Turbine Studio platform providing strategy building, backtesting, and running.
  name: Turbine Studio API
  slug: turbine-studio-api
- baseURL: https://api.turbinefi.com
  baseurl_source: declared
  description: TurbineFi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TurbineFi API
  slug: turbinefi-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/turbinefi-com/plans/turbinefi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turbinefi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/turbinefi-com/rules/turbinefi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/turbinefi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/turbinefi-com/json-ld/turbinefi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/turbinefi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/turbinefi-com/vocabulary/turbinefi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/turbinefi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/turbinefi-com/data-model/turbinefi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/turbinefi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/turbinefi-com/conformance/turbinefi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turbinefi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turbinefi-com/llms/turbinefi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turbinefi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/turbinefi-com/well-known/turbinefi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turbinefi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/turbinefi-com/hosts/turbinefi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turbinefi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/turbinefi-com/vendors/turbinefi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turbinefi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.turbinefi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turbinefi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.turbinefi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.turbinefi.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.turbinefi.com/docs
- group: auth
  href: https://artifacts.apis.io/turbinefi-com/security/turbinefi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbinefi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turbinefi.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation is rendered HTML without a machine‑readable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://www.turbinefi.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: TurbineFi offers a cloud‑based platform that lets users create, backtest, and run prediction‑market trading bots without writing code. Users describe a strategy in plain English, the system generates the bot, backtests it against real order books on markets such as Kalshi and Polymarket, and then runs it continuously in the cloud.
image: https://www.turbinefi.com/og/default.png
json_schemas:
- name: GetApiV1StrategiesWeatherEdgePythonResponse
  property_count: 3
  slug: turbinefi-com-get-api-v1-strategies-weather-edge-python-response
- name: PostRequest
  property_count: 5
  slug: turbinefi-com-post-request
jsonld:
- class_count: 2
  name: Turbinefi Com Context
  property_count: 8
  slug: turbinefi-com-context
layout: provider
modified: '2026-11-27'
name: TurbineFi
nav: Providers
network: true
overview: 'TurbineFi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Prediction-Market, Trading Bots, No-Code, Backtesting, and Automated Trading.


  The TurbineFi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TurbineFi''s developer surface includes pricing, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: TurbineFi Plans Pricing
  plan_count: 1
  slug: turbinefi-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: TurbineFi API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: turbinefi-com-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.42
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TurbineFi Domain Security
  slug: turbinefi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turbinefi-com
tags:
- Prediction-Market
- Trading Bots
- No-Code
- Backtesting
- Automated Trading
- AI Strategy Builder
website: https://turbinefi.com/
---
