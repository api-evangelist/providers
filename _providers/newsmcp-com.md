---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NewsMCP Agentic Access
  operation_count: 4
  slug: newsmcp-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.newsmcp.com
  baseurl_source: declared
  description: Health check endpoint. No authentication required.
  name: NewsMCP Health API
  slug: newsmcp-com-health-api
- baseURL: https://api.newsmcp.com
  baseurl_source: declared
  description: Check your own remaining allowance — never counts against it.
  name: NewsMCP Limits API
  slug: newsmcp-com-limits-api
- baseURL: https://api.newsmcp.com
  baseurl_source: declared
  description: Search synthesized news events, or fetch one by id.
  name: NewsMCP News API
  slug: newsmcp-com-news-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/newsmcp-com/capabilities/newsmcp-com-capability-edges.yml
  title: NewsMCP Business Capability Map
  type: CapabilityMap
  url: capabilities/newsmcp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/newsmcp-com/agentic-access/newsmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/newsmcp-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/newsmcp-com/rules/newsmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/newsmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/newsmcp-com/json-ld/newsmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/newsmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/newsmcp-com/vocabulary/newsmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/newsmcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/newsmcp-com/data-model/newsmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/newsmcp-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/newsmcp-com/changelog/newsmcp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/newsmcp-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/newsmcp-com/authentication/newsmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newsmcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/newsmcp-com/errors/newsmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newsmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/newsmcp-com/conformance/newsmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newsmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/newsmcp-com/llms/newsmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newsmcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/newsmcp-com/hosts/newsmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newsmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/newsmcp-com/vendors/newsmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newsmcp-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://newsmcp.com/playground
- group: start
  title: ''
  type: Login
  url: https://newsmcp.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://newsmcp.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/newsmcp-com/security/newsmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newsmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://newsmcp.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newsmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newsmcp.com/privacy
created: '2026-11-19'
description: NewsMCP is a product of NewsCatcher Inc., providing an AI‑powered news intelligence MCP server that aggregates live news into deduplicated story events. It offers a REST API and MCP interface for agents to query news by subject, trend, or specific story, with no API key required for initial exploration. The service includes tools for quickstart, event taxonomy, limits, and troubleshooting, targeting developers building AI agents and applications that need up‑to‑date news context.
image: https://newsmcp.com/og.png
json_schemas:
- name: CallerLimitsResponse
  property_count: 6
  slug: newsmcp-com-caller-limits-response
- name: EventSearchResponse
  property_count: 0
  slug: newsmcp-com-event-search-response
- name: EventSummaryResponse
  property_count: 0
  slug: newsmcp-com-event-summary-response
jsonld:
- class_count: 7
  name: Newsmcp Com Context
  property_count: 13
  slug: newsmcp-com-context
layout: provider
modified: '2026-11-19'
name: NewsMCP
nav: Providers
network: true
overview: 'NewsMCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Limits API, and News API. Tagged areas include News, Artificial Intelligence, News API, MCP, and Aggregation.


  The NewsMCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NewsMCP''s developer surface includes changelog, authentication, sandbox, documentation, and 17 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: NewsMCP API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: newsmcp-com-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 41.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.84
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: NewsMCP Authentication
  slug: newsmcp-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: NewsMCP Domain Security
  slug: newsmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: newsmcp-com
tags:
- News
- Artificial Intelligence
- News API
- MCP
- Aggregation
website: https://newsmcp.com/
---
