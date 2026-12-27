---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Weight Forecast Agentic Access
  operation_count: 12
  slug: weight-forecast-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://node-log-weight-tennisappservicegmailcoms-projects.vercel.app
  baseurl_source: declared
  description: Session / token endpoints for Google sign-in.
  name: Weight Forecast Auth API
  slug: weight-forecast-com-auth-api
- baseURL: https://node-log-weight-tennisappservicegmailcoms-projects.vercel.app
  baseurl_source: declared
  description: Daily food diary entries.
  name: Weight Forecast Food Items API
  slug: weight-forecast-com-food-items-api
- baseURL: https://node-log-weight-tennisappservicegmailcoms-projects.vercel.app
  baseurl_source: declared
  description: Liveness and readiness probes.
  name: Weight Forecast Health API
  slug: weight-forecast-com-health-api
- baseURL: https://node-log-weight-tennisappservicegmailcoms-projects.vercel.app
  baseurl_source: declared
  description: Model Context Protocol endpoint for AI agents.
  name: Weight Forecast MCP API
  slug: weight-forecast-com-mcp-api
- baseURL: https://node-log-weight-tennisappservicegmailcoms-projects.vercel.app
  baseurl_source: declared
  description: Daily weight entries, statistics and photos.
  name: Weight Forecast Weight Entries API
  slug: weight-forecast-com-weight-entries-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/weight-forecast-com/capabilities/weight-forecast-com-capability-edges.yml
  title: Weight Forecast Business Capability Map
  type: CapabilityMap
  url: capabilities/weight-forecast-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weight-forecast-com/agentic-access/weight-forecast-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weight-forecast-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/weight-forecast-com/rules/weight-forecast-com-rules.yml
  title: ''
  type: Spectral
  url: rules/weight-forecast-com-rules.yml
- group: design
  href: https://artifacts.apis.io/weight-forecast-com/json-ld/weight-forecast-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weight-forecast-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/weight-forecast-com/vocabulary/weight-forecast-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weight-forecast-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/weight-forecast-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weight-forecast-com/data-model/weight-forecast-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weight-forecast-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/weight-forecast-com/security/weight-forecast-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/weight-forecast-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/weight-forecast-com/errors/weight-forecast-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weight-forecast-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weight-forecast-com/conformance/weight-forecast-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weight-forecast-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weight-forecast-com/llms/weight-forecast-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weight-forecast-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/weight-forecast-com/mcp/weight-forecast-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weight-forecast-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/weight-forecast-com/well-known/weight-forecast-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weight-forecast-com-security.txt
- group: agent
  href: https://artifacts.apis.io/weight-forecast-com/well-known/weight-forecast-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weight-forecast-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/weight-forecast-com/hosts/weight-forecast-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weight-forecast-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/weight-forecast-com/vendors/weight-forecast-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weight-forecast-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/weight-forecast-com/authentication/weight-forecast-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weight-forecast-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weight-forecast-com/security/weight-forecast-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weight-forecast-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weight-forecast-com/security/weight-forecast-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weight-forecast-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weight-forecast.com/
- group: docs
  title: ''
  type: Documentation
  url: https://weight-forecast.com/.well-known/api-catalog
- group: docs
  title: ''
  type: APIReference
  url: https://weight-forecast.com/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://weight-forecast.com/signin
created: '2026-11-28'
description: Weight Forecast provides a suite of APIs that enable developers to integrate weight forecasting and tracking functionalities into health, fitness, and medical applications. The platform offers endpoints for user weight data submission, historical trend analysis, predictive modeling, and personalized recommendations, supporting both individual and enterprise use cases. Comprehensive documentation and support resources are available to facilitate seamless integration.
image: https://weight-forecast.com/og-image.png
json_schemas:
- name: FoodItemInput
  property_count: 8
  slug: weight-forecast-com-food-item-input
- name: FoodItem
  property_count: 8
  slug: weight-forecast-com-food-item
- name: WeightEntryInput
  property_count: 6
  slug: weight-forecast-com-weight-entry-input
- name: WeightEntry
  property_count: 6
  slug: weight-forecast-com-weight-entry
jsonld:
- class_count: 2
  name: Weight Forecast Com Context
  property_count: 12
  slug: weight-forecast-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at weight-forecast.com requiring OAuth.
  name: Weight Forecast MCP Server
  slug: weight-forecast-com-mcp-yml
modified: '2026-11-28'
name: Weight Forecast
nav: Providers
network: true
overview: 'Weight Forecast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Food Items API, Health API, and 2 more. Tagged areas include Company, Health, Fitness, Data, and Forecast.


  The Weight Forecast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weight Forecast''s developer surface includes authentication, documentation, API reference, getting-started guide, and 19 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Weight Forecast API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: weight-forecast-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 12.1
      score: 19.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Weight Forecast Authentication
  slug: weight-forecast-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weight Forecast Domain Security
  slug: weight-forecast-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Weight Forecast Vulnerability Disclosure
  slug: weight-forecast-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: weight-forecast-com-create-weight-entry
  slug: weight-forecast-com-create-weight-entry
  url: https://artifacts.apis.io/weight-forecast-com/skills/weight-forecast-com-create-weight-entry.md
- name: weight-forecast-com-list-and-create-food-items
  slug: weight-forecast-com-list-and-create-food-items
  url: https://artifacts.apis.io/weight-forecast-com/skills/weight-forecast-com-list-and-create-food-items.md
- name: weight-forecast-com-mcp-task
  slug: weight-forecast-com-mcp-task
  url: https://artifacts.apis.io/weight-forecast-com/skills/weight-forecast-com-mcp-task.md
slug: weight-forecast-com
tags:
- Company
- Health
- Fitness
- Data
- Forecast
website: https://weight-forecast.com/
---
