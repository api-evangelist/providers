---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.nflmcp.com
  baseurl_source: declared
  description: 'NFL MCP API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NFL MCP API
  slug: nflmcp-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/nflmcp-com/plans/nflmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nflmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nflmcp-com/rules/nflmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nflmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nflmcp-com/json-ld/nflmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nflmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nflmcp-com/vocabulary/nflmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nflmcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nflmcp-com/data-model/nflmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nflmcp-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nflmcp-com/changelog/nflmcp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nflmcp-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nflmcp-com/authentication/nflmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nflmcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nflmcp-com/conformance/nflmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nflmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nflmcp-com/llms/nflmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nflmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nflmcp-com/well-known/nflmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nflmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nflmcp-com/hosts/nflmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nflmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nflmcp-com/vendors/nflmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nflmcp-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://nflmcp.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://nflmcp.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/nflmcp-com/security/nflmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nflmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nflmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nflmcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.nflmcp.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://nflmcp.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://nflmcp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nflmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nflmcp.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://nflmcp.com/status
- group: operate
  title: ''
  type: Support
  url: https://nflmcp.com/contact
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered HTML requiring JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://nflmcp.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NFL MCP provides AI‑driven analytics and data tools for NFL statistics, fantasy football, and betting. It offers a Model Context Protocol (MCP) server that exposes structured NFL data—player stats, team schedules, injuries, snap counts, and advanced analytics—through a set of tools callable by Claude, ChatGPT, and other AI agents. Users can create free or paid accounts to access up to 50‑1,500 tool requests per day, with features like comparative player analysis, betting spread recommendations, and customizable research automations. The service is operated by E3 Ventures LLC and is independent of the National Football League.
image: https://nflmcp.com/opengraph-image
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: nflmcp-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: nflmcp-com-post-mcp-response
jsonld:
- class_count: 2
  name: Nflmcp Com Context
  property_count: 8
  slug: nflmcp-com-context
layout: provider
modified: '2026-11-19'
name: NFL MCP
nav: Providers
network: true
overview: 'NFL MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sports, Analytics, Fantasy Football, and Betting.


  The NFL MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NFL MCP''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: NFL MCP Plans Pricing
  plan_count: 2
  slug: nflmcp-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: NFL MCP API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: nflmcp-com-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.51
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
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
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NFL MCP Authentication
  slug: nflmcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NFL MCP Domain Security
  slug: nflmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nflmcp-com
tags:
- Artificial Intelligence
- Sports
- Analytics
- Fantasy Football
- Betting
- Data
website: https://nflmcp.com/
---
