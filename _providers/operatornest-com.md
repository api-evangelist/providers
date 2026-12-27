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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OperatorNest Agentic Access
  operation_count: 7
  slug: operatornest-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://operatornest.com
  baseurl_source: declared
  description: The Models API from OperatorNest — 1 operation(s) for models.
  name: OperatorNest Models API
  slug: operatornest-com-models-api
- baseURL: https://operatornest.com
  baseurl_source: declared
  description: The Tools API from OperatorNest — 3 operation(s) for tools.
  name: OperatorNest Tools API
  slug: operatornest-com-tools-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/operatornest-com/agentic-access/operatornest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/operatornest-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/operatornest-com/rules/operatornest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/operatornest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/operatornest-com/json-ld/operatornest-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/operatornest-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/operatornest-com/vocabulary/operatornest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/operatornest-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/operatornest-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/operatornest-com/data-model/operatornest-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/operatornest-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/operatornest-com/errors/operatornest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/operatornest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/operatornest-com/conformance/operatornest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/operatornest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/operatornest-com/llms/operatornest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/operatornest-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/operatornest-com/mcp/operatornest-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/operatornest-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/operatornest-com/well-known/operatornest-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/operatornest-com-security.txt
- group: agent
  href: https://artifacts.apis.io/operatornest-com/well-known/operatornest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/operatornest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/operatornest-com/hosts/operatornest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/operatornest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/operatornest-com/vendors/operatornest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/operatornest-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://operatornest.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://operatornest.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OperatorNest
- group: auth
  href: https://artifacts.apis.io/operatornest-com/security/operatornest-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/operatornest-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/operatornest-com/security/operatornest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/operatornest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://operatornest.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://operatornest.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://operatornest.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://operatornest.com/blog
created: '2026-11-20'
description: OperatorNest provides a 24/7 AI operator platform that works on any major model, allowing users to hand off tasks from chat, email, or the web. It operates independently, letting users bring their own API keys and approvals, ensuring data privacy and control. The service runs continuously in the cloud, offering scheduling, research, drafting, and execution capabilities while maintaining transparent receipts for all actions.
image: https://operatornest.com/og/default.png
json_schemas:
- name: ai-api-cost-calculator-input
  property_count: 7
  slug: operatornest-com-ai-api-cost-calculator-input
- name: ai-api-cost-calculator-result
  property_count: 7
  slug: operatornest-com-ai-api-cost-calculator-result
- name: meeting-time-zone-planner-result
  property_count: 9
  slug: operatornest-com-meeting-time-zone-planner-result
- name: ModelSnapshot
  property_count: 6
  slug: operatornest-com-model-snapshot
- name: recurring-task-planner-input
  property_count: 2
  slug: operatornest-com-recurring-task-planner-input
- name: recurring-task-planner-result
  property_count: 9
  slug: operatornest-com-recurring-task-planner-result
jsonld:
- class_count: 8
  name: Operatornest Com Context
  property_count: 31
  slug: operatornest-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at operatornest.com.
  name: OperatorNest MCP Server
  slug: operatornest-com-mcp-yml
modified: '2026-11-20'
name: OperatorNest
nav: Providers
network: true
overview: 'OperatorNest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Models API and Tools API. Tagged areas include Artificial Intelligence, Automation, Software-as-a-Service, Productivity, and Operator Nest.


  The OperatorNest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OperatorNest''s developer surface includes engineering blog and 22 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: OperatorNest API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: operatornest-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 8.6
    discoverability: 86.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OperatorNest Domain Security
  slug: operatornest-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OperatorNest Vulnerability Disclosure
  slug: operatornest-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: operatornest-com
tags:
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Productivity
- Operator Nest
website: https://operatornest.com/
---
