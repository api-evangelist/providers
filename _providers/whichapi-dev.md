---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: whichapi Agentic Access
  operation_count: 9
  slug: whichapi-dev-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, stateless, no auth) exposing find_services to discover APIs, paid endpoints or free tools for a task, and request_service to report a service that is missing. Liste
  name: whichapi MCP Server
  slug: whichapi-mcp
- description: Agent2Agent JSON-RPC endpoint (message/send) that takes a need as text and returns matching services; described by the agent card at /.well-known/agent-card.json.
  name: whichapi A2A Agent
  slug: whichapi-a2a
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Business Days API from whichapi, for business days.
  name: whichapi Business Days API
  slug: whichapi-dev-business-days-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Email API from whichapi, for email.
  name: whichapi Email API
  slug: whichapi-dev-email-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Fx API from whichapi, for fx.
  name: whichapi Fx API
  slug: whichapi-dev-fx-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Holidays API from whichapi, for holidays.
  name: whichapi Holidays API
  slug: whichapi-dev-holidays-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Request API from whichapi, for request.
  name: whichapi Request API
  slug: whichapi-dev-request-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Sanctions API from whichapi, for sanctions.
  name: whichapi Sanctions API
  slug: whichapi-dev-sanctions-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Search API from whichapi, for search.
  name: whichapi Search API
  slug: whichapi-dev-search-api
- baseURL: https://whichapi.dev
  baseurl_source: declared
  description: The Time API from whichapi, for time.
  name: whichapi Time API
  slug: whichapi-dev-time-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/whichapi-dev/agentic-access/whichapi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whichapi-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/whichapi-dev/rate-limits/whichapi-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whichapi-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whichapi-dev/plans/whichapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whichapi-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whichapi-dev/rules/whichapi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/whichapi-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/whichapi-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whichapi-dev/conventions/whichapi-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whichapi-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/whichapi-dev/errors/whichapi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whichapi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whichapi-dev/conformance/whichapi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whichapi-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whichapi-dev/llms/whichapi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whichapi-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/whichapi-dev/mcp/whichapi-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/whichapi-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/whichapi-dev/well-known/whichapi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whichapi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/whichapi-dev/hosts/whichapi-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/whichapi-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/whichapi-dev/packages/whichapi-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/whichapi-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/whichapi-dev/packages/whichapi-dev-packages.yml
  title: ''
  type: Packages
  url: packages/whichapi-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/whichapi-dev/security/whichapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whichapi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whichapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://whichapi.dev/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://whichapi.dev/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whichapi.dev/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/M4v3r1k81/whichapi
- group: operate
  title: ''
  type: Support
  url: https://github.com/M4v3r1k81/whichapi/issues
- group: commercial
  title: ''
  type: Pricing
  url: https://whichapi.dev/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://whichapi.dev/privacy
created: '2026-12-24'
description: 'whichapi (whichapi.dev) is a search engine for AI agents: describe a task in plain words and it returns the APIs, pay-per-call endpoints (x402, MPP) and free MCP servers or agent skills that can do it, with the price per call and how many distinct buyers each paid service had in the last 30 days, drawn from public catalogs such as the Coinbase x402 Bazaar, the MPP directory and MCP and skill registries. It is reachable as a free HTTP API, a paid x402 search, a remote MCP server and an A2A agent, and also sells small pay-per-call utility endpoints (exchange rates, holidays, business days, local time, email validation, wallet sanctions screening).'
image: https://whichapi.dev/logo.png
layout: provider
mcp_servers:
- description: ''
  name: MCP endpoint (provider-hosted)
  slug: mcp-endpoint-provider-hosted
modified: '2026-12-24'
name: whichapi
nav: Providers
network: true
overview: 'whichapi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Business Days API, Email API, Fx API, and 7 more. Tagged areas include Search, AI Agents, Pay-per-call, MCP, and API Discovery.


  The whichapi catalog on APIs.io includes 1 Spectral governance ruleset.


  whichapi''s developer surface includes documentation, API reference, support, pricing, and 19 more developer resources.'
plans:
- name: whichapi Plans Pricing
  plan_count: 8
  slug: whichapi-dev-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: whichapi Rate Limits
  slug: whichapi-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: whichapi API Rules
  rule_count: 34
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 1
  slug: whichapi-dev-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 52.2
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 23.8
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
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: whichapi Domain Security
  slug: whichapi-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: whichapi-dev-find-and-request-service
  slug: whichapi-dev-find-and-request-service
  url: https://artifacts.apis.io/whichapi-dev/skills/whichapi-dev-find-and-request-service.md
slug: whichapi-dev
tags:
- Search
- AI Agents
- Pay-per-call
- MCP
- API Discovery
- x402
- A2A
website: https://whichapi.dev/
---
