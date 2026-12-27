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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: piratefly-com Agentic Access
  operation_count: 1
  slug: piratefly-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Is today''s fare cheap? One endpoint compares the live cheapest fare on a route against that route''s own observed price history and returns a verdict, the best months to fly and how far ahead to book. '
  name: Flight Price Verdict API
  slug: price-verdict-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/piratefly-com/agentic-access/piratefly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piratefly-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/piratefly-com/rate-limits/piratefly-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/piratefly-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/piratefly-com/plans/piratefly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/piratefly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/piratefly-com/rules/piratefly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/piratefly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/piratefly-com/json-ld/piratefly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/piratefly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/piratefly-com/vocabulary/piratefly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/piratefly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/piratefly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/piratefly-com/data-model/piratefly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/piratefly-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/piratefly-com/authentication/piratefly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/piratefly-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/piratefly-com/errors/piratefly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/piratefly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/piratefly-com/conformance/piratefly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piratefly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/piratefly-com/llms/piratefly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piratefly-com-llms.txt
- group: build
  href: https://artifacts.apis.io/piratefly-com/mcp/piratefly-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/piratefly-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/piratefly-com/mcp/piratefly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/piratefly-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/piratefly-com/hosts/piratefly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/piratefly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/piratefly-com/vendors/piratefly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/piratefly-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://piratefly.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://piratefly.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/piratefly-com/security/piratefly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piratefly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piratefly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://piratefly.com/v1/docs
- group: docs
  title: ''
  type: APIReference
  url: https://piratefly.com/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://piratefly.com/api
- group: operate
  title: ''
  type: Support
  url: https://piratefly.com/contact
- group: company
  title: ''
  type: Blog
  url: https://piratefly.com/blog
- group: commercial
  href: https://artifacts.apis.io/piratefly-com/terms/piratefly-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/piratefly-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/piratefly-com/privacy/piratefly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/piratefly-com-privacy-policy.yml
created: '2026-10-30'
description: Piratefly is a free travel-price advisory service that tells users whether a flight price is a good deal right now (Buy/Wait/Your call) by comparing current fares to historical price observations. It monitors fare data across millions of routes, provides verdicts based on median and spread, and offers tools such as a fare index, CSV datasets, and an API for developers. The platform does not sell tickets but links out to airline or partner sites for booking.
image: https://piratefly.com/favicon.svg
json_schemas:
- name: Analisi
  property_count: 8
  slug: piratefly-com-analisi
jsonld:
- class_count: 1
  name: Piratefly Com Context
  property_count: 8
  slug: piratefly-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at piratefly.com.
  name: piratefly-com MCP Server
  slug: piratefly-com-mcp-yml
modified: '2026-10-30'
name: piratefly-com
nav: Providers
network: true
overview: 'piratefly-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Flights, Price Tracking, and Data Analytics.


  The piratefly-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  piratefly-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
plans:
- name: piratefly-com Plans Pricing
  plan_count: 2
  slug: piratefly-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: piratefly-com Rate Limits
  slug: piratefly-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: piratefly-com API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: piratefly-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 34.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.53
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.2
    catalog_earned_first_party: 16.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 16.5
    developer_ergonomics: 52.8
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/piratefly-com/piratefly-com-2026-11-03T141238.png
security:
- kind: authentication
  name: piratefly-com Authentication
  slug: piratefly-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: piratefly-com Domain Security
  slug: piratefly-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: cheapest-months
  slug: piratefly-com-cheapest-months
  url: https://artifacts.apis.io/piratefly-com/skills/piratefly-com-cheapest-months.md
- name: flight-price-verdict
  slug: piratefly-com-flight-price-verdict
  url: https://artifacts.apis.io/piratefly-com/skills/piratefly-com-flight-price-verdict.md
- name: watched-routes
  slug: piratefly-com-watched-routes
  url: https://artifacts.apis.io/piratefly-com/skills/piratefly-com-watched-routes.md
- name: when-to-book
  slug: piratefly-com-when-to-book
  url: https://artifacts.apis.io/piratefly-com/skills/piratefly-com-when-to-book.md
slug: piratefly-com
tags:
- Travel
- Flights
- Price Tracking
- Data Analytics
website: https://piratefly.com/
---
