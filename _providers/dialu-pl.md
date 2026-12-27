---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  name: Dialu.pl Agentic Access
  operation_count: 7
  slug: dialu-pl-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only tools to look up a phone number, read its reviews, see the latest reviews and most searched numb
  name: Dialu.pl MCP Server
  slug: mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers phone-number lookups and feed questions from other AI agents, with one Message back per request.
  name: Dialu.pl A2A Agent
  slug: a2a-agent
- baseURL: https://dialu.pl/api/v1
  baseurl_source: declared
  description: The feed API from Dialu.pl, for feed.
  name: Dialu.pl Feed API
  slug: dialu-pl-feed-api
- baseURL: https://dialu.pl/api/v1
  baseurl_source: declared
  description: The numbers API from Dialu.pl, for numbers.
  name: Dialu.pl Numbers API
  slug: dialu-pl-numbers-api
- baseURL: https://dialu.pl/api/v1
  baseurl_source: declared
  description: The places API from Dialu.pl, for places.
  name: Dialu.pl Places API
  slug: dialu-pl-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/dialu-pl/agentic-access/dialu-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialu-pl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialu-pl/rate-limits/dialu-pl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialu-pl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialu-pl/plans/dialu-pl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialu-pl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/rules/dialu-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/dialu-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/json-ld/dialu-pl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialu-pl-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialu-pl/vocabulary/dialu-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialu-pl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialu-pl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/data-model/dialu-pl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialu-pl-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/conventions/dialu-pl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialu-pl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialu-pl/authentication/dialu-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialu-pl-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/lifecycle/dialu-pl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialu-pl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/errors/dialu-pl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialu-pl-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/errors/dialu-pl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialu-pl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialu-pl/conformance/dialu-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialu-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialu-pl/llms/dialu-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialu-pl-llms.txt
- group: other
  href: https://artifacts.apis.io/dialu-pl/a2a/dialu-pl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialu-pl-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialu-pl/mcp/dialu-pl-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialu-pl-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialu-pl/mcp/dialu-pl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialu-pl-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialu-pl/well-known/dialu-pl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialu-pl-security.txt
- group: agent
  href: https://artifacts.apis.io/dialu-pl/well-known/dialu-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialu-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialu-pl/hosts/dialu-pl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialu-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialu-pl/vendors/dialu-pl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialu-pl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dialu-pl/security/dialu-pl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialu-pl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialu-pl/security/dialu-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialu-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialu.pl/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialu.pl/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialu.pl/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialu.pl/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialu.pl/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialu.pl/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialu.pl/privacy
- group: auth
  title: ''
  type: Security
  url: https://dialu.pl/security
- group: auth
  title: ''
  type: SecurityTxt
  url: https://dialu.pl/.well-known/security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://dialu.pl/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialu.pl/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://dialu.pl/privacy
created: '2026-12-23'
description: 'Dialu.pl is a Polish "who called me?" (Kto dzwonił?) phone-number lookup: for any Polish (+48) number it shows the number type, original carrier and area, the business or organisation it belongs to when sources agree, and verdicts and reviews (safe, neutral, annoying, dangerous) from people who received the calls. The same data is open read-only to developers and AI agents with no key or sign-up, through a JSON public API described by OpenAPI 3.1, a remote MCP server and an A2A agent. It is part of a family of country sites (dialo.sk, dialo.cz, callerrating.com and others).'
image: https://dialu.pl/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialu-pl-feed
- name: Number
  property_count: 10
  slug: dialu-pl-number
- name: PlacePage
  property_count: 7
  slug: dialu-pl-place-page
- name: Place
  property_count: 5
  slug: dialu-pl-place
- name: Reviews
  property_count: 4
  slug: dialu-pl-reviews
jsonld:
- class_count: 9
  name: Dialu Pl Context
  property_count: 40
  slug: dialu-pl-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialu.pl over streamable HTTP; 6 tools listed.
  name: Dialu.pl MCP Server
  slug: dialu-pl-mcp-server
modified: '2026-12-23'
name: Dialu.pl
nav: Providers
network: true
overview: 'Dialu.pl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Dialu.pl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialu.pl''s developer surface includes authentication, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Dialu.pl Plans Pricing
  plan_count: 1
  slug: dialu-pl-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Dialu.pl Rate Limits
  slug: dialu-pl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialu.pl API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialu-pl-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    base: 49.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.48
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
    contract_quality: 71.9
    developer_ergonomics: 50.6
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
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Dialu.pl Authentication
  slug: dialu-pl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialu.pl Domain Security
  slug: dialu-pl-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialu.pl Vulnerability Disclosure
  slug: dialu-pl-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: browse-places
  slug: dialu-pl-browse-places
  url: https://artifacts.apis.io/dialu-pl/skills/dialu-pl-browse-places.md
- name: spam-wave-watch
  slug: dialu-pl-spam-wave-watch
  url: https://artifacts.apis.io/dialu-pl/skills/dialu-pl-spam-wave-watch.md
- name: who-called-me
  slug: dialu-pl-who-called-me
  url: https://artifacts.apis.io/dialu-pl/skills/dialu-pl-who-called-me.md
slug: dialu-pl
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- Poland
- MCP
- A2A
website: https://dialu.pl/
---
