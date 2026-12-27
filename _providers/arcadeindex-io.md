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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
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
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: ArcadeIndex Agentic Access
  operation_count: 26
  slug: arcadeindex-io-agentic-access
  summary_line: 26 operations · 8 acting
api_count: 1
apis:
- description: Remote MCP server (arcadeindex-catalog, Streamable HTTP, stateless, JSON responses) with the same catalog tools and JSON as the REST API, play_game for MCP Apps hosts, multiplayer guides, hosting requ
  name: ArcadeIndex MCP Server
  slug: arcadeindex-mcp
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Catalog API from ArcadeIndex, for catalog.
  name: ArcadeIndex Catalog API
  slug: arcadeindex-io-catalog-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Games API from ArcadeIndex, for games.
  name: ArcadeIndex Games API
  slug: arcadeindex-io-games-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Hosting API from ArcadeIndex, for hosting.
  name: ArcadeIndex Hosting API
  slug: arcadeindex-io-hosting-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Keys API from ArcadeIndex, for keys.
  name: ArcadeIndex Keys API
  slug: arcadeindex-io-keys-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Playtests API from ArcadeIndex, for playtests.
  name: ArcadeIndex Playtests API
  slug: arcadeindex-io-playtests-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Publish API from ArcadeIndex, for publish.
  name: ArcadeIndex Publish API
  slug: arcadeindex-io-publish-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Submissions API from ArcadeIndex, for submissions.
  name: ArcadeIndex Submissions API
  slug: arcadeindex-io-submissions-api
- baseURL: https://arcadeindex.io/api/v1
  baseurl_source: declared
  description: The Taxonomy API from ArcadeIndex, for taxonomy.
  name: ArcadeIndex Taxonomy API
  slug: arcadeindex-io-taxonomy-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/arcadeindex-io/agentic-access/arcadeindex-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcadeindex-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/arcadeindex-io/rate-limits/arcadeindex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcadeindex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcadeindex-io/plans/arcadeindex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcadeindex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/rules/arcadeindex-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arcadeindex-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/json-ld/arcadeindex-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcadeindex-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/vocabulary/arcadeindex-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcadeindex-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arcadeindex-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/data-model/arcadeindex-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcadeindex-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/conventions/arcadeindex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcadeindex-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/lifecycle/arcadeindex-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arcadeindex-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/errors/arcadeindex-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcadeindex-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/errors/arcadeindex-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcadeindex-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcadeindex-io/conformance/arcadeindex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcadeindex-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/arcadeindex-io/overlays/arcadeindex-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arcadeindex-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/arcadeindex-io/llms/arcadeindex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcadeindex-io-llms.txt
- group: build
  href: https://artifacts.apis.io/arcadeindex-io/mcp/arcadeindex-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arcadeindex-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arcadeindex-io/mcp/arcadeindex-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcadeindex-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arcadeindex-io/well-known/arcadeindex-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcadeindex-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcadeindex-io/hosts/arcadeindex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arcadeindex-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcadeindex-io/vendors/arcadeindex-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arcadeindex-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arcadeindex-io/authentication/arcadeindex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcadeindex-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arcadeindex-io/security/arcadeindex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcadeindex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcadeindex.io/
- group: docs
  title: ''
  type: APIReference
  url: https://arcadeindex.io/api/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcadeindex.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://arcadeindex.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://arcadeindex.io/api/plans
- group: start
  title: ''
  type: SignUp
  url: https://arcadeindex.io/portal/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcadeindex.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcadeindex.io/legal/privacy
- group: company
  title: ''
  type: About
  url: https://arcadeindex.io/about
- group: other
  title: ''
  type: APICatalog
  url: https://arcadeindex.io/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arcadeindex.io/legal/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://arcadeindex.io/legal/privacy
created: '2026-12-24'
description: ArcadeIndex is an index of free games you can play in the browser, each checked playable in a real browser by its verifier before it is listed and regularly after. It serves players, parents and teachers, and AI assistants that recommend games, with agent-ready metadata (genre, mood, session length, player count, difficulty, inputs and content rating). Developers and agents reach it through a REST API at arcadeindex.io/api/v1 described by a published OpenAPI 3.1 document, and a remote Streamable HTTP MCP server at arcadeindex.io/mcp that mirrors the REST tools and adds game publishing, hosting requests and agent play sessions.
image: https://arcadeindex.io/og-default.png
json_schemas:
- name: CatalogExport
  property_count: 5
  slug: arcadeindex-io-catalog-export
- name: GameControls
  property_count: 9
  slug: arcadeindex-io-game-controls
- name: ListEnvelope
  property_count: 11
  slug: arcadeindex-io-list-envelope
- name: PlaytestReport
  property_count: 20
  slug: arcadeindex-io-playtest-report
- name: PlaytestStepRequest
  property_count: 2
  slug: arcadeindex-io-playtest-step-request
- name: SingleEnvelope
  property_count: 6
  slug: arcadeindex-io-single-envelope
jsonld:
- class_count: 18
  name: Arcadeindex Io Context
  property_count: 102
  slug: arcadeindex-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at arcadeindex.io requiring an API key; 16 tools listed.
  name: ArcadeIndex MCP server
  slug: arcadeindex-catalog
modified: '2026-12-24'
name: ArcadeIndex
nav: Providers
network: true
overview: 'ArcadeIndex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Catalog API, Games API, Hosting API, and 6 more. Tagged areas include Company, Games, Browser Games, Catalog, and Search.


  The ArcadeIndex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ArcadeIndex''s developer surface includes authentication, API reference, documentation, pricing, signup flow, and 29 more developer resources.'
plans:
- name: ArcadeIndex Plans Pricing
  plan_count: 3
  slug: arcadeindex-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 8
  name: ArcadeIndex Rate Limits
  slug: arcadeindex-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ArcadeIndex API Rules
  rule_count: 58
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 3
  slug: arcadeindex-io-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ArcadeIndex Authentication
  slug: arcadeindex-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ArcadeIndex Domain Security
  slug: arcadeindex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: agent-playtest
  slug: arcadeindex-io-agent-playtest
  url: https://artifacts.apis.io/arcadeindex-io/skills/arcadeindex-io-agent-playtest.md
- name: find-a-game
  slug: arcadeindex-io-find-a-game
  url: https://artifacts.apis.io/arcadeindex-io/skills/arcadeindex-io-find-a-game.md
- name: publish-a-game
  slug: arcadeindex-io-publish-a-game
  url: https://artifacts.apis.io/arcadeindex-io/skills/arcadeindex-io-publish-a-game.md
slug: arcadeindex-io
tags:
- Company
- Games
- Browser Games
- Catalog
- Search
- MCP
- Agents
- Recommendations
website: https://arcadeindex.io/
---
