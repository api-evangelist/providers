---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://platform.liner.com
  baseurl_source: declared
  description: 'Liner API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Liner API
  slug: liner-com-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/liner-com/rate-limits/liner-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liner-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liner-com/plans/liner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liner-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liner-com/rules/liner-com-rules.yml
  title: ''
  type: Spectral
  url: rules/liner-com-rules.yml
- group: design
  href: https://artifacts.apis.io/liner-com/json-ld/liner-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liner-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/liner-com/vocabulary/liner-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liner-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/liner-com/data-model/liner-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liner-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/liner-com/authentication/liner-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liner-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/liner-com/lifecycle/liner-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/liner-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liner-com/lifecycle/liner-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liner-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liner-com/conformance/liner-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liner-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liner-com/llms/liner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/liner-com/well-known/liner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/liner-com/hosts/liner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/liner-com/vendors/liner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liner-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liner.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.liner.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liner.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liner.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://liner.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://liner.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://liner.com/developers/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://liner.com/developers
- group: company
  title: ''
  type: Blog
  url: https://build.liner.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://liner.com/developers/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://platform.liner.com/keys
- group: auth
  href: https://artifacts.apis.io/liner-com/security/liner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liner.com/
created: '2026-11-17'
description: Liner is an AI research agent platform that provides accurate search, scholarly assistance, writing tools, and a suite of specialized AI-powered research agents. The service offers APIs and MCP endpoints for integration, pricing plans for professionals, and extensive documentation for developers. Liner emphasizes privacy, safety, and compliance, with clear terms of service and usage policies. The company is headquartered in the United States and focuses on delivering trustworthy AI insights for academic and professional users.
image: https://assets.liner.com/web/og_image.jpg
json_schemas:
- name: GetApiV1CreditsBalanceResponse
  property_count: 4
  slug: liner-com-get-api-v1-credits-balance-response
- name: PostApiV1AgentsSearchRequest
  property_count: 2
  slug: liner-com-post-api-v1-agents-search-request
- name: PostApiV1ChatCompletionsRequest
  property_count: 3
  slug: liner-com-post-api-v1-chat-completions-request
- name: PostApiV1RerankResponse
  property_count: 3
  slug: liner-com-post-api-v1-rerank-response
- name: PostApiV1ToolsSearchScholarRequest
  property_count: 4
  slug: liner-com-post-api-v1-tools-search-scholar-request
- name: PostApiV1ToolsSearchScholarResponse
  property_count: 3
  slug: liner-com-post-api-v1-tools-search-scholar-response
jsonld:
- class_count: 13
  name: Liner Com Context
  property_count: 19
  slug: liner-com-context
layout: provider
modified: '2026-11-17'
name: Liner
nav: Providers
network: true
overview: 'Liner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Agents, Platform, and Productivity.


  The Liner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Liner''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: Liner Plans Pricing
  plan_count: 5
  slug: liner-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 11
  name: Liner Rate Limits
  slug: liner-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Liner API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: liner-com-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 45.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liner-com/liner-com-2026-12-08T224756.png
security:
- kind: authentication
  name: Liner Authentication
  slug: liner-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Liner Domain Security
  slug: liner-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: liner-com
tags:
- Artificial Intelligence
- Research
- Agents
- Platform
- Productivity
website: https://liner.com/
---
