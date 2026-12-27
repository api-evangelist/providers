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
  name: Diala.it Agentic Access
  operation_count: 7
  slug: diala-it-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only tools to look up a number, read its reviews, see the latest reviews and most searched numbers, a
  name: Diala.it MCP Server
  slug: diala-it-mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers plain-text questions about Italian phone numbers or skill calls mirroring the MCP tools, with its Agent Card at
  name: Diala.it A2A Agent
  slug: diala-it-a2a-agent
- baseURL: https://diala.it/api/v1
  baseurl_source: declared
  description: The feed API from Diala.it, for feed.
  name: Diala.it Feed API
  slug: diala-it-feed-api
- baseURL: https://diala.it/api/v1
  baseurl_source: declared
  description: The numbers API from Diala.it, for numbers.
  name: Diala.it Numbers API
  slug: diala-it-numbers-api
- baseURL: https://diala.it/api/v1
  baseurl_source: declared
  description: The places API from Diala.it, for places.
  name: Diala.it Places API
  slug: diala-it-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/diala-it/agentic-access/diala-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/diala-it-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/diala-it/rate-limits/diala-it-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/diala-it-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/diala-it/plans/diala-it-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diala-it-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/diala-it/rules/diala-it-rules.yml
  title: ''
  type: Spectral
  url: rules/diala-it-rules.yml
- group: design
  href: https://artifacts.apis.io/diala-it/json-ld/diala-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/diala-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/diala-it/vocabulary/diala-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/diala-it-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/diala-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/diala-it/data-model/diala-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diala-it-data-model.yml
- group: design
  href: https://artifacts.apis.io/diala-it/conventions/diala-it-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diala-it-conventions.yml
- group: design
  href: https://artifacts.apis.io/diala-it/lifecycle/diala-it-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diala-it-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diala-it/errors/diala-it-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/diala-it-error-codes.yml
- group: design
  href: https://artifacts.apis.io/diala-it/errors/diala-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diala-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/diala-it/conformance/diala-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diala-it-conformance.yml
- group: other
  href: https://artifacts.apis.io/diala-it/overlays/diala-it-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diala-it-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/diala-it/llms/diala-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diala-it-llms.txt
- group: other
  href: https://artifacts.apis.io/diala-it/a2a/diala-it-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/diala-it-a2a.yml
- group: build
  href: https://artifacts.apis.io/diala-it/mcp/diala-it-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/diala-it-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/diala-it/mcp/diala-it-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/diala-it-mcp.yml
- group: auth
  href: https://artifacts.apis.io/diala-it/well-known/diala-it-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/diala-it-security.txt
- group: agent
  href: https://artifacts.apis.io/diala-it/well-known/diala-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diala-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/diala-it/hosts/diala-it-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/diala-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/diala-it/vendors/diala-it-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/diala-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/diala-it/security/diala-it-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/diala-it-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/diala-it/security/diala-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diala-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diala.it/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://diala.it/developers
- group: docs
  title: ''
  type: Documentation
  url: https://diala.it/developers
- group: docs
  title: ''
  type: APIReference
  url: https://diala.it/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://diala.it/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diala.it/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diala.it/privacy
- group: auth
  title: ''
  type: Security
  url: https://diala.it/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://diala.it/privacy
created: '2026-12-23'
description: 'Diala.it is an Italian "who called me?" phone-number lookup: for any Italian (+39) number it shows the number type, original carrier and area, the business or organisation it belongs to when sources agree, and reviews with verdicts (safe, neutral, annoying, dangerous) written by the people who received the calls. The same data is open read-only to programs and AI assistants with no key and no sign-up, through a public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent. Diala.it is one of a family of national sites (dialo.sk, dialo.cz, dialu.pl, alodi.fr and others) plus the international CallerRating.'
json_schemas:
- name: Feed
  property_count: 3
  slug: diala-it-feed
- name: Number
  property_count: 10
  slug: diala-it-number
- name: PlacePage
  property_count: 7
  slug: diala-it-place-page
- name: Place
  property_count: 5
  slug: diala-it-place
- name: Reviews
  property_count: 4
  slug: diala-it-reviews
jsonld:
- class_count: 9
  name: Diala It Context
  property_count: 40
  slug: diala-it-context
layout: provider
mcp_servers:
- description: Remote MCP server for Diala.it -- read-only "who called me?" lookups of Italian (+39) phone numbers with user reviews and verdicts. Tools return concise text plus the API's JSON as structuredContent.
  name: Diala.it MCP Server
  slug: diala-it-mcp-server
modified: '2026-12-23'
name: Diala.it
nav: Providers
network: true
overview: 'Diala.it publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Diala.it catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Diala.it''s developer surface includes documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Diala.it Plans Pricing
  plan_count: 1
  slug: diala-it-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Diala.it Rate Limits
  slug: diala-it-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Diala.it API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: diala-it-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 20.4
      score: 24.0
      weight: 0.15
    base: 47.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.64
  coverage:
    artifact_dirs: 25
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 39.0
    discoverability: 81.7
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
  name: Diala.it Domain Security
  slug: diala-it-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Diala.it Vulnerability Disclosure
  slug: diala-it-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: diala-it-browse-area-or-carrier
  slug: diala-it-browse-area-or-carrier
  url: https://artifacts.apis.io/diala-it/skills/diala-it-browse-area-or-carrier.md
- name: diala-it-identify-caller
  slug: diala-it-identify-caller
  url: https://artifacts.apis.io/diala-it/skills/diala-it-identify-caller.md
- name: diala-it-spot-scam-wave
  slug: diala-it-spot-scam-wave
  url: https://artifacts.apis.io/diala-it/skills/diala-it-spot-scam-wave.md
slug: diala-it
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- Italy
- MCP
- A2A
website: https://diala.it/
---
