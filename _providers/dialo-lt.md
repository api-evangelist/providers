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
  name: Dialo.lt Agentic Access
  operation_count: 7
  slug: dialo-lt-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no authentication) exposing read-only phone-number lookup, reviews, feed and browse tools over the public API data.
  name: Dialo.lt MCP Server
  slug: dialo-lt-mcp-server
- description: Agent2Agent JSON-RPC endpoint (A2A 1.0 and 0.3, no authentication) that answers plain-text or skill-call messages about Lithuanian phone numbers with the public API data.
  name: Dialo.lt A2A Agent
  slug: dialo-lt-a2a-agent
- baseURL: https://dialo.lt/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.lt, for feed.
  name: Dialo.lt Feed API
  slug: dialo-lt-feed-api
- baseURL: https://dialo.lt/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.lt, for numbers.
  name: Dialo.lt Numbers API
  slug: dialo-lt-numbers-api
- baseURL: https://dialo.lt/api/v1
  baseurl_source: declared
  description: The places API from Dialo.lt, for places.
  name: Dialo.lt Places API
  slug: dialo-lt-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/dialo-lt/agentic-access/dialo-lt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-lt-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-lt/rate-limits/dialo-lt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-lt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-lt/plans/dialo-lt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-lt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/rules/dialo-lt-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-lt-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/json-ld/dialo-lt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-lt-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-lt/vocabulary/dialo-lt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-lt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-lt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/data-model/dialo-lt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-lt-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/conventions/dialo-lt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-lt-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lt/authentication/dialo-lt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialo-lt-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/lifecycle/dialo-lt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-lt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/errors/dialo-lt-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-lt-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/errors/dialo-lt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-lt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-lt/conformance/dialo-lt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-lt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-lt/llms/dialo-lt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-lt-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-lt/a2a/dialo-lt-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-lt-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-lt/mcp/dialo-lt-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-lt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-lt/mcp/dialo-lt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-lt-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lt/well-known/dialo-lt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-lt-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-lt/well-known/dialo-lt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-lt-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-lt/hosts/dialo-lt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-lt-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-lt/vendors/dialo-lt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-lt-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lt/security/dialo-lt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-lt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-lt/security/dialo-lt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-lt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.lt/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.lt/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.lt/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.lt/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialo.lt/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.lt/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.lt/privacy
- group: auth
  title: ''
  type: Security
  url: https://dialo.lt/security
- group: auth
  title: ''
  type: SecurityTxt
  url: https://dialo.lt/.well-known/security.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.lt/privacy
created: '2026-12-23'
description: 'Dialo.lt is a "who called me?" reverse phone lookup for Lithuanian (+370) numbers: it shows a number''s type, original carrier and area, the business it belongs to, and reviews with verdicts (safe, neutral, annoying, dangerous) from the people who received the calls. The same data is open to programs and AI agents read-only with no key or sign-up, through a public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent. Part of the Dialo network of per-country caller-lookup sites alongside CallerRating.'
image: https://dialo.lt/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-lt-feed
- name: Number
  property_count: 10
  slug: dialo-lt-number
- name: PlacePage
  property_count: 7
  slug: dialo-lt-place-page
- name: Place
  property_count: 5
  slug: dialo-lt-place
- name: Reviews
  property_count: 4
  slug: dialo-lt-reviews
jsonld:
- class_count: 9
  name: Dialo Lt Context
  property_count: 40
  slug: dialo-lt-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.lt over streamable HTTP; 6 tools listed.
  name: Dialo.lt MCP server
  slug: dialo-lt-mcp-server
modified: '2026-12-23'
name: Dialo.lt
nav: Providers
network: true
overview: 'Dialo.lt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Caller ID, Phone Numbers, Reverse Phone Lookup, Spam Calls, and Lithuania.


  The Dialo.lt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.lt''s developer surface includes authentication, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Dialo.lt Plans Pricing
  plan_count: 1
  slug: dialo-lt-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Dialo.lt Rate Limits
  slug: dialo-lt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.lt API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-lt-rules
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
  name: Dialo.lt Authentication
  slug: dialo-lt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dialo.lt Domain Security
  slug: dialo-lt-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.lt Vulnerability Disclosure
  slug: dialo-lt-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: dialo-lt-browse-by-area-or-carrier
  slug: dialo-lt-browse-by-area-or-carrier
  url: https://artifacts.apis.io/dialo-lt/skills/dialo-lt-browse-by-area-or-carrier.md
- name: dialo-lt-spot-scam-waves
  slug: dialo-lt-spot-scam-waves
  url: https://artifacts.apis.io/dialo-lt/skills/dialo-lt-spot-scam-waves.md
- name: dialo-lt-who-called-me
  slug: dialo-lt-who-called-me
  url: https://artifacts.apis.io/dialo-lt/skills/dialo-lt-who-called-me.md
slug: dialo-lt
tags:
- Caller ID
- Phone Numbers
- Reverse Phone Lookup
- Spam Calls
- Lithuania
- Telecommunications
- MCP
- A2A
- Open Data
website: https://dialo.lt/
---
