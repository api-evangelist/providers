---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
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
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dialo.fi Agentic Access
  operation_count: 7
  slug: dialo-fi-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only tools to look up a Finnish phone number, read its reviews, see the latest reviews and most-searc
  name: Dialo.fi MCP Server
  slug: dialo-fi-mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers plain-text questions about Finnish phone numbers or runs a named skill with JSON arguments, returning a text pa
  name: Dialo.fi A2A Agent
  slug: dialo-fi-a2a-agent
- baseURL: https://dialo.fi/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.fi, for feed.
  name: Dialo.fi Feed API
  slug: dialo-fi-feed-api
- baseURL: https://dialo.fi/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.fi, for numbers.
  name: Dialo.fi Numbers API
  slug: dialo-fi-numbers-api
- baseURL: https://dialo.fi/api/v1
  baseurl_source: declared
  description: The places API from Dialo.fi, for places.
  name: Dialo.fi Places API
  slug: dialo-fi-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialo-fi/agentic-access/dialo-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-fi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-fi/rate-limits/dialo-fi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-fi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-fi/plans/dialo-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/rules/dialo-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/json-ld/dialo-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-fi/vocabulary/dialo-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-fi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-fi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/data-model/dialo-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/conventions/dialo-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-fi-conventions.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/lifecycle/dialo-fi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-fi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/errors/dialo-fi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-fi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/errors/dialo-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-fi/conformance/dialo-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-fi/llms/dialo-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-fi-llms.txt
- group: other
  href: https://artifacts.apis.io/dialo-fi/a2a/dialo-fi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialo-fi-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialo-fi/mcp/dialo-fi-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-fi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-fi/mcp/dialo-fi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-fi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-fi/well-known/dialo-fi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-fi-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-fi/well-known/dialo-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-fi/hosts/dialo-fi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-fi/vendors/dialo-fi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-fi-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://dialo.fi/security
- group: auth
  href: https://artifacts.apis.io/dialo-fi/security/dialo-fi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-fi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-fi/security/dialo-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.fi/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.fi/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://dialo.fi/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.fi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.fi/developers/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.fi/privacy
created: '2026-12-23'
description: Dialo.fi is a Finnish "who called me?" phone-number lookup service. For any Finnish (+358) number it shows the number type, original carrier and area, the business or organisation the number belongs to (never private persons), and reviews with verdicts (safe, neutral, annoying, dangerous) from people who received the calls, plus the numbers being searched right now. The same data is open to developers and AI agents, read-only with no key or sign-up, through a public JSON API described by OpenAPI 3.1, a remote Streamable HTTP MCP server, an A2A agent and WebMCP tools. Dialo.fi is part of a family of country sites (dialo.sk, dialo.cz, callerrating.com and others) run on one platform.
image: https://dialo.fi/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-fi-feed
- name: Number
  property_count: 10
  slug: dialo-fi-number
- name: PlacePage
  property_count: 7
  slug: dialo-fi-place-page
- name: Place
  property_count: 5
  slug: dialo-fi-place
- name: Reviews
  property_count: 4
  slug: dialo-fi-reviews
jsonld:
- class_count: 9
  name: Dialo Fi Context
  property_count: 40
  slug: dialo-fi-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.fi over streamable HTTP; 6 tools listed.
  name: Dialo.fi MCP Server
  slug: dialo-fi-mcp-server
modified: '2026-12-23'
name: Dialo.fi
nav: Providers
network: true
overview: 'Dialo.fi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Dialo.fi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.fi''s developer surface includes documentation, getting-started guide, and 29 more developer resources.'
plans:
- name: Dialo.fi Plans Pricing
  plan_count: 1
  slug: dialo-fi-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Dialo.fi Rate Limits
  slug: dialo-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.fi API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-fi-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 20.4
      score: 24.0
      weight: 0.15
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.97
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
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Dialo.fi Domain Security
  slug: dialo-fi-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.fi Vulnerability Disclosure
  slug: dialo-fi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: dialo-fi-browse-area-or-carrier
  slug: dialo-fi-browse-area-or-carrier
  url: https://artifacts.apis.io/dialo-fi/skills/dialo-fi-browse-area-or-carrier.md
- name: dialo-fi-spot-scam-wave
  slug: dialo-fi-spot-scam-wave
  url: https://artifacts.apis.io/dialo-fi/skills/dialo-fi-spot-scam-wave.md
- name: dialo-fi-who-called-me
  slug: dialo-fi-who-called-me
  url: https://artifacts.apis.io/dialo-fi/skills/dialo-fi-who-called-me.md
slug: dialo-fi
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- Finland
- MCP
- A2A
- Agent-Native
- Open Data
website: https://dialo.fi/
---
