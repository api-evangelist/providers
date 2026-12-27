---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: adios-hr Agentic Access
  operation_count: 14
  slug: adios-hr-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://adios.hr
  baseurl_source: declared
  description: The Radar API API from adios-hr — 13 operation(s) for radar api.
  name: adios-hr Radar API
  slug: adios-hr-radar-api-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/adios-hr/capabilities/adios-hr-capability-edges.yml
  title: adios-hr Business Capability Map
  type: CapabilityMap
  url: capabilities/adios-hr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adios-hr/llms/adios-hr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adios-hr-llms.txt
- group: agent
  href: https://artifacts.apis.io/adios-hr/agentic-access/adios-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adios-hr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/rules/adios-hr-rules.yml
  title: ''
  type: Spectral
  url: rules/adios-hr-rules.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/json-ld/adios-hr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adios-hr-context.jsonld
- group: design
  href: https://artifacts.apis.io/adios-hr/vocabulary/adios-hr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adios-hr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adios-hr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/data-model/adios-hr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adios-hr-data-model.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/conventions/adios-hr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adios-hr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adios-hr/authentication/adios-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adios-hr-authentication.yml
- group: operate
  href: https://artifacts.apis.io/adios-hr/lifecycle/adios-hr-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adios-hr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/lifecycle/adios-hr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adios-hr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/errors/adios-hr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adios-hr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adios-hr/conformance/adios-hr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adios-hr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adios-hr/mcp/adios-hr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adios-hr-mcp.yml
- group: other
  href: https://artifacts.apis.io/adios-hr/hosts/adios-hr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adios-hr-hosts.yml
- group: other
  href: https://artifacts.apis.io/adios-hr/vendors/adios-hr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adios-hr-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://adios.hr/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://adios.hr/developers/radar/docs
- group: docs
  title: ''
  type: APIReference
  url: https://adios.hr/developers
- group: company
  title: ''
  type: Website
  url: https://adios.hr/
- group: auth
  href: https://artifacts.apis.io/adios-hr/security/adios-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adios-hr-domain-security.yml
created: '2026-10-31'
description: 'adios-hr is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://adios.hr/img/og/adios-hr-home-overview-v1.jpg?v=Bovv4yF8JuMkCoYnYTyBH9rNHXoTzgjSFIgUkQX-Iqk
json_schemas:
- name: radar_articles_response
  property_count: 2
  slug: adios-hr-radar-articles-response
- name: radar_catalogue_response
  property_count: 2
  slug: adios-hr-radar-catalogue-response
- name: radar_subscription_response
  property_count: 2
  slug: adios-hr-radar-subscription-response
- name: radar_webhook_create_response
  property_count: 2
  slug: adios-hr-radar-webhook-create-response
- name: radar_webhook_deliveries_response
  property_count: 2
  slug: adios-hr-radar-webhook-deliveries-response
- name: radar_webhook_test_response
  property_count: 2
  slug: adios-hr-radar-webhook-test-response
jsonld:
- class_count: 20
  name: Adios Hr Context
  property_count: 71
  slug: adios-hr-context
layout: provider
mcp_servers:
- description: Remote MCP server at adios.hr.
  name: adios-hr MCP Server
  slug: adios-hr-mcp-yml
modified: '2026-10-31'
name: adios-hr
nav: Providers
network: true
overview: 'adios-hr publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Radar API. Tagged areas include Company.


  The adios-hr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  adios-hr''s developer surface includes authentication, documentation, API reference, and 19 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 0
  name: adios-hr Rate Limits
  slug: adios-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: adios-hr API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: adios-hr-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.52
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 34.2
    discoverability: 58.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adios-hr/adios-hr-2026-12-08T091131.png
security:
- kind: authentication
  name: adios-hr Authentication
  slug: adios-hr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: adios-hr Domain Security
  slug: adios-hr-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: adios-hr-radar
  slug: adios-hr-radar
  url: https://artifacts.apis.io/adios-hr/skills/adios-hr-radar.md
slug: adios-hr
tags:
- Company
website: https://adios.hr/
---
