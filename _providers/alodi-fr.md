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
  name: Alodi.fr Agentic Access
  operation_count: 7
  slug: alodi-fr-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless, no authentication) exposing read-only phone-number lookup, reviews, live feed and area/carrier listing tools over the same data as the
  name: Alodi.fr MCP Server
  slug: alodi-fr-mcp-server
- description: Agent2Agent endpoint (JSON-RPC binding, A2A 1.0 and 0.3, no authentication) that answers phone-number lookup and feed questions in plain text or via skill data parts, with its Agent Card at /.well-kno
  name: Alodi.fr A2A Agent
  slug: alodi-fr-a2a-agent
- baseURL: https://alodi.fr/api/v1
  baseurl_source: declared
  description: The feed API from Alodi.fr, for feed.
  name: Alodi.fr Feed API
  slug: alodi-fr-feed-api
- baseURL: https://alodi.fr/api/v1
  baseurl_source: declared
  description: The numbers API from Alodi.fr, for numbers.
  name: Alodi.fr Numbers API
  slug: alodi-fr-numbers-api
- baseURL: https://alodi.fr/api/v1
  baseurl_source: declared
  description: The places API from Alodi.fr, for places.
  name: Alodi.fr Places API
  slug: alodi-fr-places-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/alodi-fr/agentic-access/alodi-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alodi-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alodi-fr/rate-limits/alodi-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alodi-fr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alodi-fr/plans/alodi-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alodi-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/rules/alodi-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/alodi-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/json-ld/alodi-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alodi-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/alodi-fr/vocabulary/alodi-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alodi-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alodi-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/data-model/alodi-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alodi-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/conventions/alodi-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alodi-fr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alodi-fr/authentication/alodi-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alodi-fr-authentication.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/lifecycle/alodi-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alodi-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/errors/alodi-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alodi-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alodi-fr/conformance/alodi-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alodi-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alodi-fr/llms/alodi-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alodi-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/alodi-fr/a2a/alodi-fr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alodi-fr-a2a.yml
- group: build
  href: https://artifacts.apis.io/alodi-fr/mcp/alodi-fr-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alodi-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alodi-fr/mcp/alodi-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alodi-fr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/alodi-fr/well-known/alodi-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alodi-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/alodi-fr/well-known/alodi-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alodi-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/alodi-fr/hosts/alodi-fr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alodi-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/alodi-fr/vendors/alodi-fr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alodi-fr-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://alodi.fr/security
- group: auth
  href: https://artifacts.apis.io/alodi-fr/security/alodi-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alodi-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alodi-fr/security/alodi-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alodi-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alodi.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alodi.fr/developers
- group: docs
  title: ''
  type: Documentation
  url: https://alodi.fr/developers
- group: docs
  title: ''
  type: APIReference
  url: https://alodi.fr/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://alodi.fr/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alodi.fr/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alodi.fr/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://alodi.fr/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://alodi.fr/privacy
created: '2026-12-23'
description: 'Alodi.fr is a French "who called me?" reverse phone-number lookup site: for any French (+33) number it shows the number type, original carrier and area, the business the number belongs to when sources agree, and reviews with verdicts (safe, neutral, annoying, dangerous) written by the people who received the calls. It is one of a family of country sites (dialo.sk, dialu.de, diala.it, callerrating.com and others) and opens the same data to programs and AI agents through a keyless read-only public REST API described by OpenAPI 3.1, a remote MCP server and an A2A agent.'
image: https://alodi.fr/favicon-192.png
json_schemas:
- name: Feed
  property_count: 3
  slug: alodi-fr-feed
- name: Number
  property_count: 10
  slug: alodi-fr-number
- name: PlacePage
  property_count: 7
  slug: alodi-fr-place-page
- name: Place
  property_count: 5
  slug: alodi-fr-place
- name: Reviews
  property_count: 4
  slug: alodi-fr-reviews
jsonld:
- class_count: 9
  name: Alodi Fr Context
  property_count: 40
  slug: alodi-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at alodi.fr; 6 tools listed.
  name: Alodi.fr MCP Server
  slug: alodi-fr-mcp-server
modified: '2026-12-23'
name: Alodi.fr
nav: Providers
network: true
overview: 'Alodi.fr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Feed API, Numbers API, Places API, and 2 more. Tagged areas include Company, Phone Numbers, Caller ID, Spam Detection, and Reviews.


  The Alodi.fr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alodi.fr''s developer surface includes authentication, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Alodi.fr Plans Pricing
  plan_count: 1
  slug: alodi-fr-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Alodi.fr Rate Limits
  slug: alodi-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Alodi.fr API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: alodi-fr-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.4
      score: 31.9
      weight: 0.15
    base: 49.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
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
    contract_quality: 66.1
    developer_ergonomics: 50.6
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
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Alodi.fr Authentication
  slug: alodi-fr-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Alodi.fr Domain Security
  slug: alodi-fr-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Alodi.fr Vulnerability Disclosure
  slug: alodi-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: alodi-fr-browse-area-or-carrier
  slug: alodi-fr-browse-area-or-carrier
  url: https://artifacts.apis.io/alodi-fr/skills/alodi-fr-browse-area-or-carrier.md
- name: alodi-fr-check-who-called
  slug: alodi-fr-check-who-called
  url: https://artifacts.apis.io/alodi-fr/skills/alodi-fr-check-who-called.md
- name: alodi-fr-spot-call-waves
  slug: alodi-fr-spot-call-waves
  url: https://artifacts.apis.io/alodi-fr/skills/alodi-fr-spot-call-waves.md
slug: alodi-fr
tags:
- Company
- Phone Numbers
- Caller ID
- Spam Detection
- Reviews
- Telecommunications
- France
- MCP
- A2A
website: https://alodi.fr/
---
