---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  name: Dialo.be Agentic Access
  operation_count: 7
  slug: dialo-be-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server with read-only Belgian phone-number lookup tools (look up a number, its reviews, latest reviews, most searched numbers, areas and carriers). No sign-in.
  name: Dialo.be MCP Server
  slug: dialo-be-mcp-server
- description: Agent2Agent (A2A) JSON-RPC endpoint that answers plain-text Belgian phone-number questions or skill calls for number lookups, reviews and trending numbers. No sign-in.
  name: Dialo.be A2A Agent
  slug: dialo-be-a2a-agent
- baseURL: https://fr.dialo.be/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.be, for feed.
  name: Dialo.be Feed API
  slug: dialo-be-feed-api
- baseURL: https://fr.dialo.be/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.be, for numbers.
  name: Dialo.be Numbers API
  slug: dialo-be-numbers-api
- baseURL: https://fr.dialo.be/api/v1
  baseurl_source: declared
  description: The places API from Dialo.be, for places.
  name: Dialo.be Places API
  slug: dialo-be-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/dialo-be/agentic-access/dialo-be-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-be-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-be/rate-limits/dialo-be-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-be-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/rules/dialo-be-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-be-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/json-ld/dialo-be-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-be-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-be/vocabulary/dialo-be-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-be-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-be/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/data-model/dialo-be-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-be-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/conventions/dialo-be-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-be-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialo-be/authentication/dialo-be-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialo-be-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/lifecycle/dialo-be-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-be-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/errors/dialo-be-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-be-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/errors/dialo-be-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-be-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-be/conformance/dialo-be-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-be-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-be/llms/dialo-be-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-be-llms.txt
- group: agent
  href: https://artifacts.apis.io/dialo-be/llms/dialo-be-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-be-developers-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-be/a2a/dialo-be-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-be-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-be/mcp/dialo-be-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-be-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-be/mcp/dialo-be-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-be-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-be/well-known/dialo-be-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-be-security.txt
- group: auth
  href: https://artifacts.apis.io/dialo-be/well-known/dialo-be-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-be-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/dialo-be/well-known/dialo-be-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-be-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-be/well-known/dialo-be-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-be-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-be/hosts/dialo-be-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-be-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-be/vendors/dialo-be-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-be-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dialo-be/security/dialo-be-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-be-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-be/security/dialo-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.be/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fr.dialo.be/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fr.dialo.be/developers
- group: docs
  title: Developer docs (Nederlands)
  type: Documentation
  url: https://nl.dialo.be/developers
- group: docs
  title: ''
  type: APIReference
  url: https://fr.dialo.be/developers/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fr.dialo.be/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fr.dialo.be/privacy
- group: auth
  title: ''
  type: Security
  url: https://fr.dialo.be/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fr.dialo.be/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://fr.dialo.be/privacy
created: '2026-12-23'
description: Dialo.be is a "who called me?" phone-number lookup for Belgian (+32) numbers, published as a French-language edition at fr.dialo.be and a Dutch-language edition at nl.dialo.be (dialo.be redirects there). For any Belgian number it returns the number type, original carrier and area, the business it belongs to when sources agree on one, and reviews with verdicts (safe, neutral, annoying, dangerous) from the people who got the calls. The same data is open to programs and AI assistants through a free, keyless, read-only REST API described by OpenAPI 3.1, a remote MCP server and an A2A agent. It belongs to the CallerRating family of local caller-reputation sites.
image: https://fr.dialo.be/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-be-feed
- name: Number
  property_count: 10
  slug: dialo-be-number
- name: PlacePage
  property_count: 7
  slug: dialo-be-place-page
- name: Place
  property_count: 5
  slug: dialo-be-place
- name: Reviews
  property_count: 4
  slug: dialo-be-reviews
jsonld:
- class_count: 9
  name: Dialo Be Context
  property_count: 40
  slug: dialo-be-context
layout: provider
mcp_servers:
- description: Remote MCP server at fr.dialo.be; 6 tools listed.
  name: Dialo.be MCP Server
  slug: dialo-be-mcp-server
modified: '2026-12-23'
name: Dialo.be
nav: Providers
network: true
overview: 'Dialo.be publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Dialo.be catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.be''s developer surface includes authentication, documentation, API reference, and 33 more developer resources.'
plans:
- name: Dialo.be Plans Pricing
  plan_count: 0
  slug: dialo-be-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Dialo.be Rate Limits
  slug: dialo-be-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.be API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-be-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    base: 42.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 39.0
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
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Dialo.be Authentication
  slug: dialo-be-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialo.be Domain Security
  slug: dialo-be-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.be Vulnerability Disclosure
  slug: dialo-be-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: browse-area-or-carrier
  slug: dialo-be-browse-area-or-carrier
  url: https://artifacts.apis.io/dialo-be/skills/dialo-be-browse-area-or-carrier.md
- name: spot-scam-wave
  slug: dialo-be-spot-scam-wave
  url: https://artifacts.apis.io/dialo-be/skills/dialo-be-spot-scam-wave.md
- name: who-called-me
  slug: dialo-be-who-called-me
  url: https://artifacts.apis.io/dialo-be/skills/dialo-be-who-called-me.md
slug: dialo-be
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- Belgium
- MCP
- A2A
- Open Data
website: https://dialo.be/
---
