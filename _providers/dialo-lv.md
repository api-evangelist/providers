---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  name: Dialo.lv Agentic Access
  operation_count: 7
  slug: dialo-lv-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only phone-number lookup tools: look up a number, get its reviews, latest reviews, most searched numb'
  name: Dialo.lv MCP Server
  slug: dialo-lv-mcp-server
- description: Agent2Agent (A2A 1.0 and 0.3, JSON-RPC binding) endpoint answering plain-text or skill-addressed phone-number lookup requests, with no authentication, streaming or tasks; every message gets one Messag
  name: Dialo.lv A2A Agent
  slug: dialo-lv-a2a-agent
- baseURL: https://dialo.lv/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.lv, for feed.
  name: Dialo.lv Feed API
  slug: dialo-lv-feed-api
- baseURL: https://dialo.lv/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.lv, for numbers.
  name: Dialo.lv Numbers API
  slug: dialo-lv-numbers-api
- baseURL: https://dialo.lv/api/v1
  baseurl_source: declared
  description: The places API from Dialo.lv, for places.
  name: Dialo.lv Places API
  slug: dialo-lv-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialo-lv/agentic-access/dialo-lv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-lv-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-lv/rate-limits/dialo-lv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-lv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-lv/plans/dialo-lv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-lv-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/rules/dialo-lv-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-lv-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/json-ld/dialo-lv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-lv-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-lv/vocabulary/dialo-lv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-lv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-lv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/data-model/dialo-lv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-lv-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/conventions/dialo-lv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-lv-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lv/authentication/dialo-lv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialo-lv-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/lifecycle/dialo-lv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-lv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/errors/dialo-lv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-lv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-lv/conformance/dialo-lv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-lv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-lv/llms/dialo-lv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-lv-llms.txt
- group: agent
  href: https://artifacts.apis.io/dialo-lv/llms/dialo-lv-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-lv-developers-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-lv/a2a/dialo-lv-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-lv-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-lv/mcp/dialo-lv-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-lv-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-lv/mcp/dialo-lv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-lv-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lv/well-known/dialo-lv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-lv-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-lv/well-known/dialo-lv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-lv-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-lv/hosts/dialo-lv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-lv-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-lv/vendors/dialo-lv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-lv-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://dialo.lv/security
- group: auth
  href: https://artifacts.apis.io/dialo-lv/security/dialo-lv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-lv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lv/security/dialo-lv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-lv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.lv/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.lv/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.lv/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.lv/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialo.lv/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.lv/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.lv/privacy
- group: other
  title: ''
  type: APICatalog
  url: https://dialo.lv/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.lv/privacy
created: '2026-12-23'
description: Dialo.lv is a Latvian "who called me?" phone-number lookup service. For any Latvian (+371) number it shows the number's type, original carrier and area, the business or organisation it belongs to when sources agree, and reviews with verdicts (safe, neutral, annoying, dangerous) from people who received the calls; private persons are never named and numbers can be removed on request. The same data is open read-only, with no key and no sign-up, through a public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent. Dialo.lv is part of a family of country sites (dialo.sk, dialo.cz, dialo.lt, dialu.pl and others) plus the international CallerRating.com.
image: https://dialo.lv/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-lv-feed
- name: Number
  property_count: 10
  slug: dialo-lv-number
- name: PlacePage
  property_count: 7
  slug: dialo-lv-place-page
- name: Place
  property_count: 5
  slug: dialo-lv-place
- name: Reviews
  property_count: 4
  slug: dialo-lv-reviews
jsonld:
- class_count: 9
  name: Dialo Lv Context
  property_count: 40
  slug: dialo-lv-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.lv over streamable HTTP; 6 tools listed.
  name: Dialo.lv MCP Server
  slug: lv-dialo-dialo
modified: '2026-12-23'
name: Dialo.lv
nav: Providers
network: true
overview: 'Dialo.lv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Dialo.lv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.lv''s developer surface includes authentication, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Dialo.lv Plans Pricing
  plan_count: 1
  slug: dialo-lv-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Dialo.lv Rate Limits
  slug: dialo-lv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.lv API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-lv-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 20.4
      score: 28.7
      weight: 0.15
    base: 50.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.23
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 38.1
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
  name: Dialo.lv Authentication
  slug: dialo-lv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialo.lv Domain Security
  slug: dialo-lv-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.lv Vulnerability Disclosure
  slug: dialo-lv-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialo-lv-scam-wave-watch
  slug: dialo-lv-scam-wave-watch
  url: https://artifacts.apis.io/dialo-lv/skills/dialo-lv-scam-wave-watch.md
- name: dialo-lv-who-called-me
  slug: dialo-lv-who-called-me
  url: https://artifacts.apis.io/dialo-lv/skills/dialo-lv-who-called-me.md
slug: dialo-lv
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Latvia
- Telecommunications
- MCP
- A2A
website: https://dialo.lv/
---
