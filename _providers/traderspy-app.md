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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TraderSpy Agentic Access
  operation_count: 19
  slug: traderspy-app-agentic-access
  summary_line: 19 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.traderspy.app
  baseurl_source: declared
  description: The AI signals API from TraderSpy — 3 operation(s) for ai signals.
  name: TraderSpy AI signals API
  slug: traderspy-app-ai-signals-api
- baseURL: https://api.traderspy.app
  baseurl_source: declared
  description: The Analysis API from TraderSpy — 3 operation(s) for analysis.
  name: TraderSpy Analysis API
  slug: traderspy-app-analysis-api
- baseURL: https://api.traderspy.app
  baseurl_source: declared
  description: The Market data API from TraderSpy — 4 operation(s) for market data.
  name: TraderSpy Market data API
  slug: traderspy-app-market-data-api
- baseURL: https://api.traderspy.app
  baseurl_source: declared
  description: The Smart money API from TraderSpy — 7 operation(s) for smart money.
  name: TraderSpy Smart money API
  slug: traderspy-app-smart-money-api
- baseURL: https://api.traderspy.app
  baseurl_source: declared
  description: The Your strategies API from TraderSpy — 2 operation(s) for your strategies.
  name: TraderSpy Your strategies API
  slug: traderspy-app-your-strategies-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/traderspy-app/capabilities/traderspy-app-capability-edges.yml
  title: TraderSpy Business Capability Map
  type: CapabilityMap
  url: capabilities/traderspy-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/traderspy-app/agentic-access/traderspy-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traderspy-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/traderspy-app/plans/traderspy-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traderspy-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traderspy-app/rules/traderspy-app-rules.yml
  title: ''
  type: Spectral
  url: rules/traderspy-app-rules.yml
- group: design
  href: https://artifacts.apis.io/traderspy-app/json-ld/traderspy-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traderspy-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/traderspy-app/vocabulary/traderspy-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traderspy-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traderspy-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traderspy-app/data-model/traderspy-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traderspy-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/traderspy-app/errors/traderspy-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traderspy-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traderspy-app/conformance/traderspy-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traderspy-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/traderspy-app/llms/traderspy-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traderspy-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/traderspy-app/well-known/traderspy-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traderspy-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/traderspy-app/hosts/traderspy-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traderspy-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/traderspy-app/vendors/traderspy-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/traderspy-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/traderspy-app/authentication/traderspy-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traderspy-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traderspy-app/security/traderspy-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traderspy-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traderspy.app/
- group: docs
  title: ''
  type: Documentation
  url: https://traderspy.app/api
- group: commercial
  title: ''
  type: Pricing
  url: https://traderspy.app/pricing
- group: company
  title: ''
  type: About
  url: https://traderspy.app/about
- group: operate
  title: ''
  type: Support
  url: https://traderspy.app/help-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traderspy.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traderspy.app/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://blog.traderspy.app/en/
created: '2026-11-26'
description: TraderSpy is an AI‑powered crypto market analytics platform that provides live market data, smart‑money tracking, AI‑generated signals, and customizable alert strategies across major futures exchanges. Users can schedule research routines, connect their own data sources, and integrate the service with AI assistants via a read‑only MCP connector. The platform offers free and paid plans with AI credits for advanced analysis.
image: https://traderspy.app/og-image.jpg?v=20261003
json_schemas:
- name: Condition
  property_count: 5
  slug: traderspy-app-condition
jsonld:
- class_count: 2
  name: Traderspy App Context
  property_count: 6
  slug: traderspy-app-context
layout: provider
modified: '2026-11-26'
name: TraderSpy
nav: Providers
network: true
overview: 'TraderSpy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI signals API, Analysis API, Market data API, and 2 more. Tagged areas include Company, Artificial Intelligence, Cryptocurrency, Analytics, and Market Data.


  The TraderSpy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TraderSpy''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 19 more developer resources.'
plans:
- name: TraderSpy Plans Pricing
  plan_count: 2
  slug: traderspy-app-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TraderSpy API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: traderspy-app-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 20.6
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TraderSpy Authentication
  slug: traderspy-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TraderSpy Domain Security
  slug: traderspy-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: traderspy-app
tags:
- Company
- Artificial Intelligence
- Cryptocurrency
- Analytics
- Market Data
website: https://traderspy.app/
---
