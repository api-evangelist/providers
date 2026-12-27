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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: SpendNod Agentic Access
  operation_count: 31
  slug: spendnod-com-agentic-access
  summary_line: 31 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The activity API from SpendNod — 1 operation(s) for activity.
  name: SpendNod Activity API
  slug: spendnod-com-activity-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The agents API from SpendNod — 2 operation(s) for agents.
  name: SpendNod Agents API
  slug: spendnod-com-agents-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The authorization API from SpendNod — 2 operation(s) for authorization.
  name: SpendNod Authorization API
  slug: spendnod-com-authorization-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The dashboard API from SpendNod — 2 operation(s) for dashboard.
  name: SpendNod Dashboard API
  slug: spendnod-com-dashboard-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The meta API from SpendNod — 1 operation(s) for meta.
  name: SpendNod Meta API
  slug: spendnod-com-meta-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The oauth API from SpendNod — 7 operation(s) for oauth.
  name: SpendNod OAuth API
  slug: spendnod-com-oauth-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The requests API from SpendNod — 3 operation(s) for requests.
  name: SpendNod Requests API
  slug: spendnod-com-requests-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The rules API from SpendNod — 6 operation(s) for rules.
  name: SpendNod Rules API
  slug: spendnod-com-rules-api
- baseURL: https://api.spendnod.com
  baseurl_source: declared
  description: The usage API from SpendNod — 1 operation(s) for usage.
  name: SpendNod Usage API
  slug: spendnod-com-usage-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/spendnod-com/capabilities/spendnod-com-capability-edges.yml
  title: SpendNod Business Capability Map
  type: CapabilityMap
  url: capabilities/spendnod-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spendnod-com/agentic-access/spendnod-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spendnod-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spendnod-com/rules/spendnod-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spendnod-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spendnod-com/json-ld/spendnod-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spendnod-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spendnod-com/vocabulary/spendnod-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spendnod-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spendnod-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spendnod-com/data-model/spendnod-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spendnod-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spendnod-com/errors/spendnod-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spendnod-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spendnod-com/conformance/spendnod-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spendnod-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spendnod-com/well-known/spendnod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spendnod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spendnod-com/hosts/spendnod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spendnod-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spendnod-com/vendors/spendnod-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spendnod-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spendnod.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spendnod.com/privacy
- group: auth
  href: https://artifacts.apis.io/spendnod-com/security/spendnod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spendnod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spendnod.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.spendnod.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.spendnod.com/docs
created: '2026-11-25'
description: SpendNod is a free, open-source, human-in-the-loop authorization gateway for AI agents. It allows developers to connect via MCP, set custom authorization rules, and ensures agents check in before every transaction. The platform can be self‑hosted on any infrastructure, offering no vendor lock‑in or subscription fees, and is licensed under MIT.
json_schemas:
- name: ActivityItem
  property_count: 8
  slug: spendnod-com-activity-item
- name: AuthorizeRequest
  property_count: 6
  slug: spendnod-com-authorize-request
- name: AuthorizeResponse
  property_count: 16
  slug: spendnod-com-authorize-response
- name: Body_oauth_login_oauth_login_post
  property_count: 9
  slug: spendnod-com-body-oauth-login-oauth-login-post
- name: DashboardStats
  property_count: 9
  slug: spendnod-com-dashboard-stats
- name: UsageResponse
  property_count: 7
  slug: spendnod-com-usage-response
jsonld:
- class_count: 27
  name: Spendnod Com Context
  property_count: 66
  slug: spendnod-com-context
layout: provider
modified: '2026-11-25'
name: SpendNod
nav: Providers
network: true
overview: 'SpendNod publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activity API, Agents API, Authorization API, and 6 more. Tagged areas include Open Source, Authorization, Artificial Intelligence, Gateways, and MCP.


  The SpendNod catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpendNod''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SpendNod API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 4
  slug: spendnod-com-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.27
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 22.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SpendNod Domain Security
  slug: spendnod-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spendnod-com
tags:
- Open Source
- Authorization
- Artificial Intelligence
- Gateways
- MCP
website: https://spendnod.com/
---
