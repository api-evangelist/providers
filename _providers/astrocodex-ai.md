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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.astrocodex.ai
  baseurl_source: declared
  description: REST API giving an application programmatic access to a user's saved natal charts, technique results, transits and synastry -- the same routes the AstroCodex web and mobile apps use. Authenticated wit
  name: AstroCodex Account API
  slug: account-api
- description: Remote streamable-HTTP MCP server that lets an MCP-aware assistant list, read, create and update a user's saved AstroCodex charts and run techniques, transits and synastry on them. Published in the of
  name: 'AstroCodex: My Charts (Account MCP)'
  slug: account-mcp
- baseURL: https://engine.astrocodex.ai
  baseurl_source: declared
  description: REST catalogue of Vedic, Western, Hellenistic and other astrology calculators on Swiss Ephemeris, each called by dotted name through POST /v1/calc/{name}, with discovery at GET /v1/calc and per-calcul
  name: AstroCodex Engine API
  slug: engine-api
- description: Remote streamable-HTTP MCP server exposing the Engine calculators as tools discovered via paginated tools/list and invoked with tools/call. Published in the official MCP registry as ai.astrocodex/engi
  name: AstroCodex Astrology Engine (Engine MCP)
  slug: engine-mcp
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/astrocodex-ai/rate-limits/astrocodex-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astrocodex-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astrocodex-ai/plans/astrocodex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astrocodex-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/rules/astrocodex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/astrocodex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/json-ld/astrocodex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/astrocodex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/vocabulary/astrocodex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/astrocodex-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/astrocodex-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/data-model/astrocodex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astrocodex-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/conventions/astrocodex-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astrocodex-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://astrocodex.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/astrocodex-ai/authentication/astrocodex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astrocodex-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astrocodex-ai/scopes/astrocodex-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/astrocodex-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/errors/astrocodex-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/astrocodex-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/astrocodex-ai/conformance/astrocodex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astrocodex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/astrocodex-ai/llms/astrocodex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astrocodex-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/astrocodex-ai/mcp/astrocodex-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/astrocodex-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/astrocodex-ai/mcp/astrocodex-ai-engine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/astrocodex-ai-engine-mcp.yml
- group: auth
  href: https://artifacts.apis.io/astrocodex-ai/well-known/astrocodex-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/astrocodex-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/astrocodex-ai/well-known/astrocodex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astrocodex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/astrocodex-ai/hosts/astrocodex-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/astrocodex-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/astrocodex-ai/integrations/astrocodex-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/astrocodex-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/astrocodex-ai/vendors/astrocodex-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/astrocodex-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://astrocodex.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://astrocodex.ai/api-guide
- group: docs
  title: ''
  type: Documentation
  url: https://astrocodex.ai/api-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://astrocodex.ai/api-guide/connect-claude
- group: company
  title: ''
  type: Blog
  url: https://astrocodex.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://astrocodex.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://astrocodex.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://astrocodex.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astrocodex.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astrocodex.ai/privacy
- group: auth
  href: https://artifacts.apis.io/astrocodex-ai/security/astrocodex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astrocodex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astrocodex-ai/security/astrocodex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrocodex-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://astrocodex.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://astrocodex.ai/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://astrocodex.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'AstroCodex (astrocodex.ai, operated by KDMT, LLC) is an AI astrology platform that computes Vedic (sidereal) and Western (tropical) birth charts on a Swiss Ephemeris service and layers AI-written interpretation, an AI astrologer chat, moon and retrograde calendars, transits and synastry on top. For developers it publishes two surfaces over REST and MCP: the Account API / Account MCP ("AstroCodex: My Charts") for a user''s saved charts, techniques, transits and synastry, authenticated with an Account API key or OAuth, and the Engine API / Engine MCP, a catalogue of standalone astrology calculators called by name, authenticated with an Engine API key or OAuth scopes rest / rest_mcp.'
image: https://astrocodex.ai/icons/logo-spiral.svg
json_schemas:
- name: GetV1CalcNameMetaResponse
  property_count: 1
  slug: astrocodex-ai-get-v1-calc-name-meta-response
- name: GetV1CalcResponse
  property_count: 2
  slug: astrocodex-ai-get-v1-calc-response
- name: PostApiNatalChartsRequest
  property_count: 8
  slug: astrocodex-ai-post-api-natal-charts-request
- name: PostV1CalcNameRequest
  property_count: 1
  slug: astrocodex-ai-post-v1-calc-name-request
- name: PostV1CalcNameResponse
  property_count: 1
  slug: astrocodex-ai-post-v1-calc-name-response
jsonld:
- class_count: 5
  name: Astrocodex Ai Context
  property_count: 12
  slug: astrocodex-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at engine.astrocodex.ai over streamable HTTP requiring an API key.
  name: AstroCodex Astrology Engine (Engine MCP)
  slug: ai-astrocodex-engine
- description: Remote MCP server at api.astrocodex.ai over streamable HTTP requiring OAuth; 11 tools listed.
  name: 'AstroCodex: My Charts (Account MCP)'
  slug: ai-astrocodex-charts
modified: '2026-12-24'
name: AstroCodex
nav: Providers
network: true
overview: 'AstroCodex is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Account API, Engine API, and 2 more. Tagged areas include Astrology, Artificial Intelligence, MCP, Calculators, and Ephemeris.


  The AstroCodex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AstroCodex''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: AstroCodex Plans Pricing
  plan_count: 4
  slug: astrocodex-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: AstroCodex Rate Limits
  slug: astrocodex-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: AstroCodex API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: astrocodex-ai-rules
scopes:
- name: AstroCodex Scopes
  scope_count: 3
  slug: astrocodex-ai-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.53
      facet: regulatory
      mean: 15.1
      score: 45.3
      weight: 0.15
    base: 46.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.3
    developer_ergonomics: 45.9
    discoverability: 90.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AstroCodex Authentication
  slug: astrocodex-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AstroCodex Domain Security
  slug: astrocodex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AstroCodex Vulnerability Disclosure
  slug: astrocodex-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: astrocodex-ai-chart-synastry
  slug: astrocodex-ai-chart-synastry
  url: https://artifacts.apis.io/astrocodex-ai/skills/astrocodex-ai-chart-synastry.md
- name: astrocodex-ai-manage-natal-charts
  slug: astrocodex-ai-manage-natal-charts
  url: https://artifacts.apis.io/astrocodex-ai/skills/astrocodex-ai-manage-natal-charts.md
- name: astrocodex-ai-run-engine-calculator
  slug: astrocodex-ai-run-engine-calculator
  url: https://artifacts.apis.io/astrocodex-ai/skills/astrocodex-ai-run-engine-calculator.md
slug: astrocodex-ai
tags:
- Astrology
- Artificial Intelligence
- MCP
- Calculators
- Ephemeris
- Horoscopes
- Vedic Astrology
- Western Astrology
website: https://astrocodex.ai/
---
