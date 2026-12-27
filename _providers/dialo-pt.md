---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  name: Dialo.pt Agentic Access
  operation_count: 7
  slug: dialo-pt-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only phone-number lookup tools: look up a number, get its reviews, latest reviews, most searched numb'
  name: Dialo.pt MCP Server
  slug: dialo-pt-mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers plain-text phone-number questions or explicit skill calls mirroring the MCP tools, returning a text part and th
  name: Dialo.pt A2A Agent
  slug: dialo-pt-a2a-agent
- baseURL: https://dialo.pt/api/v1
  baseurl_source: declared
  description: The feed API from Dialo.pt, for feed.
  name: Dialo.pt Feed API
  slug: dialo-pt-feed-api
- baseURL: https://dialo.pt/api/v1
  baseurl_source: declared
  description: The numbers API from Dialo.pt, for numbers.
  name: Dialo.pt Numbers API
  slug: dialo-pt-numbers-api
- baseURL: https://dialo.pt/api/v1
  baseurl_source: declared
  description: The places API from Dialo.pt, for places.
  name: Dialo.pt Places API
  slug: dialo-pt-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/dialo-pt/agentic-access/dialo-pt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialo-pt-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialo-pt/rate-limits/dialo-pt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialo-pt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialo-pt/plans/dialo-pt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialo-pt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/rules/dialo-pt-rules.yml
  title: ''
  type: Spectral
  url: rules/dialo-pt-rules.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/json-ld/dialo-pt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialo-pt-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialo-pt/vocabulary/dialo-pt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialo-pt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialo-pt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/data-model/dialo-pt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialo-pt-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/conventions/dialo-pt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialo-pt-conventions.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/lifecycle/dialo-pt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialo-pt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/errors/dialo-pt-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-pt-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/errors/dialo-pt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialo-pt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialo-pt/conformance/dialo-pt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialo-pt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialo-pt/llms/dialo-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialo-pt-llms.txt
- group: build
  href: https://artifacts.apis.io/dialo-pt/mcp/dialo-pt-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialo-pt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialo-pt/mcp/dialo-pt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialo-pt-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dialo-pt/well-known/dialo-pt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialo-pt-security.txt
- group: agent
  href: https://artifacts.apis.io/dialo-pt/well-known/dialo-pt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialo-pt-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialo-pt/hosts/dialo-pt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialo-pt-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialo-pt/vendors/dialo-pt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialo-pt-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://dialo.pt/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialo.pt/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialo.pt/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialo.pt/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialo.pt/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialo.pt/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialo.pt/privacy
- group: auth
  title: ''
  type: Security
  url: https://dialo.pt/security
- group: auth
  href: https://artifacts.apis.io/dialo-pt/security/dialo-pt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialo-pt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialo-pt/security/dialo-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialo-pt-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialo.pt/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://dialo.pt/privacy
created: '2026-12-23'
description: 'Dialo.pt is a Portuguese "who called me?" (Quem me ligou?) phone-number lookup for +351 numbers: each number has a page with its type, original carrier and area, the business or organisation it belongs to (never a private person), and reviews with verdicts (safe, neutral, annoying, dangerous) written by the people who got the calls. The same data is open to programs and AI agents read-only with no key and no sign-up, through a public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent. It is one of a family of national Dialo sites (dialo.sk, dialo.cz, dialo.es and others) plus the international CallerRating.'
image: https://dialo.pt/favicon-192.png
json_schemas:
- name: Feed
  property_count: 3
  slug: dialo-pt-feed
- name: Number
  property_count: 10
  slug: dialo-pt-number
- name: PlacePage
  property_count: 7
  slug: dialo-pt-place-page
- name: Place
  property_count: 5
  slug: dialo-pt-place
- name: Reviews
  property_count: 4
  slug: dialo-pt-reviews
jsonld:
- class_count: 9
  name: Dialo Pt Context
  property_count: 40
  slug: dialo-pt-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialo.pt; 6 tools listed.
  name: Dialo.pt MCP Server
  slug: dialo-pt-mcp-server
- description: ''
  name: MCP server card (provider-hosted)
  slug: mcp-server-card-provider-hosted
modified: '2026-12-23'
name: Dialo.pt
nav: Providers
network: true
overview: 'Dialo.pt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Calls, and Reviews.


  The Dialo.pt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialo.pt''s developer surface includes documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Dialo.pt Plans Pricing
  plan_count: 1
  slug: dialo-pt-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Dialo.pt Rate Limits
  slug: dialo-pt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialo.pt API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialo-pt-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 20.4
      score: 27.1
      weight: 0.15
    base: 47.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 38.1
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
- kind: domain-security
  name: Dialo.pt Domain Security
  slug: dialo-pt-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialo.pt Vulnerability Disclosure
  slug: dialo-pt-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dialo-pt-spam-wave-watch
  slug: dialo-pt-spam-wave-watch
  url: https://artifacts.apis.io/dialo-pt/skills/dialo-pt-spam-wave-watch.md
- name: dialo-pt-who-called-me
  slug: dialo-pt-who-called-me
  url: https://artifacts.apis.io/dialo-pt/skills/dialo-pt-who-called-me.md
slug: dialo-pt
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Calls
- Reviews
- Portugal
- Telecommunications
- MCP
- A2A
website: https://dialo.pt/
---
