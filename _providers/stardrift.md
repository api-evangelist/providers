---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Stardrift Agentic Access
  operation_count: 32
  slug: stardrift-agentic-access
  summary_line: 32 operations · 22 acting
api_count: 1
apis:
- baseURL: https://stardrift.ai/api
  baseurl_source: declared
  description: The mcp-server API from Stardrift, for mcp-server.
  name: Stardrift MCP Server API
  slug: stardrift-mcp-server-api
- baseURL: https://stardrift.ai/api
  baseurl_source: declared
  description: The saved API from Stardrift, for saved.
  name: Stardrift Saved API
  slug: stardrift-saved-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/stardrift/agentic-access/stardrift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stardrift-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stardrift/rate-limits/stardrift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stardrift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stardrift/plans/stardrift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stardrift-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stardrift/rules/stardrift-rules.yml
  title: ''
  type: Spectral
  url: rules/stardrift-rules.yml
- group: design
  href: https://artifacts.apis.io/stardrift/json-ld/stardrift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stardrift-context.jsonld
- group: design
  href: https://artifacts.apis.io/stardrift/vocabulary/stardrift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stardrift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stardrift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stardrift/data-model/stardrift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stardrift-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stardrift/changelog/stardrift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stardrift-changelog.yml
- group: design
  href: https://artifacts.apis.io/stardrift/conventions/stardrift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stardrift-conventions.yml
- group: design
  href: https://artifacts.apis.io/stardrift/conventions/stardrift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stardrift-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stardrift/authentication/stardrift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stardrift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stardrift/scopes/stardrift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stardrift-scopes.yml
- group: design
  href: https://artifacts.apis.io/stardrift/lifecycle/stardrift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stardrift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stardrift/errors/stardrift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stardrift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stardrift/conformance/stardrift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stardrift-conformance.yml
- group: other
  href: https://artifacts.apis.io/stardrift/overlays/stardrift-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stardrift-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stardrift/llms/stardrift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stardrift-llms.txt
- group: other
  href: https://artifacts.apis.io/stardrift/a2a/stardrift-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stardrift-a2a.yml
- group: build
  href: https://artifacts.apis.io/stardrift/mcp/stardrift-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/stardrift-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stardrift/mcp/stardrift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stardrift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stardrift/well-known/stardrift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stardrift-well-known.yml
- group: other
  href: https://artifacts.apis.io/stardrift/hosts/stardrift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stardrift-hosts.yml
- group: build
  href: https://artifacts.apis.io/stardrift/integrations/stardrift-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stardrift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stardrift/vendors/stardrift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stardrift-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.stardrift.ai\
- group: auth
  href: https://artifacts.apis.io/stardrift/security/stardrift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stardrift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stardrift.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stardrift.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stardrift.ai/clients/other
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stardrift.ai/api-reference/mcp-server/list-trips
- group: company
  title: ''
  type: Blog
  url: https://stardrift.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://stardrift.ai/changelog
- group: company
  title: ''
  type: About
  url: https://stardrift.ai/about
- group: start
  title: ''
  type: SignUp
  url: https://stardrift.ai/authenticate?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stardrift.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stardrift.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stardrift
- group: other
  title: ''
  type: X
  url: https://x.com/stardrift_ai
created: '2026-12-23'
description: 'Stardrift (Kopfkino, Inc.) is a Y Combinator-backed free AI travel planner: a chat-based assistant that researches flights, hotels, and things to do, saves places, and builds shareable trip itineraries on the web and iOS. For developers it publishes a remote MCP server at https://stardrift.ai/mcp (Streamable HTTP with browser OAuth) that lets AI assistants such as Claude, ChatGPT, Cursor, VS Code, Codex and Gemini CLI read and edit a user''s trips, itineraries, recorded bookings and saved places.'
image: https://stardrift.ai/logo.png
json_schemas:
- name: AddEventRequest
  property_count: 12
  slug: stardrift-add-event-request
- name: FlightSearchInput
  property_count: 8
  slug: stardrift-flight-search-input
- name: HotelSearchInput
  property_count: 10
  slug: stardrift-hotel-search-input
- name: SavedItemOut
  property_count: 24
  slug: stardrift-saved-item-out
- name: SavedListOut
  property_count: 19
  slug: stardrift-saved-list-out
- name: UpdateStayRequest
  property_count: 9
  slug: stardrift-update-stay-request
jsonld:
- class_count: 66
  name: Stardrift Context
  property_count: 283
  slug: stardrift-context
layout: provider
mcp_servers:
- description: Remote MCP server at stardrift.ai over streamable HTTP requiring OAuth; 31 tools listed.
  name: Stardrift MCP Server
  slug: stardrift
modified: '2026-12-23'
name: Stardrift
nav: Providers
network: true
overview: 'Stardrift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP Server API and Saved API. Tagged areas include Company, Travel, Trip Planning, Artificial Intelligence, and Itineraries.


  The Stardrift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stardrift''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: Stardrift Plans Pricing
  plan_count: 1
  slug: stardrift-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Stardrift Rate Limits
  slug: stardrift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Stardrift API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 5
  slug: stardrift-rules
scopes:
- name: Stardrift Scopes
  scope_count: 7
  slug: stardrift-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.24
  coverage:
    artifact_dirs: 30
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 68.9
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stardrift Authentication
  slug: stardrift-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stardrift Domain Security
  slug: stardrift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: curate-a-saved-list
  slug: stardrift-curate-a-saved-list
  url: https://artifacts.apis.io/stardrift/skills/stardrift-curate-a-saved-list.md
- name: plan-a-trip-itinerary
  slug: stardrift-plan-a-trip-itinerary
  url: https://artifacts.apis.io/stardrift/skills/stardrift-plan-a-trip-itinerary.md
- name: record-bookings
  slug: stardrift-record-bookings
  url: https://artifacts.apis.io/stardrift/skills/stardrift-record-bookings.md
- name: search-and-save-flights-hotels
  slug: stardrift-search-and-save-flights-hotels
  url: https://artifacts.apis.io/stardrift/skills/stardrift-search-and-save-flights-hotels.md
slug: stardrift
tags:
- Company
- Travel
- Trip Planning
- Artificial Intelligence
- Itineraries
- MCP
website: https://stardrift.ai
---
