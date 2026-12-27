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
  band: agent-native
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
    idempotency: verified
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
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ShopSafe Agentic Access
  operation_count: 7
  slug: shopsafe-com-au-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://shopsafe.com.au
  baseurl_source: declared
  description: The Agent verification API from ShopSafe — 7 operation(s) for agent verification.
  name: ShopSafe Agent verification API
  slug: shopsafe-com-au-agent-verification-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/shopsafe-com-au/agentic-access/shopsafe-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopsafe-com-au-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/rules/shopsafe-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/shopsafe-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/json-ld/shopsafe-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopsafe-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/vocabulary/shopsafe-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopsafe-com-au-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shopsafe-com-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/data-model/shopsafe-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopsafe-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/conventions/shopsafe-com-au-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shopsafe-com-au-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/conventions/shopsafe-com-au-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopsafe-com-au-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/errors/shopsafe-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopsafe-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopsafe-com-au/conformance/shopsafe-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopsafe-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopsafe-com-au/llms/shopsafe-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopsafe-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/shopsafe-com-au/mcp/shopsafe-com-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shopsafe-com-au-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shopsafe-com-au/well-known/shopsafe-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopsafe-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopsafe-com-au/hosts/shopsafe-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopsafe-com-au-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shopsafe-com-au/authentication/shopsafe-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopsafe-com-au-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shopsafe-com-au/security/shopsafe-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopsafe-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopsafe.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://shopsafe.com.au/developers
- group: docs
  title: ''
  type: APIReference
  url: https://shopsafe.com.au/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://shopsafe.com.au/api/v1/docs
- group: start
  title: ''
  type: SignUp
  url: https://shopsafe.com.au/portal/agents
created: '2026-11-24'
description: ShopSafe provides deterministic URL verification services for agents, offering REST and MCP interfaces that deliver structured risk assessments, coverage gaps, and cost controls. The platform checks public DNS, HTTPS transport, and URL reputation using Google Web Risk, presenting results with exact URLs, timestamps, and expiry. It includes pricing details, free daily quota, and prepaid options, targeting developers and brands needing quick safety checks for web resources.
json_schemas:
- name: BatchRequest
  property_count: 4
  slug: shopsafe-com-au-batch-request
- name: BatchResponse
  property_count: 15
  slug: shopsafe-com-au-batch-response
- name: UsageResponse
  property_count: 15
  slug: shopsafe-com-au-usage-response
- name: VerificationAccount
  property_count: 12
  slug: shopsafe-com-au-verification-account
- name: VerificationRequest
  property_count: 4
  slug: shopsafe-com-au-verification-request
- name: VerificationResponse
  property_count: 11
  slug: shopsafe-com-au-verification-response
jsonld:
- class_count: 19
  name: Shopsafe Com Au Context
  property_count: 124
  slug: shopsafe-com-au-context
layout: provider
mcp_servers:
- description: Remote MCP server at shopsafe.com.au requiring an API key.
  name: ShopSafe MCP Server
  slug: shopsafe-com-au-mcp-yml
modified: '2026-11-24'
name: ShopSafe
nav: Providers
network: true
overview: 'ShopSafe publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent verification API. Tagged areas include Brand Protection, Cybersecurity, and Monitoring.


  The ShopSafe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShopSafe''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, and 16 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ShopSafe API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 2
  slug: shopsafe-com-au-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.3
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 41.3
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ShopSafe Authentication
  slug: shopsafe-com-au-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ShopSafe Domain Security
  slug: shopsafe-com-au-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: shopsafe-com-au-verify-single-url
  slug: shopsafe-com-au-verify-single-url
  url: https://artifacts.apis.io/shopsafe-com-au/skills/shopsafe-com-au-verify-single-url.md
slug: shopsafe-com-au
tags:
- Brand Protection
- Cybersecurity
- Monitoring
website: https://shopsafe.com.au/
---
