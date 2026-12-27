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
    mcp_registry_listing: na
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
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dialu.de Agentic Access
  operation_count: 7
  slug: dialu-de-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no sign-in) exposing read-only phone-number lookup, reviews, feed and area/carrier browsing tools to MCP clients such as Claude, ChatGPT and Curs
  name: Dialu.de MCP Server
  slug: dialu-de-mcp-server
- description: Agent2Agent JSON-RPC endpoint that answers plain-text questions about German phone numbers or explicit skill calls mirroring the MCP tools; no authentication, one Message back per request.
  name: Dialu.de A2A Agent
  slug: dialu-de-a2a-agent
- baseURL: https://dialu.de/api/v1
  baseurl_source: declared
  description: The feed API from Dialu.de, for feed.
  name: Dialu.de Feed API
  slug: dialu-de-feed-api
- baseURL: https://dialu.de/api/v1
  baseurl_source: declared
  description: The numbers API from Dialu.de, for numbers.
  name: Dialu.de Numbers API
  slug: dialu-de-numbers-api
- baseURL: https://dialu.de/api/v1
  baseurl_source: declared
  description: The places API from Dialu.de, for places.
  name: Dialu.de Places API
  slug: dialu-de-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/dialu-de/agentic-access/dialu-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dialu-de-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dialu-de/rate-limits/dialu-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialu-de-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dialu-de/plans/dialu-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialu-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/rules/dialu-de-rules.yml
  title: ''
  type: Spectral
  url: rules/dialu-de-rules.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/json-ld/dialu-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dialu-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/dialu-de/vocabulary/dialu-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dialu-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dialu-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/data-model/dialu-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialu-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/conventions/dialu-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialu-de-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dialu-de/authentication/dialu-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialu-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/lifecycle/dialu-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialu-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/errors/dialu-de-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialu-de-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/errors/dialu-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialu-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialu-de/conformance/dialu-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialu-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dialu-de/llms/dialu-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialu-de-llms.txt
- group: other
  href: https://artifacts.apis.io/dialu-de/a2a/dialu-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dialu-de-a2a.yml
- group: build
  href: https://artifacts.apis.io/dialu-de/mcp/dialu-de-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dialu-de-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/dialu-de/well-known/dialu-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dialu-de-security.txt
- group: agent
  href: https://artifacts.apis.io/dialu-de/well-known/dialu-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialu-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/dialu-de/hosts/dialu-de-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dialu-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/dialu-de/vendors/dialu-de-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dialu-de-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://dialu.de/security
- group: auth
  href: https://artifacts.apis.io/dialu-de/security/dialu-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dialu-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dialu-de/security/dialu-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialu-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dialu.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialu.de/developers
- group: docs
  title: ''
  type: Documentation
  url: https://dialu.de/developers
- group: docs
  title: ''
  type: APIReference
  url: https://dialu.de/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dialu.de/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialu.de/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialu.de/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dialu.de/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://dialu.de/privacy
created: '2026-12-23'
description: 'Dialu.de is a German reverse phone-number lookup service ("Wer hat angerufen?") that shows, for any German (+49) number, its type, original carrier and area, the business or organisation it belongs to, and reviews with verdicts (safe, neutral, annoying, dangerous) from people who received the calls. It never names private persons and removes numbers on request. The same data is open read-only to programs and AI agents without a key: a public JSON API described by OpenAPI 3.1, a remote MCP server and an A2A agent. Dialu.de is one of a family of country sites run on the same platform (dialo.sk, dialo.cz, dialu.pl, alodi.fr, callerrating.com and others).'
image: https://dialu.de/favicon.svg
json_schemas:
- name: Feed
  property_count: 3
  slug: dialu-de-feed
- name: Number
  property_count: 10
  slug: dialu-de-number
- name: PlacePage
  property_count: 7
  slug: dialu-de-place-page
- name: Place
  property_count: 5
  slug: dialu-de-place
- name: Reviews
  property_count: 4
  slug: dialu-de-reviews
jsonld:
- class_count: 9
  name: Dialu De Context
  property_count: 40
  slug: dialu-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at dialu.de; 6 tools listed.
  name: Dialu.de MCP server
  slug: de-dialu-dialo
modified: '2026-12-23'
name: Dialu.de
nav: Providers
network: true
overview: 'Dialu.de publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Dialu.de catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dialu.de''s developer surface includes authentication, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Dialu.de Plans Pricing
  plan_count: 1
  slug: dialu-de-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Dialu.de Rate Limits
  slug: dialu-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Dialu.de API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: dialu-de-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    base: 50.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.71
  coverage:
    artifact_dirs: 25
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
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Dialu.de Authentication
  slug: dialu-de-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Dialu.de Domain Security
  slug: dialu-de-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Dialu.de Vulnerability Disclosure
  slug: dialu-de-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: dialu-de-browse-area-or-carrier
  slug: dialu-de-browse-area-or-carrier
  url: https://artifacts.apis.io/dialu-de/skills/dialu-de-browse-area-or-carrier.md
- name: dialu-de-identify-caller
  slug: dialu-de-identify-caller
  url: https://artifacts.apis.io/dialu-de/skills/dialu-de-identify-caller.md
- name: dialu-de-spot-call-waves
  slug: dialu-de-spot-call-waves
  url: https://artifacts.apis.io/dialu-de/skills/dialu-de-spot-call-waves.md
slug: dialu-de
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- Germany
- MCP
- A2A
- Open Data
website: https://dialu.de/
---
