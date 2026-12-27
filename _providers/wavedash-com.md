---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 20.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Wavedash provides a browser‑based gaming platform with an HTTP API for managing games, leaderboards, and player data, documented at the developer portal.
  name: Wavedash API
  slug: wavedash-api
- baseURL: https://api.wavedash.com
  baseurl_source: declared
  description: Wavedash API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Wavedash API
  slug: wavedash-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Wavedash Com Webhooks
  slug: wavedash-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/wavedash-com/capabilities/wavedash-com-capability-edges.yml
  title: Wavedash Business Capability Map
  type: CapabilityMap
  url: capabilities/wavedash-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/wavedash-com/rules/wavedash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wavedash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wavedash-com/json-ld/wavedash-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wavedash-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wavedash-com/vocabulary/wavedash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wavedash-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wavedash-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wavedash-com/asyncapi/wavedash-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wavedash-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wavedash-com/data-model/wavedash-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wavedash-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wavedash-com/conformance/wavedash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wavedash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wavedash-com/llms/wavedash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wavedash-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wavedash-com/hosts/wavedash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavedash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wavedash-com/vendors/wavedash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wavedash-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://wavedash.com/help
- group: start
  title: ''
  type: Sandbox
  url: https://wavedash.com/games/tags/sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://wavedash.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://wavedash.com/games/tags/management
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wavedash.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wavedash.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wavedash.com/getting-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wavedash.com/
- group: auth
  href: https://artifacts.apis.io/wavedash-com/security/wavedash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavedash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wavedash.com/
coverage:
  checked: '2026-11-28'
  detail: Docs are served as a JavaScript shell requiring rendering, no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://wavedash.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Wavedash offers browser‑based gaming where users can play high‑performance games instantly without downloads or installations. The platform emphasizes zero input lag and native‑like performance, supporting a variety of game genres directly in the web browser. It provides a seamless, instant‑play experience for gamers worldwide.
image: https://static.wavedash.com/cdn-cgi/image/dpr=1/images/og.jpg
json_schemas:
- name: PatchApiGamesGameidLeaderboardsByNameNameRequest
  property_count: 4
  slug: wavedash-com-patch-api-games-gameid-leaderboards-by-name-name-request
- name: PatchApiGamesGameidLeaderboardsByNameNameResponse
  property_count: 7
  slug: wavedash-com-patch-api-games-gameid-leaderboards-by-name-name-response
- name: PatchApiGamesGameidLeaderboardsLeaderboardidRequest
  property_count: 4
  slug: wavedash-com-patch-api-games-gameid-leaderboards-leaderboardid-request
- name: PatchApiGamesGameidLeaderboardsLeaderboardidResponse
  property_count: 7
  slug: wavedash-com-patch-api-games-gameid-leaderboards-leaderboardid-response
- name: PatchApiGamesResponse
  property_count: 1
  slug: wavedash-com-patch-api-games-response
- name: PostWebhooksWavedashRequest
  property_count: 2
  slug: wavedash-com-post-webhooks-wavedash-request
jsonld:
- class_count: 10
  name: Wavedash Com Context
  property_count: 14
  slug: wavedash-com-context
layout: provider
modified: '2026-11-28'
name: Wavedash
nav: Providers
network: true
overview: 'Wavedash is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Wavedash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wavedash''s developer surface includes support, sandbox, API reference, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Wavedash API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: wavedash-com-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 29.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 55.1
    discoverability: 58.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wavedash Domain Security
  slug: wavedash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wavedash-com
tags:
- Company
website: https://wavedash.com/
---
