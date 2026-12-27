---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
  name: Dialo.cz Agentic Access
  operation_count: 7
  slug: dialo-cz-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no authentication) exposing read-only phone-number lookup tools for Claude, ChatGPT, Cursor and other MCP clients; tools return concise text plus
  name: Dialo.cz MCP Server
  slug: dialo-cz-mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers plain-text questions about Czech phone numbers or explicit skill calls mirroring the MCP tools, returning a tex
  name: Dialo.cz A2A Agent
  slug: dialo-cz-a2a-agent
- baseURL: https://dialo.cz/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.cz, for feed.
  name: Dialo.cz Feed API
  slug: dialo-cz-feed-api
- baseURL: https://dialo.cz/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.cz, for numbers.
  name: Dialo.cz Numbers API
  slug: dialo-cz-numbers-api
- baseURL: https://dialo.cz/api/v1
  baseurl_source: declared
  description: The places API from Dialo.cz, for places.
  name: Dialo.cz Places API
  slug: dialo-cz-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialo-cz/agentic-access/dialo-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-cz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-cz/rate-limits/dialo-cz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-cz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-cz/plans/dialo-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/rules/dialo-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/json-ld/dialo-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-cz/vocabulary/dialo-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-cz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/data-model/dialo-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-cz-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/conventions/dialo-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/lifecycle/dialo-cz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-cz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/errors/dialo-cz-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-cz-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/errors/dialo-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-cz/conformance/dialo-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-cz/llms/dialo-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-cz-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-cz/a2a/dialo-cz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-cz-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-cz/mcp/dialo-cz-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-cz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-cz/mcp/dialo-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-cz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-cz/well-known/dialo-cz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-cz-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-cz/well-known/dialo-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-cz/hosts/dialo-cz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-cz/vendors/dialo-cz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dialo-cz/security/dialo-cz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-cz/security/dialo-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.cz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.cz/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.cz/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.cz/developers/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.cz/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.cz/privacy
- group: auth
  title: ''
  type: Security
  url: https://dialo.cz/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.cz/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://dialo.cz/privacy
created: '2026-12-23'
description: 'Dialo.cz is a Czech "who called me?" (Kdo mi volal?) phone-number lookup service for +420 numbers: it shows a number''s type, original carrier and area, the business or organisation it belongs to when sources agree, user reviews and verdicts (safe, neutral, annoying, dangerous), and the numbers people are searching right now. The same data is open to programs and AI assistants read-only with no key and no sign-up, through a public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent.'
image: https://dialo.cz/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-cz-feed
- name: Number
  property_count: 10
  slug: dialo-cz-number
- name: PlacePage
  property_count: 7
  slug: dialo-cz-place-page
- name: Place
  property_count: 5
  slug: dialo-cz-place
- name: Reviews
  property_count: 4
  slug: dialo-cz-reviews
jsonld:
- class_count: 9
  name: Dialo Cz Context
  property_count: 40
  slug: dialo-cz-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.cz over streamable HTTP; 6 tools listed.
  name: Dialo.cz MCP Server
  slug: cz-dialo-dialo
modified: '2026-12-23'
name: Dialo.cz
nav: Providers
network: true
overview: 'Dialo.cz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Caller ID, Phone Number Lookup, Spam Detection, Reviews, and Telecommunications.


  The Dialo.cz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.cz''s developer surface includes documentation, API reference, and 30 more developer resources.'
plans:
- name: Dialo.cz Plans Pricing
  plan_count: 1
  slug: dialo-cz-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Dialo.cz Rate Limits
  slug: dialo-cz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.cz API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-cz-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 20.4
      score: 27.1
      weight: 0.15
    base: 43.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Dialo.cz Authentication
  slug: dialo-cz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialo.cz Domain Security
  slug: dialo-cz-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.cz Vulnerability Disclosure
  slug: dialo-cz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialo-cz-spot-a-calling-wave
  slug: dialo-cz-spot-a-calling-wave
  url: https://artifacts.apis.io/dialo-cz/skills/dialo-cz-spot-a-calling-wave.md
- name: dialo-cz-who-called-me
  slug: dialo-cz-who-called-me
  url: https://artifacts.apis.io/dialo-cz/skills/dialo-cz-who-called-me.md
slug: dialo-cz
tags:
- Caller ID
- Phone Number Lookup
- Spam Detection
- Reviews
- Telecommunications
- Czech Republic
- MCP
- A2A
- Open Data
website: https://dialo.cz/
---
