---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: LONG Events Agentic Access
  operation_count: 11
  slug: long-events-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://long.events/functions/v1
  baseurl_source: declared
  description: Live pricing and x402 resource metadata.
  name: LONG Events Discovery API
  slug: long-events-discovery-api
- baseURL: https://long.events/functions/v1
  baseurl_source: declared
  description: Conference weeks, festivals, cities, tags, and linked side events.
  name: LONG Events Event weeks API
  slug: long-events-event-weeks-api
- baseURL: https://long.events/functions/v1
  baseurl_source: declared
  description: Event discovery, set times, schedules, artist identity, and concerts by artist.
  name: LONG Events Events and artists API
  slug: long-events-events-and-artists-api
- baseURL: https://long.events/functions/v1
  baseurl_source: declared
  description: Immutable weekly city and headliner chart with verified public profile handles.
  name: LONG Events LONG 5 API
  slug: long-events-long-5-api
- baseURL: https://long.events/functions/v1
  baseurl_source: declared
  description: Streamable-HTTP Model Context Protocol discovery and tool calls.
  name: LONG Events MCP API
  slug: long-events-mcp-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/long-events/capabilities/long-events-capability-edges.yml
  title: LONG Events Business Capability Map
  type: CapabilityMap
  url: capabilities/long-events-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/long-events/agentic-access/long-events-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/long-events-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/long-events/rules/long-events-rules.yml
  title: ''
  type: Spectral
  url: rules/long-events-rules.yml
- group: design
  href: https://artifacts.apis.io/long-events/json-ld/long-events-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/long-events-context.jsonld
- group: design
  href: https://artifacts.apis.io/long-events/vocabulary/long-events-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/long-events-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/long-events/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/long-events/data-model/long-events-data-model.yml
  title: ''
  type: DataModel
  url: data-model/long-events-data-model.yml
- group: design
  href: https://artifacts.apis.io/long-events/errors/long-events-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/long-events-problem-types.yml
- group: design
  href: https://artifacts.apis.io/long-events/conformance/long-events-conformance.yml
  title: ''
  type: Conformance
  url: conformance/long-events-conformance.yml
- group: agent
  href: https://artifacts.apis.io/long-events/llms/long-events-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/long-events-llms.txt
- group: agent
  href: https://artifacts.apis.io/long-events/mcp/long-events-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/long-events-mcp.yml
- group: agent
  href: https://artifacts.apis.io/long-events/well-known/long-events-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/long-events-well-known.yml
- group: other
  href: https://artifacts.apis.io/long-events/hosts/long-events-hosts.yml
  title: ''
  type: Hosts
  url: hosts/long-events-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://long.events/llms.txt
- group: auth
  href: https://artifacts.apis.io/long-events/authentication/long-events-authentication.yml
  title: ''
  type: Authentication
  url: authentication/long-events-authentication.yml
- group: auth
  href: https://artifacts.apis.io/long-events/security/long-events-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/long-events-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://long.events/
- group: docs
  title: ''
  type: Documentation
  url: https://long.events/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://long.events/functions/v1/api-pricing
created: '2026-11-17'
description: LONG Events provides searchable worldwide event data for AI agents, offering both MCP and REST interfaces. Users can discover events, schedules, artists, and venues for free, with transparent pay‑per‑call pricing via x402 payments. The platform supplies real‑time event weeks, side events, and detailed metadata without requiring an account for initial queries, supporting agents to act on contextual event information.
image: https://long.events/long-og.png
json_schemas:
- name: EventWeeksRequest
  property_count: 11
  slug: long-events-event-weeks-request
- name: EventsRequest
  property_count: 34
  slug: long-events-events-request
- name: JsonRpcRequest
  property_count: 4
  slug: long-events-json-rpc-request
- name: LongFiveResponse
  property_count: 5
  slug: long-events-long-five-response
- name: McpServerCard
  property_count: 10
  slug: long-events-mcp-server-card
- name: SuccessEnvelope
  property_count: 2
  slug: long-events-success-envelope
jsonld:
- class_count: 9
  name: Long Events Context
  property_count: 60
  slug: long-events-context
layout: provider
mcp_servers:
- description: Remote MCP server at long.events requiring an API key.
  name: LONG Events MCP Server
  slug: long-events-mcp-yml
modified: '2026-11-17'
name: LONG Events
nav: Providers
network: true
overview: 'LONG Events publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Event weeks API, Events and artists API, and 2 more. Tagged areas include Event, Artificial Intelligence, Data, MCP, and REST.


  The LONG Events catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LONG Events'' developer surface includes API reference, authentication, documentation, pricing, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: LONG Events API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: long-events-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/long-events/long-events-2026-12-08T225247.png
security:
- kind: authentication
  name: LONG Events Authentication
  slug: long-events-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: LONG Events Domain Security
  slug: long-events-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: long-events-event-weeks-action
  slug: long-events-event-weeks-action
  url: https://artifacts.apis.io/long-events/skills/long-events-event-weeks-action.md
- name: long-events-mcp-interaction
  slug: long-events-mcp-interaction
  url: https://artifacts.apis.io/long-events/skills/long-events-mcp-interaction.md
- name: long-events-run-event-action
  slug: long-events-run-event-action
  url: https://artifacts.apis.io/long-events/skills/long-events-run-event-action.md
slug: long-events
tags:
- Event
- Artificial Intelligence
- Data
- MCP
- REST
website: https://long.events/
---
