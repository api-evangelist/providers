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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: thingstodoapi-com Agentic Access
  operation_count: 5
  slug: thingstodoapi-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.thingstodoapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Coverage API from thingstodoapi-com — 1 operation(s) for coverage.
  name: thingstodoapi-com Coverage API
  phrasing_intents:
  - id: listCoverage
    intent: List metros and cities covered
    question: Which metros and cities does Thingstodo cover?
  phrasing_ops: 1
  slug: thingstodoapi-com-coverage-api
- baseURL: https://api.thingstodoapi.com
  baseurl_source: declared
  description: The Events API from thingstodoapi-com — 1 operation(s) for events.
  name: thingstodoapi-com Events API
  phrasing_intents:
  - id: getEvent
    intent: Get one event
    question: What details are stored for a single event?
  phrasing_ops: 1
  slug: thingstodoapi-com-events-api
- baseURL: https://api.thingstodoapi.com
  baseurl_source: declared
  description: The Keys API from thingstodoapi-com — 1 operation(s) for keys.
  name: thingstodoapi-com Keys API
  phrasing_intents:
  - id: createKey
    intent: Get a free API key
    question: How do I get a free API key for Thingstodo?
  phrasing_ops: 1
  slug: thingstodoapi-com-keys-api
- baseURL: https://api.thingstodoapi.com
  baseurl_source: declared
  description: The Mcp API from thingstodoapi-com — 1 operation(s) for mcp.
  name: thingstodoapi-com MCP API
  phrasing_intents:
  - id: mcp
    intent: Send an MCP request to the tools server
    question: How do I call the MCP server over Streamable HTTP?
  phrasing_ops: 1
  slug: thingstodoapi-com-mcp-api
- baseURL: https://api.thingstodoapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Search API from thingstodoapi-com — 1 operation(s) for search.
  name: thingstodoapi-com Search API
  phrasing_intents:
  - id: searchEvents
    intent: Search events by words, time and place
    question: What comedy shows are on this Friday night in the Mission?
  phrasing_ops: 1
  slug: thingstodoapi-com-search-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/thingstodoapi-com/capabilities/thingstodoapi-com-capability-edges.yml
  title: thingstodoapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/thingstodoapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thingstodoapi-com/agentic-access/thingstodoapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thingstodoapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thingstodoapi-com/rate-limits/thingstodoapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thingstodoapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thingstodoapi-com/plans/thingstodoapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thingstodoapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/rules/thingstodoapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thingstodoapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/json-ld/thingstodoapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thingstodoapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/vocabulary/thingstodoapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thingstodoapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thingstodoapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/data-model/thingstodoapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thingstodoapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/conventions/thingstodoapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thingstodoapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thingstodoapi-com/authentication/thingstodoapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thingstodoapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/errors/thingstodoapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thingstodoapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thingstodoapi-com/conformance/thingstodoapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thingstodoapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thingstodoapi-com/llms/thingstodoapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thingstodoapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thingstodoapi-com/well-known/thingstodoapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thingstodoapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thingstodoapi-com/hosts/thingstodoapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thingstodoapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thingstodoapi-com/vendors/thingstodoapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thingstodoapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/thingstodoapi-com/packages/thingstodoapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/thingstodoapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/thingstodoapi-com/packages/thingstodoapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/thingstodoapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thingstodoapi.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://thingstodoapi.com/signup/
- group: start
  title: ''
  type: Sandbox
  url: https://thingstodoapi.com/console/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thingstodoapi.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://thingstodoapi.com/docs/
- group: auth
  href: https://artifacts.apis.io/thingstodoapi-com/security/thingstodoapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thingstodoapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thingstodoapi.com/
- group: commercial
  href: https://artifacts.apis.io/thingstodoapi-com/terms/thingstodoapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thingstodoapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thingstodoapi-com/privacy/thingstodoapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thingstodoapi-com-privacy-policy.yml
created: '2026-10-31'
description: 'Fast, accurate, localized events API for agentic applications: every show, concert, pop-up, market and party as JSON, over REST or MCP. The API reads all sources: local papers, calendars, social media accounts and more so you don’t have to. It provides a knowledge base for shows, talks, pop-ups, markets, festivals, and more, enabling AI agents and apps to discover local events easily.'
finops:
- has_sources: true
  method: derived
  name: thingstodoapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: thingstodoapi-com-finops
  template: true
image: https://thingstodoapi.com/og.png?v=2
json_schemas:
- name: Event
  property_count: 14
  slug: thingstodoapi-com-event
jsonld:
- class_count: 1
  name: Thingstodoapi Com Context
  property_count: 14
  slug: thingstodoapi-com-context
layout: provider
modified: '2026-10-31'
name: thingstodoapi-com
nav: Providers
network: true
overview: 'thingstodoapi-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Coverage API, Events API, Keys API, and 2 more. Tagged areas include Event, Local, Artificial Intelligence, JSON, and MCP.


  The thingstodoapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  thingstodoapi-com''s developer surface includes authentication, signup flow, sandbox, API reference, and 24 more developer resources.'
plans:
- name: thingstodoapi-com Plans Pricing
  plan_count: 3
  slug: thingstodoapi-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: thingstodoapi-com Rate Limits
  slug: thingstodoapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: thingstodoapi-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: thingstodoapi-com-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.99
  coverage:
    artifact_dirs: 37
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thingstodoapi-com/thingstodoapi-com-2026-11-03T144705.png
security:
- kind: authentication
  name: thingstodoapi-com Authentication
  slug: thingstodoapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: thingstodoapi-com Domain Security
  slug: thingstodoapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: get-event
  slug: thingstodoapi-com-get_event
  url: https://artifacts.apis.io/thingstodoapi-com/skills/thingstodoapi-com-get_event.md
- name: list-coverage
  slug: thingstodoapi-com-list_coverage
  url: https://artifacts.apis.io/thingstodoapi-com/skills/thingstodoapi-com-list_coverage.md
- name: search-events
  slug: thingstodoapi-com-search_events
  url: https://artifacts.apis.io/thingstodoapi-com/skills/thingstodoapi-com-search_events.md
slug: thingstodoapi-com
tags:
- Event
- Local
- Artificial Intelligence
- JSON
- MCP
website: https://thingstodoapi.com/
---
