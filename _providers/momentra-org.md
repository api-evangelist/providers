---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Momentra Agentic Access
  operation_count: 17
  slug: momentra-org-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 3
apis:
- baseURL: https://prod.agent.us.api.momentra.org/api/v1
  baseurl_source: declared
  description: REST API to index local organizations' calendars and search, list and pull their upcoming events with an mck_ bearer token; also documents the MCP JSON-RPC endpoint.
  name: Momentra Events API
  slug: momentra-events-api
- description: Remote MCP server (OAuth 2.1 / CIMD) exposing indexing, event search and fetch, editorial brief matching and curation tools to AI assistants.
  name: Momentra MCP Server
  slug: momentra-mcp-server
- baseURL: https://agents.momentra.org
  baseurl_source: declared
  description: Agent-facing REST surface on agents.momentra.org for searching businesses and events, indexing organizations and quoting paid event pulls through ZeroClick, x402 and MPP payment schemes.
  name: Momentra ZeroClick Agent API
  slug: momentra-zeroclick-agent-api
artifact_total: 17
common:
- group: design
  href: https://artifacts.apis.io/momentra-org/conventions/momentra-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/momentra-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/momentra-org/lifecycle/momentra-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/momentra-org-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/momentra-org/mcp/momentra-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/momentra-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/momentra-org/agentic-access/momentra-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/momentra-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/momentra-org/rate-limits/momentra-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/momentra-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/momentra-org/plans/momentra-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/momentra-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/momentra-org/rules/momentra-org-rules.yml
  title: ''
  type: Spectral
  url: rules/momentra-org-rules.yml
- group: design
  href: https://artifacts.apis.io/momentra-org/json-ld/momentra-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/momentra-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/momentra-org/vocabulary/momentra-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/momentra-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/momentra-org/data-model/momentra-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/momentra-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/momentra-org/errors/momentra-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/momentra-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/momentra-org/conformance/momentra-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/momentra-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/momentra-org/llms/momentra-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momentra-org-llms.txt
- group: other
  href: https://artifacts.apis.io/momentra-org/a2a/momentra-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/momentra-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/momentra-org/well-known/momentra-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momentra-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/momentra-org/hosts/momentra-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/momentra-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/momentra-org/integrations/momentra-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/momentra-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/momentra-org/vendors/momentra-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/momentra-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/momentra-org/scopes/momentra-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/momentra-org-scopes.yml
- group: auth
  href: https://artifacts.apis.io/momentra-org/authentication/momentra-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/momentra-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/momentra-org/security/momentra-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momentra-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://momentra.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.momentra.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://momentra.org/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.momentra.org/api-reference/search/search-organizations-by-name-or-domain-free-identity-scoped
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.momentra.org/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.momentra.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Momentra-Network
- group: commercial
  title: ''
  type: Pricing
  url: https://momentra.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://momentra.org/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://momentra.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://momentra.org/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.momentra.org/
created: '2026-12-16'
description: Momentra turns calendars published by venues, libraries and other local organizations into structured event feeds for apps, guides and newsletters. Developers index an organization website and search or pull its upcoming events through a bearer-token REST API, a remote MCP server secured with OAuth 2.1, or the ZeroClick agent storefront, paying per event returned while indexing and search are free.
image: https://momentra.org/__l5e/assets-v1/e829ef81-f9b9-4258-ba42-2f221babb0bc/og-homepage.jpg
json_schemas:
- name: EventList
  property_count: 3
  slug: momentra-org-event-list
- name: Event
  property_count: 16
  slug: momentra-org-event
- name: JsonRpcRequest
  property_count: 4
  slug: momentra-org-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: momentra-org-json-rpc-response
- name: Organization
  property_count: 15
  slug: momentra-org-organization
jsonld:
- class_count: 25
  name: Momentra Org Context
  property_count: 54
  slug: momentra-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.momentra.org over streamable HTTP requiring OAuth; 26 tools listed.
  name: Momentra MCP Server
  slug: momentra-mcp-server
modified: '2026-12-16'
name: Momentra
nav: Providers
network: true
overview: 'Momentra publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network, including Events API, ZeroClick Agent API, and 1 more. Tagged areas include Event, Local Events, Calendar, Event Data, and MCP.


  The Momentra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Momentra''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Momentra Plans Pricing
  plan_count: 4
  slug: momentra-org-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Momentra Rate Limits
  slug: momentra-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Momentra API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 3
  slug: momentra-org-rules
scopes:
- name: Momentra Scopes
  scope_count: 1
  slug: momentra-org-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.1
    developer_ergonomics: 51.2
    discoverability: 80.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Momentra Authentication
  slug: momentra-org-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Momentra Domain Security
  slug: momentra-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: momentra-org
tags:
- Event
- Local Events
- Calendar
- Event Data
- MCP
- Agents
website: https://momentra.org/
---
