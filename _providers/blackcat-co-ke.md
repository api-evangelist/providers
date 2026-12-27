---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://blackcat.co.ke
  baseurl_source: declared
  description: 'Unauthenticated HTTP and Server-Sent Events API on blackcat.co.ke for the Signal Commons: the JSON dossier, the live 4x16 arena grid and its event stream, the shared DAW pattern library and Top-10 cha'
  name: BlackCat Signal Commons HTTP API
  slug: signal-commons-http-api
- description: Stateless remote MCP server (JSON-RPC 2.0, protocol 2025-03-26, streamable HTTP) with no API key, exposing tools to read the dossier and projects, assess engineering fit, inspect and flip arena cells,
  name: BlackCat Signal Commons MCP Server
  slug: signal-commons-mcp
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/blackcat-co-ke/rate-limits/blackcat-co-ke-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blackcat-co-ke-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/blackcat-co-ke/rules/blackcat-co-ke-rules.yml
  title: ''
  type: Spectral
  url: rules/blackcat-co-ke-rules.yml
- group: design
  href: https://artifacts.apis.io/blackcat-co-ke/json-ld/blackcat-co-ke-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blackcat-co-ke-context.jsonld
- group: design
  href: https://artifacts.apis.io/blackcat-co-ke/vocabulary/blackcat-co-ke-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blackcat-co-ke-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blackcat-co-ke/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blackcat-co-ke/data-model/blackcat-co-ke-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blackcat-co-ke-data-model.yml
- group: design
  href: https://artifacts.apis.io/blackcat-co-ke/conventions/blackcat-co-ke-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blackcat-co-ke-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blackcat-co-ke/security/blackcat-co-ke-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blackcat-co-ke-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackcat-co-ke/authentication/blackcat-co-ke-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackcat-co-ke-authentication.yml
- group: design
  href: https://artifacts.apis.io/blackcat-co-ke/conformance/blackcat-co-ke-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackcat-co-ke-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blackcat-co-ke/llms/blackcat-co-ke-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackcat-co-ke-llms.txt
- group: other
  href: https://artifacts.apis.io/blackcat-co-ke/a2a/blackcat-co-ke-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/blackcat-co-ke-a2a.yml
- group: build
  href: https://artifacts.apis.io/blackcat-co-ke/mcp/blackcat-co-ke-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blackcat-co-ke-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blackcat-co-ke/mcp/blackcat-co-ke-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blackcat-co-ke-mcp.yml
- group: auth
  href: https://artifacts.apis.io/blackcat-co-ke/well-known/blackcat-co-ke-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blackcat-co-ke-security.txt
- group: agent
  href: https://artifacts.apis.io/blackcat-co-ke/well-known/blackcat-co-ke-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackcat-co-ke-well-known.yml
- group: other
  href: https://artifacts.apis.io/blackcat-co-ke/hosts/blackcat-co-ke-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blackcat-co-ke-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackcat-co-ke/vendors/blackcat-co-ke-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blackcat-co-ke-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blackcat-co-ke/security/blackcat-co-ke-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackcat-co-ke-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackcat-co-ke/security/blackcat-co-ke-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackcat-co-ke-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blackcat.co.ke/
- group: docs
  title: ''
  type: Documentation
  url: https://blackcat.co.ke/docs
- group: docs
  title: ''
  type: APIReference
  url: https://blackcat.co.ke/api/docs
- group: company
  title: ''
  type: Blog
  url: https://blackcat.co.ke/field-notes
- group: company
  title: ''
  type: BlogRSS
  url: https://blackcat.co.ke/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/m0th3rch1p
- group: other
  title: ''
  type: APICatalog
  url: https://blackcat.co.ke/.well-known/api-catalog
created: '2026-12-23'
description: 'BlackCat Signal Commons is the public site and agent-facing commons run by Njagi Muriithi (brand: Black Cat), a Full-Stack Systems Engineer and Cloud Architect based in Nairobi, Kenya. Beyond the portfolio and dossier, blackcat.co.ke publishes an unauthenticated HTTP API and a stateless remote MCP server (JSON-RPC 2.0, streamable HTTP) that let people and AI agents read his engineering dossier and projects, inspect and play a shared 4x16 step-sequencer arena, co-author two living books, and publish and vote on DAW patterns, plus an A2A agent card, an RFC 9727 API catalog, llms.txt and an agent skill file.'
json_schemas:
- name: GetApiArenaResponse
  property_count: 5
  slug: blackcat-co-ke-get-api-arena-response
- name: GetApiArenaStreamResponse
  property_count: 8
  slug: blackcat-co-ke-get-api-arena-stream-response
- name: GetApiBookResponse
  property_count: 4
  slug: blackcat-co-ke-get-api-book-response
- name: GetApiHealthResponse
  property_count: 6
  slug: blackcat-co-ke-get-api-health-response
- name: PostApiArenaFlipRequest
  property_count: 4
  slug: blackcat-co-ke-post-api-arena-flip-request
- name: PostApiMcpRequest
  property_count: 4
  slug: blackcat-co-ke-post-api-mcp-request
jsonld:
- class_count: 14
  name: Blackcat Co Ke Context
  property_count: 36
  slug: blackcat-co-ke-context
layout: provider
mcp_servers:
- description: Remote MCP server at blackcat.co.ke over streamable HTTP; 14 tools listed.
  name: BlackCat Signal Commons MCP Server
  slug: blackcat-portfolio-mcp
modified: '2026-12-23'
name: BlackCat Signal Commons
nav: Providers
network: true
overview: 'BlackCat Signal Commons is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including HTTP API, and 1 more. Tagged areas include Company, MCP, AI Agents, A2A, and Portfolio.


  The BlackCat Signal Commons catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BlackCat Signal Commons'' developer surface includes authentication, documentation, API reference, engineering blog, and 23 more developer resources.'
plans:
- name: BlackCat Signal Commons Plans Pricing
  plan_count: 0
  slug: blackcat-co-ke-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: BlackCat Signal Commons Rate Limits
  slug: blackcat-co-ke-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: BlackCat Signal Commons API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: blackcat-co-ke-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 29.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 32.0
    discoverability: 81.7
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BlackCat Signal Commons Authentication
  slug: blackcat-co-ke-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BlackCat Signal Commons Domain Security
  slug: blackcat-co-ke-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: BlackCat Signal Commons Vulnerability Disclosure
  slug: blackcat-co-ke-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: blackcat-co-ke-arena-play
  slug: blackcat-co-ke-arena-play
  url: https://artifacts.apis.io/blackcat-co-ke/skills/blackcat-co-ke-arena-play.md
slug: blackcat-co-ke
tags:
- Company
- MCP
- AI Agents
- A2A
- Portfolio
- Kenya
- Music
website: https://blackcat.co.ke/
---
