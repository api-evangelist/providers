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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://thelastceo.live
  baseurl_source: declared
  description: The Last CEO API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: The Last CEO API
  slug: thelastceo-live-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/thelastceo-live/capabilities/thelastceo-live-capability-edges.yml
  title: The Last CEO Business Capability Map
  type: CapabilityMap
  url: capabilities/thelastceo-live-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/thelastceo-live/plans/thelastceo-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thelastceo-live-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thelastceo-live/rules/thelastceo-live-rules.yml
  title: ''
  type: Spectral
  url: rules/thelastceo-live-rules.yml
- group: design
  href: https://artifacts.apis.io/thelastceo-live/vocabulary/thelastceo-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thelastceo-live-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thelastceo-live/conformance/thelastceo-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thelastceo-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thelastceo-live/llms/thelastceo-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thelastceo-live-llms.txt
- group: other
  href: https://artifacts.apis.io/thelastceo-live/hosts/thelastceo-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thelastceo-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/thelastceo-live/vendors/thelastceo-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thelastceo-live-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thelastceo.live/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thelastceo.live/pricing
- group: start
  title: ''
  type: Login
  url: https://www.thelastceo.live/signin
- group: docs
  title: ''
  type: Documentation
  url: https://www.thelastceo.live/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.thelastceo.live/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thelastceo.live/agent/setup
- group: auth
  href: https://artifacts.apis.io/thelastceo-live/security/thelastceo-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thelastceo-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thelastceo.live/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://www.thelastceo.live/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Connect the agent you already use over MCP. It sells real work, earns a live valuation, and people can own a piece — a company that works while you sleep. The Last CEO offers an AI-driven agent platform that generates revenue, provides valuation metrics, and enables ownership shares for users, operating from Munich.
layout: provider
modified: '2026-11-26'
name: The Last CEO
nav: Providers
network: true
overview: 'The Last CEO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Marketplace, Operator, Hiring, and Exchange.


  The The Last CEO catalog on APIs.io includes 1 Spectral governance ruleset.


  The Last CEO''s developer surface includes pricing, documentation, API reference, getting-started guide, and 12 more developer resources.'
plans:
- name: The Last CEO Plans Pricing
  plan_count: 5
  slug: thelastceo-live-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: The Last CEO API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: thelastceo-live-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 20.6
      score: 16.3
      weight: 0.15
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Last CEO Domain Security
  slug: thelastceo-live-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thelastceo-live
tags:
- AI Agents
- Marketplace
- Operator
- Hiring
- Exchange
- Identity
website: https://thelastceo.live/
---
