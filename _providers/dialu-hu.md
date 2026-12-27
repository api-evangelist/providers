---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dialu.hu Agentic Access
  operation_count: 7
  slug: dialu-hu-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only phone-number lookup tools for Claude, ChatGPT, Cursor and other MCP clients; the same data as th
  name: Dialu.hu MCP Server
  slug: dialu-hu-mcp-server
- description: 'Agent2Agent (A2A) JSON-RPC endpoint answering plain-text or skill-addressed phone-number lookup requests with one Message per request; no authentication, no streaming. Its Agent Card lists each skill '
  name: Dialu.hu A2A Agent
  slug: dialu-hu-a2a-agent
- baseURL: https://dialu.hu/api/v1
  baseurl_source: declared
  description: The feed API from Dialu.hu, for feed.
  name: Dialu.hu Feed API
  slug: dialu-hu-feed-api
- baseURL: https://dialu.hu/api/v1
  baseurl_source: declared
  description: The numbers API from Dialu.hu, for numbers.
  name: Dialu.hu Numbers API
  slug: dialu-hu-numbers-api
- baseURL: https://dialu.hu/api/v1
  baseurl_source: declared
  description: The places API from Dialu.hu, for places.
  name: Dialu.hu Places API
  slug: dialu-hu-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialu-hu/agentic-access/dialu-hu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialu-hu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialu-hu/rate-limits/dialu-hu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialu-hu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialu-hu/plans/dialu-hu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialu-hu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/rules/dialu-hu-rules.yml
  title: ''
  type: Spectral
  url: rules/dialu-hu-rules.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/json-ld/dialu-hu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialu-hu-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialu-hu/vocabulary/dialu-hu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialu-hu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialu-hu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/data-model/dialu-hu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialu-hu-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/conventions/dialu-hu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialu-hu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialu-hu/authentication/dialu-hu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialu-hu-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/lifecycle/dialu-hu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialu-hu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/errors/dialu-hu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialu-hu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/errors/dialu-hu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialu-hu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialu-hu/conformance/dialu-hu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialu-hu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialu-hu/llms/dialu-hu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialu-hu-llms.txt
- group: agent
  href: https://artifacts.apis.io/dialu-hu/llms/dialu-hu-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialu-hu-developers-llms.txt
- group: other
  href: https://artifacts.apis.io/dialu-hu/a2a/dialu-hu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialu-hu-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialu-hu/mcp/dialu-hu-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialu-hu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialu-hu/mcp/dialu-hu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialu-hu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialu-hu/well-known/dialu-hu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialu-hu-security.txt
- group: agent
  href: https://artifacts.apis.io/dialu-hu/well-known/dialu-hu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialu-hu-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialu-hu/hosts/dialu-hu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialu-hu-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialu-hu/vendors/dialu-hu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialu-hu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dialu-hu/security/dialu-hu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialu-hu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialu-hu/security/dialu-hu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialu-hu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialu.hu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialu.hu/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialu.hu/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialu.hu/developers/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialu.hu/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialu.hu/privacy
- group: auth
  title: ''
  type: Security
  url: https://dialu.hu/security
- group: other
  title: ''
  type: APICatalog
  url: https://dialu.hu/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialu.hu/privacy
created: '2026-12-23'
description: Dialu.hu is a Hungarian "who called me?" phone-number lookup site (Ki hívott? Telefonszám-kereső). For any Hungarian (+36) number it shows the number type, original carrier and area, the business or organisation it belongs to when sources agree, and reviews with verdicts (safe, neutral, annoying, dangerous) written by the people who received the calls. It publishes a read-only, keyless public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent, all sharing one per-IP allowance. It is part of a family of country sites (dialo.sk, dialo.cz, dialu.pl, callerrating.com and others).
image: https://dialu.hu/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialu-hu-feed
- name: Number
  property_count: 10
  slug: dialu-hu-number
- name: PlacePage
  property_count: 7
  slug: dialu-hu-place-page
- name: Place
  property_count: 5
  slug: dialu-hu-place
- name: Reviews
  property_count: 4
  slug: dialu-hu-reviews
jsonld:
- class_count: 9
  name: Dialu Hu Context
  property_count: 40
  slug: dialu-hu-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialu.hu; 6 tools listed.
  name: Dialu.hu MCP Server
  slug: dialu-hu-mcp-server
modified: '2026-12-23'
name: Dialu.hu
nav: Providers
network: true
overview: 'Dialu.hu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Dialu.hu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialu.hu''s developer surface includes authentication, documentation, API reference, and 31 more developer resources.'
plans:
- name: Dialu.hu Plans Pricing
  plan_count: 1
  slug: dialu-hu-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Dialu.hu Rate Limits
  slug: dialu-hu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialu.hu API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialu-hu-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 20.4
      score: 28.7
      weight: 0.15
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.9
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
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Dialu.hu Authentication
  slug: dialu-hu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialu.hu Domain Security
  slug: dialu-hu-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialu.hu Vulnerability Disclosure
  slug: dialu-hu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialu-hu-spot-call-waves
  slug: dialu-hu-spot-call-waves
  url: https://artifacts.apis.io/dialu-hu/skills/dialu-hu-spot-call-waves.md
- name: dialu-hu-who-called-me
  slug: dialu-hu-who-called-me
  url: https://artifacts.apis.io/dialu-hu/skills/dialu-hu-who-called-me.md
slug: dialu-hu
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- Hungary
- MCP
- A2A
website: https://dialu.hu/
---
