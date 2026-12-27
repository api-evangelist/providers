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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PinData API Agentic Access
  operation_count: 10
  slug: pindataapi-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the PinData Pinterest and boutique-stay endpoints as read-only tools, with OAuth 2.1 PKCE at mcp.pindataapi.com and an API-key endpoint at api.pindataapi.com
  name: PinData Remote MCP Server
  slug: pindata-mcp
- baseURL: https://api.pindataapi.com
  baseurl_source: declared
  description: Search boutique short-term stays, nightly USD pricing, Superhost ratings, and global rental market benchmarks.
  name: PinData API Airbnb Boutique Stays & Markets API
  slug: pindataapi-com-airbnb-boutique-stays-markets-api
- baseURL: https://api.pindataapi.com
  baseurl_source: declared
  description: Search curated Pinterest moodboards and inspect creator or verified merchant profiles.
  name: PinData API Creator Boards & Profiles API
  slug: pindataapi-com-creator-boards-profiles-api
- baseURL: https://api.pindataapi.com
  baseurl_source: declared
  description: Search Pinterest pins with aspect ratios, 5-swatch dominant hex palettes, save velocity, and shop-the-look outbound links.
  name: PinData API Pinterest Visual Pins & Palette API
  slug: pindataapi-com-pinterest-visual-pins-palette-api
- baseURL: https://api.pindataapi.com
  baseurl_source: declared
  description: Zero-cost gateway health and 7-day rolling SLA latency telemetry.
  name: PinData API System & Telemetry API
  slug: pindataapi-com-system-telemetry-api
- baseURL: https://api.pindataapi.com
  baseurl_source: declared
  description: The Visual Discovery API from PinData API, for visual discovery.
  name: PinData API Visual Discovery API
  slug: pindataapi-com-visual-discovery-api
artifact_total: 23
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pindataapi.com`
- group: agent
  href: https://artifacts.apis.io/pindataapi-com/agentic-access/pindataapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pindataapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pindataapi-com/rate-limits/pindataapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pindataapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pindataapi-com/plans/pindataapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pindataapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/rules/pindataapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pindataapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/json-ld/pindataapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pindataapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pindataapi-com/vocabulary/pindataapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pindataapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pindataapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/data-model/pindataapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pindataapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/conventions/pindataapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pindataapi-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/pindataapi-com/sandbox/pindataapi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pindataapi-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pindataapi-com/scopes/pindataapi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pindataapi-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/pindataapi-com/lifecycle/pindataapi-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pindataapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/lifecycle/pindataapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pindataapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/errors/pindataapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pindataapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pindataapi-com/conformance/pindataapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pindataapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pindataapi-com/llms/pindataapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pindataapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pindataapi-com/a2a/pindataapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pindataapi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/pindataapi-com/mcp/pindataapi-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pindataapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pindataapi-com/mcp/pindataapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pindataapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pindataapi-com/well-known/pindataapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pindataapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pindataapi-com/hosts/pindataapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pindataapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/pindataapi-com/integrations/pindataapi-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pindataapi-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pindataapi-com/vendors/pindataapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pindataapi-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pindataapi.com/status
- group: auth
  href: https://artifacts.apis.io/pindataapi-com/authentication/pindataapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pindataapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pindataapi-com/security/pindataapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pindataapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pindataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pindataapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pindataapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pindataapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://pindataapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pindataapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pindataapi.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pindataapi.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://pindataapi.com/privacy
created: '2026-12-23'
description: PinData API is an independent developer API that retrieves and normalizes public Pinterest data — pin search with 5-swatch dominant hex color palettes and shop-the-look merchant links, pin details, creator moodboards, creator and merchant profiles, board RSS feeds and topic pins — plus Airbnb-style boutique short-term stay listings, nightly rates, rental market benchmarks and destination autocomplete. It is served as a REST API at api.pindataapi.com and as a remote Streamable HTTP MCP server, paid with a credit-based API key (x-api-key / Bearer) or keyless per-call x402 micropayments in Base Mainnet USDC.
image: https://pindataapi.com/opengraph-image?4303c93b33967cc7
json_schemas:
- name: BoardsSearchResponse
  property_count: 5
  slug: pindataapi-com-boards-search-response
- name: PinsSearchResponse
  property_count: 6
  slug: pindataapi-com-pins-search-response
- name: StaysDestinationsResponse
  property_count: 5
  slug: pindataapi-com-stays-destinations-response
- name: StaysMarketResponse
  property_count: 5
  slug: pindataapi-com-stays-market-response
- name: StaysSearchResponse
  property_count: 5
  slug: pindataapi-com-stays-search-response
- name: UserProfileResponse
  property_count: 5
  slug: pindataapi-com-user-profile-response
jsonld:
- class_count: 12
  name: Pindataapi Com Context
  property_count: 65
  slug: pindataapi-com-context
layout: provider
mcp_servers:
- description: Provider-hosted remote Streamable HTTP MCP server exposing PinData Pinterest and boutique-stay endpoints as tools. tools/list answered anonymously (HTTP 200) on both advertised endpoints; tool calls a
  name: PinData API Remote MCP Server
  slug: pindata-api-remote-mcp-server
modified: '2026-12-23'
name: PinData API
nav: Providers
network: true
overview: 'PinData API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Airbnb Boutique Stays & Markets API, Creator Boards & Profiles API, Pinterest Visual Pins & Palette API, and 3 more. Tagged areas include Company, Pinterest, Visual Search, Color Palettes, and Short-Term Rental.


  The PinData API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PinData API''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, and 31 more developer resources.'
plans:
- name: PinData API Plans Pricing
  plan_count: 8
  slug: pindataapi-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 6
  name: PinData API Rate Limits
  slug: pindataapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PinData API API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 4
    warn: 4
  slug: pindataapi-com-rules
scopes:
- name: PinData API Scopes
  scope_count: 1
  slug: pindataapi-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 58.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.77
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 45.9
    discoverability: 91.7
    operational_transparency: 50.0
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
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PinData API Authentication
  slug: pindataapi-com-authentication
  summary_line: apiKey/http/oauth2/x402 · 4 schemes
- kind: domain-security
  name: PinData API Domain Security
  slug: pindataapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: boutique-stay-market-analysis
  slug: pindataapi-com-boutique-stay-market-analysis
  url: https://artifacts.apis.io/pindataapi-com/skills/pindataapi-com-boutique-stay-market-analysis.md
- name: pinterest-visual-trend-research
  slug: pindataapi-com-pinterest-visual-trend-research
  url: https://artifacts.apis.io/pindataapi-com/skills/pindataapi-com-pinterest-visual-trend-research.md
slug: pindataapi-com
tags:
- Company
- Pinterest
- Visual Search
- Color Palettes
- Short-Term Rental
- Travel Data
- MCP
- x402
- Web Data
website: https://pindataapi.com/
---
