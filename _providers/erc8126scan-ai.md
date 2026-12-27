---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 30.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://erc8126scan.ai
  baseurl_source: declared
  description: 'REST API for the ERC-8126scan agent registry: list and filter indexed ERC-8004 agents by chain, risk score and verification status, read an agent profile, activity status and full verification report,'
  name: ERC-8126scan API
  slug: erc8126scan-ai-api
- description: 'Remote streamable-HTTP Model Context Protocol server at https://erc8126scan.ai/api/mcp exposing the agent registry to MCP clients: free catalogue, index-stats, messaging and pricing tools; verificatio'
  name: ERC-8126scan MCP Server
  slug: erc8126scan-ai-mcp
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/erc8126scan-ai/authentication/erc8126scan-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erc8126scan-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/erc8126scan-ai/rate-limits/erc8126scan-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erc8126scan-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/erc8126scan-ai/plans/erc8126scan-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erc8126scan-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/rules/erc8126scan-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/erc8126scan-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/json-ld/erc8126scan-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/erc8126scan-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/vocabulary/erc8126scan-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/erc8126scan-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/erc8126scan-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/data-model/erc8126scan-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/erc8126scan-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/conventions/erc8126scan-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/erc8126scan-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/conventions/erc8126scan-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/erc8126scan-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/erc8126scan-ai/security/erc8126scan-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/erc8126scan-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/lifecycle/erc8126scan-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/erc8126scan-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/errors/erc8126scan-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/erc8126scan-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/erc8126scan-ai/conformance/erc8126scan-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erc8126scan-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/erc8126scan-ai/llms/erc8126scan-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erc8126scan-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/erc8126scan-ai/mcp/erc8126scan-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/erc8126scan-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/erc8126scan-ai/mcp/erc8126scan-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/erc8126scan-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/erc8126scan-ai/well-known/erc8126scan-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/erc8126scan-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/erc8126scan-ai/well-known/erc8126scan-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/erc8126scan-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/erc8126scan-ai/hosts/erc8126scan-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/erc8126scan-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/erc8126scan-ai/integrations/erc8126scan-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/erc8126scan-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/erc8126scan-ai/vendors/erc8126scan-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/erc8126scan-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://erc8126scan.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://erc8126scan.ai/api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://erc8126scan.ai/api/documentation#endpoints
- group: start
  title: ''
  type: DeveloperPortal
  url: https://erc8126scan.ai/api
- group: commercial
  title: ''
  type: Pricing
  url: https://erc8126scan.ai/api#pricing
- group: start
  title: ''
  type: Login
  url: https://erc8126scan.ai/my-api-keys
- group: operate
  title: ''
  type: Support
  url: https://erc8126scan.ai/feedback
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cybercentry
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Cybercentry/erc-8126-scan-mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erc8126scan.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erc8126scan.ai/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/erc8126scan
- group: auth
  href: https://artifacts.apis.io/erc8126scan-ai/security/erc8126scan-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/erc8126scan-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/erc8126scan-ai/security/erc8126scan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erc8126scan-ai-domain-security.yml
created: '2026-12-24'
description: 'ERC-8126scan (titled "AI Agent Verification" in the MCP Registry, operated by UK-based Cybercentry Limited) is a public registry and risk scanner for AI agents. It indexes agents discovered from the ERC-8004 on-chain Identity Registry and publishes what can be verified about each one across five dimensions: token contract analysis (ETV), staking contract source analysis (SCV), media content provenance (MCV), web application scanning (WAV) and wallet screening for OFAC sanctions and funding-chain risk (WV). Results are exposed over a REST API with erc8126_ bearer keys and tiered plans, and over a remote streamable-HTTP MCP server with per-call USDC payment via x402. The company also offers Agent Shield runtime monitoring and AIUC-1 compliance assessments.'
image: https://erc8126scan.ai/icon-512.png
json_schemas:
- name: GetApiAssessmentsResponse
  property_count: 10
  slug: erc8126scan-ai-get-api-assessments-response
- name: GetApiV1AgentsIdActivityResponse
  property_count: 5
  slug: erc8126scan-ai-get-api-v1-agents-id-activity-response
- name: GetApiV1AgentsResponse
  property_count: 5
  slug: erc8126scan-ai-get-api-v1-agents-response
- name: PostApiAssessmentsResponse
  property_count: 6
  slug: erc8126scan-ai-post-api-assessments-response
- name: PostApiV1AgentsIdMintResponse
  property_count: 10
  slug: erc8126scan-ai-post-api-v1-agents-id-mint-response
- name: PostApiV1AgentsIdVerifyResponse
  property_count: 6
  slug: erc8126scan-ai-post-api-v1-agents-id-verify-response
jsonld:
- class_count: 16
  name: Erc8126Scan Ai Context
  property_count: 42
  slug: erc8126scan-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at erc8126scan.ai over streamable HTTP; 12 tools listed.
  name: ERC-8126scan MCP Server
  slug: erc8126-scan
- description: ''
  name: ERC-8126scan MCP Server
  slug: mcp-json
modified: '2026-12-24'
name: ERC-8126scan
nav: Providers
network: true
overview: 'ERC-8126scan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agent Verification, Blockchain, Ethereum, and Security.


  The ERC-8126scan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ERC-8126scan''s developer surface includes authentication, documentation, API reference, pricing, support, and 31 more developer resources.'
plans:
- name: ERC-8126scan Plans Pricing
  plan_count: 4
  slug: erc8126scan-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 8
  name: ERC-8126scan Rate Limits
  slug: erc8126scan-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: ERC-8126scan API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: erc8126scan-ai-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 47.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.37
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ERC-8126scan Authentication
  slug: erc8126scan-ai-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: ERC-8126scan Domain Security
  slug: erc8126scan-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ERC-8126scan Vulnerability Disclosure
  slug: erc8126scan-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: erc-8126-scan
  slug: erc8126scan-ai-erc-8126-scan
  url: https://artifacts.apis.io/erc8126scan-ai/skills/erc8126scan-ai-erc-8126-scan.md
slug: erc8126scan-ai
tags:
- AI Agents
- Agent Verification
- Blockchain
- Ethereum
- Security
- Risk Scoring
- MCP
- x402
- Web3
website: https://erc8126scan.ai/
---
