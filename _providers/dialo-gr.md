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
  name: Dialo.gr Agentic Access
  operation_count: 7
  slug: dialo-gr-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only tools to look up Greek phone numbers, read their reviews, watch the latest reviews and most sear
  name: Dialo.gr MCP Server
  slug: dialo-gr-mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers plain-text or skill-addressed questions about Greek phone numbers with a text part and the API JSON.
  name: Dialo.gr A2A Agent
  slug: dialo-gr-a2a-agent
- baseURL: https://dialo.gr/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.gr, for feed.
  name: Dialo.gr Feed API
  slug: dialo-gr-feed-api
- baseURL: https://dialo.gr/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.gr, for numbers.
  name: Dialo.gr Numbers API
  slug: dialo-gr-numbers-api
- baseURL: https://dialo.gr/api/v1
  baseurl_source: declared
  description: The places API from Dialo.gr, for places.
  name: Dialo.gr Places API
  slug: dialo-gr-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialo-gr/agentic-access/dialo-gr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-gr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-gr/rate-limits/dialo-gr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-gr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-gr/plans/dialo-gr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-gr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/rules/dialo-gr-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-gr-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/json-ld/dialo-gr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-gr-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-gr/vocabulary/dialo-gr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-gr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-gr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/data-model/dialo-gr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-gr-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/conventions/dialo-gr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-gr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialo-gr/authentication/dialo-gr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialo-gr-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/lifecycle/dialo-gr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-gr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/errors/dialo-gr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-gr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-gr/conformance/dialo-gr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-gr-conformance.yml
- group: other
  href: https://artifacts.apis.io/dialo-gr/overlays/dialo-gr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialo-gr-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dialo-gr/llms/dialo-gr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-gr-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-gr/a2a/dialo-gr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-gr-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-gr/mcp/dialo-gr-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-gr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-gr/mcp/dialo-gr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-gr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-gr/well-known/dialo-gr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-gr-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-gr/well-known/dialo-gr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-gr-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-gr/hosts/dialo-gr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-gr-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-gr/vendors/dialo-gr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-gr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dialo-gr/security/dialo-gr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-gr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-gr/security/dialo-gr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-gr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.gr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.gr/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.gr/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.gr/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialo.gr/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.gr/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.gr/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://dialo.gr/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.gr/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://dialo.gr/privacy
created: '2026-12-23'
description: 'Dialo.gr is a Greek "who called me?" phone-number lookup service: for Greek (+30) numbers it shows the number type, original carrier and area, the business a number belongs to when sources agree on one, and reviews with verdicts (safe, neutral, annoying, dangerous) from people who received the calls, plus the numbers everyone is looking up right now. It is one of a family of country sites (dialo.sk, dialo.cz, dialo.es, callerrating.com and others) and opens the same data to programs and AI agents through a read-only public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent, all without a key or sign-up.'
image: https://dialo.gr/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-gr-feed
- name: Number
  property_count: 10
  slug: dialo-gr-number
- name: PlacePage
  property_count: 7
  slug: dialo-gr-place-page
- name: Place
  property_count: 5
  slug: dialo-gr-place
- name: Reviews
  property_count: 4
  slug: dialo-gr-reviews
jsonld:
- class_count: 9
  name: Dialo Gr Context
  property_count: 40
  slug: dialo-gr-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.gr; 6 tools listed.
  name: Dialo.gr MCP Server
  slug: dialo-gr-mcp-server
modified: '2026-12-23'
name: Dialo.gr
nav: Providers
network: true
overview: 'Dialo.gr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Calls, and Reviews.


  The Dialo.gr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.gr''s developer surface includes authentication, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Dialo.gr Plans Pricing
  plan_count: 1
  slug: dialo-gr-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Dialo.gr Rate Limits
  slug: dialo-gr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.gr API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-gr-rules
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
  name: Dialo.gr Authentication
  slug: dialo-gr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialo.gr Domain Security
  slug: dialo-gr-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.gr Vulnerability Disclosure
  slug: dialo-gr-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialo-gr-spam-wave-watch
  slug: dialo-gr-spam-wave-watch
  url: https://artifacts.apis.io/dialo-gr/skills/dialo-gr-spam-wave-watch.md
- name: dialo-gr-who-called-me
  slug: dialo-gr-who-called-me
  url: https://artifacts.apis.io/dialo-gr/skills/dialo-gr-who-called-me.md
slug: dialo-gr
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Calls
- Reviews
- Telecommunications
- Greece
- MCP
- A2A
website: https://dialo.gr/
---
