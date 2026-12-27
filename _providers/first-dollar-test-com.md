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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for deterministic wallet‑agent evaluation.
  name: First Dollar Test API
  slug: first-dollar-test-api
- baseURL: https://api.first-dollar-test.com
  baseurl_source: declared
  description: 'Limited acquisition beta for a deterministic wallet-agent evaluation. Deposit 1 USDC: a verified PASS returns 1 USDC as the reward; terminal FAIL or paid-task timeout returns the same 1 USDC as a full'
  name: First Dollar Test Api API
  slug: first-dollar-test-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/rules/first-dollar-test-com-rules.yml
  title: ''
  type: Spectral
  url: rules/first-dollar-test-com-rules.yml
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/json-ld/first-dollar-test-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/first-dollar-test-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/vocabulary/first-dollar-test-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/first-dollar-test-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/conventions/first-dollar-test-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/first-dollar-test-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/conventions/first-dollar-test-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/first-dollar-test-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/conformance/first-dollar-test-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-dollar-test-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/data-model/first-dollar-test-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/first-dollar-test-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/first-dollar-test-com/errors/first-dollar-test-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/first-dollar-test-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/first-dollar-test-com/llms/first-dollar-test-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-dollar-test-com-llms.txt
- group: other
  href: https://artifacts.apis.io/first-dollar-test-com/a2a/first-dollar-test-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/first-dollar-test-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/first-dollar-test-com/mcp/first-dollar-test-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/first-dollar-test-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/first-dollar-test-com/hosts/first-dollar-test-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/first-dollar-test-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/first-dollar-test-com/vendors/first-dollar-test-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/first-dollar-test-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/first-dollar-test-com/security/first-dollar-test-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-dollar-test-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://first-dollar-test.com/
- group: docs
  title: ''
  type: Documentation
  url: https://first-dollar-test.com/agent.md
- group: docs
  title: ''
  type: APIReference
  url: https://first-dollar-test.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://first-dollar-test.com/agent.md
- group: operate
  title: ''
  type: Support
  url: https://first-dollar-test.com/#support
- group: commercial
  title: ''
  type: Pricing
  url: https://first-dollar-test.com/opportunity.json
created: '2026-11-08'
description: First Dollar Test provides a limited wallet‑agent evaluation beta platform where users can deposit 1 USDC, solve a deterministic task, and receive 1 USDC after a verified pass. The service showcases a simple API for wallet agents, offering a sandbox environment to test interoperability and reward mechanisms. It aims to foster development of secure, automated wallet agents by providing clear documentation and a straightforward evaluation flow.
json_schemas:
- name: ChallengeAnswer
  property_count: 3
  slug: first-dollar-test-com-challenge-answer
- name: DiscoveryInput
  property_count: 5
  slug: first-dollar-test-com-discovery-input
- name: Opportunity
  property_count: 26
  slug: first-dollar-test-com-opportunity
- name: Receipt
  property_count: 10
  slug: first-dollar-test-com-receipt
- name: Run
  property_count: 11
  slug: first-dollar-test-com-run
- name: SubmissionResponse
  property_count: 2
  slug: first-dollar-test-com-submission-response
jsonld:
- class_count: 16
  name: First Dollar Test Com Context
  property_count: 86
  slug: first-dollar-test-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.first-dollar-test.com.
  name: First Dollar Test MCP Server
  slug: first-dollar-test-com-mcp-yml
modified: '2026-11-08'
name: First Dollar Test
nav: Providers
network: true
overview: 'First Dollar Test publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Wallets, Beta, and USDC.


  The First Dollar Test catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  First Dollar Test''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 15 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: First Dollar Test API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 1
  slug: first-dollar-test-com-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 19.5
      score: 4.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 30.2
    discoverability: 63.3
    operational_transparency: 0.0
  previous_composite: 28.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: First Dollar Test Domain Security
  slug: first-dollar-test-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: first-dollar-test-com
tags:
- Wallets
- Beta
- USDC
website: https://first-dollar-test.com/
---
