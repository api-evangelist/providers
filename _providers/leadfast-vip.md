---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LeadFast Agentic Access
  operation_count: 3
  slug: leadfast-vip-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://leadfast.vip/api/v1
  baseurl_source: declared
  description: The Matches API from LeadFast — 1 operation(s) for matches.
  name: LeadFast Matches API
  slug: leadfast-vip-matches-api
- baseURL: https://leadfast.vip/api/v1
  baseurl_source: declared
  description: The Monitoring API from LeadFast — 1 operation(s) for monitoring.
  name: LeadFast Monitoring API
  slug: leadfast-vip-monitoring-api
- baseURL: https://leadfast.vip/api/v1
  baseurl_source: declared
  description: The Product API from LeadFast — 1 operation(s) for product.
  name: LeadFast Product API
  slug: leadfast-vip-product-api
artifact_total: 21
asyncapis:
- description: ''
  name: Leadfast Vip Webhooks
  slug: leadfast-vip-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/leadfast-vip/agentic-access/leadfast-vip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadfast-vip-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leadfast-vip/plans/leadfast-vip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadfast-vip-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/rules/leadfast-vip-rules.yml
  title: ''
  type: Spectral
  url: rules/leadfast-vip-rules.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/json-ld/leadfast-vip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadfast-vip-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadfast-vip/vocabulary/leadfast-vip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadfast-vip-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/asyncapi/leadfast-vip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadfast-vip-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/data-model/leadfast-vip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadfast-vip-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/conventions/leadfast-vip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadfast-vip-conventions.yml
- group: auth
  href: https://artifacts.apis.io/leadfast-vip/authentication/leadfast-vip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadfast-vip-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/errors/leadfast-vip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadfast-vip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadfast-vip/conformance/leadfast-vip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadfast-vip-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadfast-vip/llms/leadfast-vip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadfast-vip-llms.txt
- group: other
  href: https://artifacts.apis.io/leadfast-vip/a2a/leadfast-vip-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/leadfast-vip-a2a.yml
- group: agent
  href: https://artifacts.apis.io/leadfast-vip/mcp/leadfast-vip-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadfast-vip-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadfast-vip/well-known/leadfast-vip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadfast-vip-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadfast-vip/hosts/leadfast-vip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadfast-vip-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadfast-vip/vendors/leadfast-vip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadfast-vip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leadfast-vip/security/leadfast-vip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadfast-vip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadfast.vip/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leadfast.vip/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leadfast.vip/api-reference/list-recent-matches
- group: company
  title: ''
  type: Blog
  url: https://leadfast.vip/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://leadfast.vip/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadfast.vip/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadfast.vip/terms
- group: operate
  title: ''
  type: Support
  url: https://leadfast.vip/support
- group: start
  title: ''
  type: SignUp
  url: https://leadfast.vip/signup?product=empty
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leadfast.vip/quickstart
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.leadfast.vip/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.leadfast.vip/.well-known/skills/index.json
created: '2026-11-15'
description: LeadFast is a Reddit monitoring tool that helps founders and SaaS companies discover new public Reddit posts where potential buyers describe problems their products can solve. It scans subreddits that allow product mentions, checks posts against subreddit rules, and delivers suggested replies via Slack, Telegram, email, or webhooks within minutes. LeadFast never posts, comments, messages, or votes on Reddit, and it operates without requiring a Reddit login. Built by Ismael of Idle Pilot LLC, the service aims to streamline lead generation for founders selling their own products.
image: https://leadfast.vip/opengraph-image.jpg
json_schemas:
- name: GetApiV1MatchesIdResponse
  property_count: 2
  slug: leadfast-vip-get-api-v1-matches-id-response
- name: GetApiV1MatchesResponse
  property_count: 5
  slug: leadfast-vip-get-api-v1-matches-response
- name: GetApiV1MonitoringResponse
  property_count: 2
  slug: leadfast-vip-get-api-v1-monitoring-response
- name: GetMatchesIdResponse
  property_count: 9
  slug: leadfast-vip-get-matches-id-response
- name: GetMonitoringResponse
  property_count: 3
  slug: leadfast-vip-get-monitoring-response
- name: LockedMatch
  property_count: 0
  slug: leadfast-vip-locked-match
- name: Match
  property_count: 0
  slug: leadfast-vip-match
- name: Monitoring
  property_count: 0
  slug: leadfast-vip-monitoring
- name: PostLeadfastRequest
  property_count: 4
  slug: leadfast-vip-post-leadfast-request
- name: Product
  property_count: 0
  slug: leadfast-vip-product
jsonld:
- class_count: 1
  name: Leadfast Vip Context
  property_count: 1
  slug: leadfast-vip-context
layout: provider
mcp_servers:
- description: Remote MCP server at leadfast.vip.
  name: LeadFast MCP Server
  slug: leadfast-vip-mcp-yml
modified: '2026-11-15'
name: LeadFast
nav: Providers
network: true
overview: 'LeadFast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Matches API, Monitoring API, and Product API. Tagged areas include Lead Generation, Reddit Monitoring, Software-as-a-Service, Developer Tools, and Home Automation.


  The LeadFast catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LeadFast''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: LeadFast Plans Pricing
  plan_count: 2
  slug: leadfast-vip-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: LeadFast API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: leadfast-vip-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leadfast-vip/leadfast-vip-2026-12-08T224119.png
security:
- kind: authentication
  name: LeadFast Authentication
  slug: leadfast-vip-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LeadFast Domain Security
  slug: leadfast-vip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leadfast-vip
tags:
- Lead Generation
- Reddit Monitoring
- Software-as-a-Service
- Developer Tools
- Home Automation
- Marketing Automation
website: https://leadfast.vip/
---
