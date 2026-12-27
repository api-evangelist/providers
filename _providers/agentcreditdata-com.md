---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Agent Credit Bureau Agentic Access
  operation_count: 6
  slug: agentcreditdata-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://agentcreditdata.com
  baseurl_source: declared
  description: The Agent API from Agent Credit Bureau — 4 operation(s) for agent.
  name: Agent Credit Bureau Agent API
  slug: agentcreditdata-com-agent-api
- baseURL: https://agentcreditdata.com
  baseurl_source: declared
  description: The Assess API from Agent Credit Bureau — 1 operation(s) for assess.
  name: Agent Credit Bureau Assess API
  slug: agentcreditdata-com-assess-api
- baseURL: https://agentcreditdata.com
  baseurl_source: declared
  description: The Verify API from Agent Credit Bureau — 1 operation(s) for verify.
  name: Agent Credit Bureau Verify API
  slug: agentcreditdata-com-verify-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/agentcreditdata-com/agentic-access/agentcreditdata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentcreditdata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/agentcreditdata-com/plans/agentcreditdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentcreditdata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentcreditdata-com/rules/agentcreditdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentcreditdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentcreditdata-com/json-ld/agentcreditdata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentcreditdata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentcreditdata-com/vocabulary/agentcreditdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentcreditdata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentcreditdata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentcreditdata-com/data-model/agentcreditdata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentcreditdata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentcreditdata-com/errors/agentcreditdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentcreditdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentcreditdata-com/conformance/agentcreditdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentcreditdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentcreditdata-com/llms/agentcreditdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentcreditdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentcreditdata-com/a2a/agentcreditdata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentcreditdata-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentcreditdata-com/mcp/agentcreditdata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentcreditdata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentcreditdata-com/mcp/agentcreditdata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentcreditdata-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentcreditdata-com/well-known/agentcreditdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentcreditdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentcreditdata-com/hosts/agentcreditdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentcreditdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentcreditdata-com/vendors/agentcreditdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentcreditdata-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentcreditdata.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://agentcreditdata.com/pricing
- group: auth
  href: https://artifacts.apis.io/agentcreditdata-com/authentication/agentcreditdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentcreditdata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentcreditdata-com/security/agentcreditdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentcreditdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentcreditdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agentcreditdata.com/docs
- group: other
  href: https://artifacts.apis.io/agentcreditdata-com/privacy/agentcreditdata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentcreditdata-com-privacy-policy.yml
created: '2026-10-31'
description: Agent Credit Bureau provides AI agents with economic exposure data, offering pricing, methodology, risk disclosure, and evidence infrastructure. It enables agents to assess historical credit obligations, calculate principal‑time exposure, and integrate the OpenAPI specification for automated risk decisions. The service includes public identifiers, detailed credit reports, and exposure assessments, with transparent pricing in USDC and a focus on evidence‑first credit evaluation.
json_schemas:
- name: AgentResponse
  property_count: 4
  slug: agentcreditdata-com-agent-response
- name: AssessResponse
  property_count: 3
  slug: agentcreditdata-com-assess-response
- name: EvidenceResponse
  property_count: 5
  slug: agentcreditdata-com-evidence-response
- name: ObligationsResponse
  property_count: 6
  slug: agentcreditdata-com-obligations-response
- name: ReportSnapshot
  property_count: 15
  slug: agentcreditdata-com-report-snapshot
- name: VerifyRequest
  property_count: 5
  slug: agentcreditdata-com-verify-request
jsonld:
- class_count: 29
  name: Agentcreditdata Com Context
  property_count: 137
  slug: agentcreditdata-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentcreditdata.com.
  name: Agent Credit Bureau MCP Server
  slug: agentcreditdata-com-mcp-yml
modified: '2026-10-31'
name: Agent Credit Bureau
nav: Providers
network: true
overview: 'Agent Credit Bureau publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Assess API, and Verify API. Tagged areas include Company, Finance, Credit, Artificial Intelligence, and Data.


  The Agent Credit Bureau catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Credit Bureau''s developer surface includes pricing, authentication, documentation, and 20 more developer resources.'
plans:
- name: Agent Credit Bureau Plans Pricing
  plan_count: 3
  slug: agentcreditdata-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Agent Credit Bureau API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 1
  slug: agentcreditdata-com-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.94
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 27.2
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentcreditdata-com/agentcreditdata-com-2026-12-08T091617.png
security:
- kind: authentication
  name: Agent Credit Bureau Authentication
  slug: agentcreditdata-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Agent Credit Bureau Domain Security
  slug: agentcreditdata-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: assess-agent-credit-exposure
  slug: assess_agent_credit_exposure
  url: https://artifacts.apis.io/agentcreditdata-com/skills/assess_agent_credit_exposure.md
slug: agentcreditdata-com
tags:
- Company
- Finance
- Credit
- Artificial Intelligence
- Data
website: https://agentcreditdata.com/
---
