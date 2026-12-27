---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Casatoo Agentic Access
  operation_count: 19
  slug: casatoo-pt-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.casatoo.pt
  baseurl_source: declared
  description: Authenticated principal identity.
  name: Casatoo Account API
  slug: casatoo-pt-account-api
- baseURL: https://api.casatoo.pt
  baseurl_source: declared
  description: Principal-owned listing likes.
  name: Casatoo Likes API
  slug: casatoo-pt-likes-api
- baseURL: https://api.casatoo.pt
  baseurl_source: declared
  description: Bounded public property data.
  name: Casatoo Listings API
  slug: casatoo-pt-listings-api
- baseURL: https://api.casatoo.pt
  baseurl_source: declared
  description: Canonical location discovery.
  name: Casatoo Locations API
  slug: casatoo-pt-locations-api
- baseURL: https://api.casatoo.pt
  baseurl_source: declared
  description: The Saved searches API from Casatoo — 2 operation(s) for saved searches.
  name: Casatoo Saved searches API
  slug: casatoo-pt-saved-searches-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/casatoo-pt/capabilities/casatoo-pt-capability-edges.yml
  title: Casatoo Business Capability Map
  type: CapabilityMap
  url: capabilities/casatoo-pt-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.casatoo.pt/mcp
- group: agent
  href: https://artifacts.apis.io/casatoo-pt/agentic-access/casatoo-pt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/casatoo-pt-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/casatoo-pt/rate-limits/casatoo-pt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/casatoo-pt-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/rules/casatoo-pt-rules.yml
  title: ''
  type: Spectral
  url: rules/casatoo-pt-rules.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/json-ld/casatoo-pt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/casatoo-pt-context.jsonld
- group: design
  href: https://artifacts.apis.io/casatoo-pt/vocabulary/casatoo-pt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/casatoo-pt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/casatoo-pt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/data-model/casatoo-pt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/casatoo-pt-data-model.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/conventions/casatoo-pt-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/casatoo-pt-conventions.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/conventions/casatoo-pt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/casatoo-pt-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.casatoo.pt/health
- group: design
  href: https://artifacts.apis.io/casatoo-pt/lifecycle/casatoo-pt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/casatoo-pt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/errors/casatoo-pt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/casatoo-pt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/casatoo-pt/conformance/casatoo-pt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/casatoo-pt-conformance.yml
- group: other
  href: https://artifacts.apis.io/casatoo-pt/overlays/casatoo-pt-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/casatoo-pt-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/casatoo-pt/llms/casatoo-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casatoo-pt-llms.txt
- group: build
  href: https://artifacts.apis.io/casatoo-pt/mcp/casatoo-pt-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/casatoo-pt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/casatoo-pt/well-known/casatoo-pt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/casatoo-pt-well-known.yml
- group: other
  href: https://artifacts.apis.io/casatoo-pt/hosts/casatoo-pt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casatoo-pt-hosts.yml
- group: other
  href: https://artifacts.apis.io/casatoo-pt/vendors/casatoo-pt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casatoo-pt-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://casatoo.pt/developers/agents#webmcp
- group: auth
  href: https://artifacts.apis.io/casatoo-pt/scopes/casatoo-pt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/casatoo-pt-scopes.yml
- group: auth
  href: https://artifacts.apis.io/casatoo-pt/authentication/casatoo-pt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/casatoo-pt-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://casatoo.pt/
- group: auth
  href: https://artifacts.apis.io/casatoo-pt/security/casatoo-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casatoo-pt-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://casatoo.pt/developers/agents
- group: docs
  title: ''
  type: Documentation
  url: https://casatoo.pt/developers/agents
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://casatoo.pt/en/mcp
- group: company
  title: ''
  type: Blog
  url: https://casatoo.pt/en/blog
- group: start
  title: ''
  type: Login
  url: https://casatoo.pt/auth/signin
- group: start
  title: ''
  type: SignUp
  url: https://casatoo.pt/auth/signup?ui_locales=pt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casatoo.pt/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casatoo.pt/en/privacy
- group: commercial
  href: https://artifacts.apis.io/casatoo-pt/terms/casatoo-pt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casatoo-pt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casatoo-pt/privacy/casatoo-pt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casatoo-pt-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/casatoo-pt/ai-preferences/casatoo-pt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/casatoo-pt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/casatoo-pt/data-license/casatoo-pt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/casatoo-pt-data-license.yml
created: '2026-11-03'
description: Casatoo (casatoo.pt) is a Portuguese property-search platform for home buyers in Portugal. It aggregates listings from major portals and local agencies into one inventory, lets buyers compare the same home across sites, track price history and price drops, see a Casatoo price estimate, and run a mortgage simulator. It publishes an agent integration guide with public anonymous read access, OAuth-delegated access to a user's likes and saved searches, a hosted MCP server, WebMCP browser tools, llms.txt and an agent OpenAPI.
image: https://casatoo.pt/logo/casatoo-big.svg
json_schemas:
- name: ListingOut
  property_count: 34
  slug: casatoo-pt-listing-out
- name: LocationOptionOut
  property_count: 7
  slug: casatoo-pt-location-option-out
- name: PublicSearchRequest
  property_count: 14
  slug: casatoo-pt-public-search-request
- name: PublicSearchResponse
  property_count: 5
  slug: casatoo-pt-public-search-response
- name: SearchIn
  property_count: 12
  slug: casatoo-pt-search-in
- name: SearchOut
  property_count: 15
  slug: casatoo-pt-search-out
jsonld:
- class_count: 44
  name: Casatoo Pt Context
  property_count: 137
  slug: casatoo-pt-context
layout: provider
mcp_servers:
- description: ''
  name: Casatoo MCP Server
  slug: mcp
modified: '2026-11-03'
name: Casatoo
nav: Providers
network: true
overview: 'Casatoo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Likes API, Listings API, and 2 more. Tagged areas include Company, Real Estate, Property Search, Portugal, and Price Tracking.


  The Casatoo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Casatoo''s developer surface includes getting-started guide, authentication, documentation, engineering blog, signup flow, and 33 more developer resources.'
plans:
- name: Casatoo Plans Pricing
  plan_count: 0
  slug: casatoo-pt-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Casatoo Rate Limits
  slug: casatoo-pt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Casatoo API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: casatoo-pt-rules
scopes:
- name: Casatoo Scopes
  scope_count: 8
  slug: casatoo-pt-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.48
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 78.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Casatoo Authentication
  slug: casatoo-pt-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Casatoo Domain Security
  slug: casatoo-pt-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: casatoo-manage-likes
  slug: casatoo-pt-manage-likes
  url: https://artifacts.apis.io/casatoo-pt/skills/casatoo-pt-manage-likes.md
- name: casatoo-manage-saved-searches
  slug: casatoo-pt-manage-saved-searches
  url: https://artifacts.apis.io/casatoo-pt/skills/casatoo-pt-manage-saved-searches.md
- name: casatoo-search-homes
  slug: casatoo-pt-search-homes
  url: https://artifacts.apis.io/casatoo-pt/skills/casatoo-pt-search-homes.md
slug: casatoo-pt
tags:
- Company
- Real Estate
- Property Search
- Portugal
- Price Tracking
- Mortgage
- MCP
- AI Agents
website: https://casatoo.pt/
---
