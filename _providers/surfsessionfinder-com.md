---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Surf Session Finder Agentic Access
  operation_count: 33
  slug: surfsessionfinder-com-agentic-access
  summary_line: 33 operations · 18 acting
api_count: 1
apis:
- baseURL: https://ssf-api-au.surfsessionfinder.com
  baseurl_source: declared
  description: The admin API from Surf Session Finder — 17 operation(s) for admin.
  name: Surf Session Finder Admin API
  slug: surfsessionfinder-com-admin-api
- baseURL: https://ssf-api-au.surfsessionfinder.com
  baseurl_source: declared
  description: The Cron API from Surf Session Finder — 3 operation(s) for cron.
  name: Surf Session Finder Cron API
  slug: surfsessionfinder-com-cron-api
- baseURL: https://ssf-api-au.surfsessionfinder.com
  baseurl_source: declared
  description: The Health API from Surf Session Finder — 1 operation(s) for health.
  name: Surf Session Finder Health API
  slug: surfsessionfinder-com-health-api
- baseURL: https://ssf-api-au.surfsessionfinder.com
  baseurl_source: declared
  description: The SRF Session Finder API API from Surf Session Finder — 1 operation(s) for srf session finder api.
  name: Surf Session Finder SRF Session Finder API
  slug: surfsessionfinder-com-srf-session-finder-api-api
- baseURL: https://ssf-api-au.surfsessionfinder.com
  baseurl_source: declared
  description: The user API from Surf Session Finder — 9 operation(s) for user.
  name: Surf Session Finder User API
  slug: surfsessionfinder-com-user-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/surfsessionfinder-com/agentic-access/surfsessionfinder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/surfsessionfinder-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/surfsessionfinder-com/rules/surfsessionfinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/surfsessionfinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/surfsessionfinder-com/json-ld/surfsessionfinder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/surfsessionfinder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/surfsessionfinder-com/vocabulary/surfsessionfinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/surfsessionfinder-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/surfsessionfinder-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/surfsessionfinder-com/data-model/surfsessionfinder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/surfsessionfinder-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/surfsessionfinder-com/errors/surfsessionfinder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/surfsessionfinder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/surfsessionfinder-com/conformance/surfsessionfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surfsessionfinder-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/surfsessionfinder-com/mcp/surfsessionfinder-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/surfsessionfinder-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/surfsessionfinder-com/mcp/surfsessionfinder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/surfsessionfinder-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/surfsessionfinder-com/hosts/surfsessionfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surfsessionfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/surfsessionfinder-com/vendors/surfsessionfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surfsessionfinder-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/surfsessionfinder-com/security/surfsessionfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surfsessionfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surfsessionfinder.com/
- group: company
  title: ''
  type: Blog
  url: https://www.surfsessionfinder.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.surfsessionfinder.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surfsessionfinder.com/terms/
created: '2026-11-25'
description: Surf Session Finder provides a notification service that connects surfers with surf parks worldwide, offering real‑time alerts for uncrowded surf park sessions. By aggregating live availability data from partner wave pools, the platform lets users set preferences for location, skill level, and timing, then delivers timely notifications to help them book ideal sessions. The service also supports surf park operators by increasing utilization through targeted surfer matching.
image: https://www.surfsessionfinder.com/images/logo.png
json_schemas:
- name: AdminStatsResponse
  property_count: 6
  slug: surfsessionfinder-com-admin-stats-response
- name: Body_send_test_push_api_send_test_push_post
  property_count: 4
  slug: surfsessionfinder-com-body-send-test-push-api-send-test-push-post
- name: EmailVerificationResponse
  property_count: 2
  slug: surfsessionfinder-com-email-verification-response
- name: SessionResponse
  property_count: 13
  slug: surfsessionfinder-com-session-response
- name: UserPreferenceRequest
  property_count: 16
  slug: surfsessionfinder-com-user-preference-request
- name: UserPreferenceResponse
  property_count: 16
  slug: surfsessionfinder-com-user-preference-response
jsonld:
- class_count: 11
  name: Surfsessionfinder Com Context
  property_count: 46
  slug: surfsessionfinder-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at ssf-api-cf.surfsessionfinder.com.
  name: Surf Session Finder MCP Server
  slug: surfsessionfinder-com-mcp-yml
modified: '2026-11-25'
name: Surf Session Finder
nav: Providers
network: true
overview: 'Surf Session Finder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Admin API, Cron API, Health API, and 2 more. Tagged areas include Surf Parks, Session Alerts, and Wave Pools.


  The Surf Session Finder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Surf Session Finder''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Surf Session Finder API Rules
  rule_count: 39
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 3
  slug: surfsessionfinder-com-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 8.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Surf Session Finder Domain Security
  slug: surfsessionfinder-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: list-pools
  slug: surfsessionfinder-com-list_pools
  url: https://artifacts.apis.io/surfsessionfinder-com/skills/surfsessionfinder-com-list_pools.md
slug: surfsessionfinder-com
tags:
- Surf Parks
- Session Alerts
- Wave Pools
website: https://surfsessionfinder.com/
---
