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
  name: Alodi.ro Agentic Access
  operation_count: 7
  slug: alodi-ro-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing the public API as read-only tools: look up a number, get its reviews, the latest reviews, the most searche'
  name: Alodi.ro MCP Server
  slug: alodi-ro-mcp-server
- description: Agent2Agent JSON-RPC endpoint (A2A 1.0 and 0.3, no authentication) that answers phone-number lookups and feed questions in plain text or via a skill data part, with its Agent Card at /.well-known/agen
  name: Alodi.ro A2A Agent
  slug: alodi-ro-a2a-agent
- baseURL: https://alodi.ro/api/v1
  baseurl_source: declared
  description: The feed API from Alodi.ro, for feed.
  name: Alodi.ro Feed API
  slug: alodi-ro-feed-api
- baseURL: https://alodi.ro/api/v1
  baseurl_source: declared
  description: The numbers API from Alodi.ro, for numbers.
  name: Alodi.ro Numbers API
  slug: alodi-ro-numbers-api
- baseURL: https://alodi.ro/api/v1
  baseurl_source: declared
  description: The places API from Alodi.ro, for places.
  name: Alodi.ro Places API
  slug: alodi-ro-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/alodi-ro/agentic-access/alodi-ro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alodi-ro-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alodi-ro/rate-limits/alodi-ro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alodi-ro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alodi-ro/plans/alodi-ro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alodi-ro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/rules/alodi-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/alodi-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/json-ld/alodi-ro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alodi-ro-context.jsonld
- group: design
  href: https://artifacts.apis.io/alodi-ro/vocabulary/alodi-ro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alodi-ro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alodi-ro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/data-model/alodi-ro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alodi-ro-data-model.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/conventions/alodi-ro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alodi-ro-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alodi-ro/authentication/alodi-ro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alodi-ro-authentication.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/lifecycle/alodi-ro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alodi-ro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/errors/alodi-ro-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/alodi-ro-error-codes.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/errors/alodi-ro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alodi-ro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alodi-ro/conformance/alodi-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alodi-ro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alodi-ro/llms/alodi-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alodi-ro-llms.txt
- group: other
  href: https://artifacts.apis.io/alodi-ro/a2a/alodi-ro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alodi-ro-a2a.yml
- group: build
  href: https://artifacts.apis.io/alodi-ro/mcp/alodi-ro-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alodi-ro-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alodi-ro/mcp/alodi-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alodi-ro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alodi-ro/well-known/alodi-ro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alodi-ro-security.txt
- group: agent
  href: https://artifacts.apis.io/alodi-ro/well-known/alodi-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alodi-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/alodi-ro/hosts/alodi-ro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alodi-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/alodi-ro/vendors/alodi-ro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alodi-ro-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://alodi.ro/security
- group: auth
  href: https://artifacts.apis.io/alodi-ro/security/alodi-ro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alodi-ro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alodi-ro/security/alodi-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alodi-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alodi.ro/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alodi.ro/developers
- group: docs
  title: ''
  type: Documentation
  url: https://alodi.ro/developers
- group: docs
  title: ''
  type: APIReference
  url: https://alodi.ro/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://alodi.ro/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alodi.ro/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alodi.ro/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alodi.ro/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://alodi.ro/privacy
created: '2026-12-23'
description: 'Alodi.ro is a Romanian "who called me?" reverse phone lookup service for +40 numbers: it shows a number''s type, original carrier and area, the business it belongs to when sources agree, and reviews with verdicts (safe, neutral, annoying, dangerous) written by the people who received the calls. It belongs to the Dialo family of country sites (dialo.sk, dialu.pl, callerrating.com and others) and opens the same data read-only to programs and AI assistants through a keyless public JSON API with an OpenAPI 3.1 contract, a remote MCP server and an A2A agent.'
json_schemas:
- name: Feed
  property_count: 3
  slug: alodi-ro-feed
- name: Number
  property_count: 10
  slug: alodi-ro-number
- name: PlacePage
  property_count: 7
  slug: alodi-ro-place-page
- name: Place
  property_count: 5
  slug: alodi-ro-place
- name: Reviews
  property_count: 4
  slug: alodi-ro-reviews
jsonld:
- class_count: 9
  name: Alodi Ro Context
  property_count: 40
  slug: alodi-ro-context
layout: provider
mcp_servers:
- description: Remote MCP server at alodi.ro over streamable HTTP; 6 tools listed.
  name: Alodi.ro MCP server
  slug: alodi-ro-mcp-server
modified: '2026-12-23'
name: Alodi.ro
nav: Providers
network: true
overview: 'Alodi.ro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Number Lookup, Caller ID, Spam Calls, and Reviews.


  The Alodi.ro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alodi.ro''s developer surface includes authentication, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Alodi.ro Plans Pricing
  plan_count: 1
  slug: alodi-ro-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Alodi.ro Rate Limits
  slug: alodi-ro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Alodi.ro API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: alodi-ro-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    base: 50.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 50.6
    discoverability: 81.7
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
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Alodi.ro Authentication
  slug: alodi-ro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alodi.ro Domain Security
  slug: alodi-ro-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Alodi.ro Vulnerability Disclosure
  slug: alodi-ro-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: alodi-ro-browse-places
  slug: alodi-ro-browse-places
  url: https://artifacts.apis.io/alodi-ro/skills/alodi-ro-browse-places.md
- name: alodi-ro-scam-wave-watch
  slug: alodi-ro-scam-wave-watch
  url: https://artifacts.apis.io/alodi-ro/skills/alodi-ro-scam-wave-watch.md
- name: alodi-ro-who-called-me
  slug: alodi-ro-who-called-me
  url: https://artifacts.apis.io/alodi-ro/skills/alodi-ro-who-called-me.md
slug: alodi-ro
tags:
- Company
- Phone Number Lookup
- Caller ID
- Spam Calls
- Reviews
- Telecommunications
- Romania
- MCP
- A2A
website: https://alodi.ro/
---
