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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Laydyne API documented at https://laydyne.com/docs
  name: Laydyne API
  slug: laydyne-api
- description: 'Laydyne API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Laydyne API
  slug: laydyne-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/laydyne-com/plans/laydyne-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laydyne-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/laydyne-com/rules/laydyne-com-rules.yml
  title: ''
  type: Spectral
  url: rules/laydyne-com-rules.yml
- group: design
  href: https://artifacts.apis.io/laydyne-com/vocabulary/laydyne-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/laydyne-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/laydyne-com/conformance/laydyne-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laydyne-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/laydyne-com/llms/laydyne-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laydyne-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/laydyne-com/well-known/laydyne-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laydyne-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/laydyne-com/hosts/laydyne-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laydyne-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/laydyne-com/vendors/laydyne-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laydyne-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://laydyne.com/login
- group: auth
  href: https://artifacts.apis.io/laydyne-com/security/laydyne-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laydyne-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laydyne.com/
- group: docs
  title: ''
  type: Documentation
  url: https://laydyne.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://laydyne.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laydyne.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laydyne.com/privacy
coverage:
  detail: Documentation is rendered as a JavaScript single‑page app with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://laydyne.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Laydyne provides AI‑powered floor‑plan and layout planning software that lets users create, simulate, and manage spaces using artificial intelligence. The platform supports 2D, 2.5D, and 3D modeling, enabling businesses such as factories, warehouses, retail stores, hospitals, and offices to optimize space utilization, workflow, and visitor experience. Features include AI‑driven design suggestions, real‑time simulation of people and robots, and integration with popular AI agents like ChatGPT, Claude, and custom MCP servers. Laydyne offers a free tier with unlimited modeling and paid plans for advanced analytics and enterprise support.
image: https://laydyne.com/scenes/warehouse-hero.png?v=laydyne-20260928
layout: provider
modified: '2026-11-15'
name: Laydyne
nav: Providers
network: true
overview: 'Laydyne is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Floor Plan, Simulation, Space Management, and Architecture.


  The Laydyne catalog on APIs.io includes 1 Spectral governance ruleset.


  Laydyne''s developer surface includes documentation, pricing, and 13 more developer resources.'
plans:
- name: Laydyne Plans Pricing
  plan_count: 3
  slug: laydyne-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Laydyne API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: laydyne-com-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laydyne-com/laydyne-com-2026-12-08T224049.png
security:
- kind: domain-security
  name: Laydyne Domain Security
  slug: laydyne-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laydyne-com
tags:
- Artificial Intelligence
- Floor Plan
- Simulation
- Space Management
- Architecture
website: https://laydyne.com/
---
