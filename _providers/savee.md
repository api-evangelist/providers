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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.savee.com/v1
  baseurl_source: declared
  description: The Boards API from Savee — 3 operation(s) for boards.
  name: Savee Boards API
  phrasing_intents:
  - id: getV1Boards
    intent: List my boards
    question: What boards do I own or collaborate on?
  - id: getV1BoardsByBoardID
    intent: Get a board
    question: How do I look up a board by its short ID?
  - id: getV1BoardsByBoardIDSaves
    intent: List saves on a board
    question: Which saves are on a particular board?
  phrasing_ops: 3
  slug: savee-boards-api
- baseURL: https://api.savee.com/v1
  baseurl_source: declared
  description: 'The Saves API from Savee — 4 operation(s) for saves: the user''s own saves, the home feed, a board''s saves, and single-save lookup by id or short_id.'
  name: Savee Saves API
  phrasing_intents:
  - id: getV1Saves
    intent: List my saves
    question: What have I saved on Savee?
  - id: getV1SavesBySaveID
    intent: Get one save
    question: How do I look up a single save by its short ID?
  - id: getV1Feed
    intent: List my home feed
    question: Who is on my home feed, and what have they saved?
  - id: getV1BoardsByBoardIDSaves
    intent: List saves on a board
    question: What saves are on a board I follow?
  phrasing_ops: 4
  slug: savee-saves-api
- baseURL: https://api.savee.com/v1
  baseurl_source: declared
  description: The Search API from Savee — 1 operation(s) for search.
  name: Savee Search API
  phrasing_intents:
  - id: getV1Search
    intent: Search Savee's public library
    question: How do I search Savee's public library for a keyword?
  phrasing_ops: 1
  slug: savee-search-api
- baseURL: https://api.savee.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from Savee — 2 operation(s) for system.
  name: Savee System API
  phrasing_intents:
  - id: getV1Ping
    intent: Check the API is up
    question: Is the Savee API currently reachable?
  - id: getV1OpenapiJson
    intent: Get the API's OpenAPI spec
    question: Where is the machine-readable OpenAPI description of this API?
  phrasing_ops: 2
  slug: savee-system-api
- baseURL: https://api.savee.com/v1
  baseurl_source: declared
  description: The User API from Savee — 1 operation(s) for user.
  name: Savee User API
  phrasing_intents:
  - id: getV1Me
    intent: Get the authenticated user
    question: Who am I logged in as on Savee?
  phrasing_ops: 1
  slug: savee-user-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/savee/capabilities/savee-capability-edges.yml
  title: Savee Business Capability Map
  type: CapabilityMap
  url: capabilities/savee-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://inspire.savee.com/rss/
- group: auth
  href: https://artifacts.apis.io/savee/security/savee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/savee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/savee/security/savee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/savee/authentication/savee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/savee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/savee/scopes/savee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/savee-scopes.yml
- group: agent
  href: https://artifacts.apis.io/savee/llms/savee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savee-llms.txt
- group: company
  title: ''
  type: Website
  url: https://savee.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.savee.com
- group: agent
  href: https://artifacts.apis.io/savee/mcp/savee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/savee-mcp.yml
- group: build
  href: https://artifacts.apis.io/savee/mcp/savee-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/savee-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/savee/well-known/savee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/savee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/savee/well-known/savee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/savee-security.txt
- group: auth
  href: https://artifacts.apis.io/savee/security/savee-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/savee-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/savee/conformance/savee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savee-conformance.yml
- group: design
  href: https://artifacts.apis.io/savee/errors/savee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/savee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/savee/lifecycle/savee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/savee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/savee/conventions/savee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/savee-conventions.yml
- group: design
  href: https://artifacts.apis.io/savee/data-model/savee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/savee-data-model.yml
- group: agent
  href: https://artifacts.apis.io/savee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/savee/plans/savee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/savee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/savee/rate-limits/savee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/savee-rate-limits.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.savee.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.savee.com/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.savee.com/api/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://savee.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savee.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savee.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://savee.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saveeit
- group: operate
  title: ''
  type: Support
  url: https://savee.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://savee.com/join
- group: commercial
  href: https://artifacts.apis.io/savee/terms/savee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savee/privacy/savee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savee/eligibility/savee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/savee/ai-preferences/savee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/savee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/savee/data-license/savee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savee-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/saveeit/skills
created: '2026-08-26'
description: 'Savee is a curated visual-inspiration platform for designers. Its public surface is programmatic two ways: a read-only REST API — an OpenAPI 3.1 contract of 10 GET operations and 12 schemas served live from api.savee.com/v1/openapi.json, authenticated with a personal access token or OAuth 2.1 — and an official hosted MCP server at mcp.savee.com/mcp with twelve tools (eight read, four opt-in write) behind spec-conformant OAuth 2.1 with PKCE. Both require an active Savee subscription.'
finops:
- has_sources: true
  method: derived
  name: Savee Finops
  primary_unit: ''
  service_category: ''
  slug: savee-finops
  template: true
image: https://m.savee-cdn.com/img/default-og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.savee.com requiring OAuth.
  name: Savee MCP Server
  slug: savee-mcp-server
modified: '2026-10-06'
name: Savee
nav: Providers
network: true
overview: 'Savee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Boards API, Saves API, Search API, and 2 more. Tagged areas include Design, visual inspiration, Image, Creative, and Moodboards.


  The Savee catalog on APIs.io includes 1 Spectral governance ruleset.


  Savee''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 31 more developer resources.'
plans:
- name: Savee Plans Pricing
  plan_count: 4
  slug: savee-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 10
  name: Savee Rate Limits
  slug: savee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Savee API Rules
  rule_count: 74
  severity_counts:
    error: 66
    hint: 0
    info: 7
    warn: 1
  slug: savee-rules
scopes:
- name: Savee Scopes
  scope_count: 6
  slug: savee-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 61.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.44
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 65.3
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 64.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/savee/savee-2026-09-02T154444.png
security:
- kind: authentication
  name: Savee Authentication
  slug: savee-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Savee Domain Security
  slug: savee-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Savee Vulnerability Disclosure
  slug: savee-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: api
  slug: savee-api-skill
  url: https://artifacts.apis.io/savee/skills/savee-api-skill.md
slug: savee
tags:
- Design
- visual inspiration
- Image
- Creative
- Moodboards
- Artificial Intelligence
website: https://savee.com
---
