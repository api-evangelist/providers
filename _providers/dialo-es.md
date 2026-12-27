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
  name: Dialo.es Agentic Access
  operation_count: 7
  slug: dialo-es-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only tools to look up a Spanish phone number, read its reviews, see the latest reviews and most searc
  name: Dialo.es MCP Server
  slug: dialo-es-mcp-server
- description: 'Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers plain-text questions about Spanish phone numbers or skill calls mirroring the MCP tools, returning a text part '
  name: Dialo.es A2A Agent
  slug: dialo-es-a2a-agent
- baseURL: https://dialo.es/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.es, for feed.
  name: Dialo.es Feed API
  slug: dialo-es-feed-api
- baseURL: https://dialo.es/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.es, for numbers.
  name: Dialo.es Numbers API
  slug: dialo-es-numbers-api
- baseURL: https://dialo.es/api/v1
  baseurl_source: declared
  description: The places API from Dialo.es, for places.
  name: Dialo.es Places API
  slug: dialo-es-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialo-es/agentic-access/dialo-es-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-es-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-es/rate-limits/dialo-es-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-es-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-es/plans/dialo-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/rules/dialo-es-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-es-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/json-ld/dialo-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-es/vocabulary/dialo-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-es-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-es/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/data-model/dialo-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-es-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/conventions/dialo-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-es-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialo-es/authentication/dialo-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialo-es-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/lifecycle/dialo-es-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-es-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/errors/dialo-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-es/conformance/dialo-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-es-conformance.yml
- group: other
  href: https://artifacts.apis.io/dialo-es/overlays/dialo-es-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialo-es-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dialo-es/llms/dialo-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-es-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-es/a2a/dialo-es-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-es-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-es/mcp/dialo-es-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-es-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-es/mcp/dialo-es-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-es-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-es/well-known/dialo-es-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-es-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-es/well-known/dialo-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-es/hosts/dialo-es-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-es/vendors/dialo-es-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-es-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.es/
- group: auth
  href: https://artifacts.apis.io/dialo-es/security/dialo-es-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-es/security/dialo-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-es-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.es/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.es/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.es/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialo.es/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.es/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.es/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://dialo.es/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.es/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://dialo.es/privacy
created: '2026-12-23'
description: 'Dialo.es is a Spanish "who called me?" phone-number lookup service: for Spanish (+34) numbers it shows the number type, original carrier and area, the business a number belongs to, and reviews with verdicts (safe, neutral, annoying, dangerous) from people who received the calls. It is one of a family of country sites (dialo.cz, dialo.sk, dialo.pt, callerrating.com and others) and opens the same data to programs and AI agents through a read-only public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent, all without a key or sign-up.'
image: https://dialo.es/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-es-feed
- name: Number
  property_count: 10
  slug: dialo-es-number
- name: PlacePage
  property_count: 7
  slug: dialo-es-place-page
- name: Place
  property_count: 5
  slug: dialo-es-place
- name: Reviews
  property_count: 4
  slug: dialo-es-reviews
jsonld:
- class_count: 9
  name: Dialo Es Context
  property_count: 40
  slug: dialo-es-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.es; 6 tools listed.
  name: Dialo.es MCP Server
  slug: dialo-es-mcp-server
modified: '2026-12-23'
name: Dialo.es
nav: Providers
network: true
overview: 'Dialo.es publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Calls, and Reviews.


  The Dialo.es catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.es'' developer surface includes authentication, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Dialo.es Plans Pricing
  plan_count: 1
  slug: dialo-es-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Dialo.es Rate Limits
  slug: dialo-es-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.es API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-es-rules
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
  name: Dialo.es Authentication
  slug: dialo-es-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialo.es Domain Security
  slug: dialo-es-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.es Vulnerability Disclosure
  slug: dialo-es-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialo-es-spam-wave-watch
  slug: dialo-es-spam-wave-watch
  url: https://artifacts.apis.io/dialo-es/skills/dialo-es-spam-wave-watch.md
- name: dialo-es-who-called-me
  slug: dialo-es-who-called-me
  url: https://artifacts.apis.io/dialo-es/skills/dialo-es-who-called-me.md
slug: dialo-es
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Calls
- Reviews
- Telecommunications
- Spain
- MCP
- A2A
website: https://dialo.es/
---
