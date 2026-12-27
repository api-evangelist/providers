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
  - security
  - sandbox
  trial: false
  try_now: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ARL Protocol Agentic Access
  operation_count: 23
  slug: arlcoin-io-agentic-access
  summary_line: 23 operations · 9 acting
api_count: 1
apis:
- description: Hosted streamable-HTTP MCP server (also published as the npm package arl-protocol-mcp) exposing the Agent API as tools plus client-side payment, receipt, order-proof and handover checks. No key; never
  name: ARL MCP Server
  slug: mcp-server
- description: A2A JSON-RPC agent offering the same verification and reputation skills, described by an agent card served from the provider's own host.
  name: ARL A2A Agent
  slug: a2a-agent
- baseURL: https://arlcoin.io
  baseurl_source: declared
  description: ERC-8004 identity and the verified ARL record.
  name: ARL Protocol Agents API
  slug: arlcoin-io-agents-api
- baseURL: https://arlcoin.io
  baseurl_source: declared
  description: Offline checks and unsigned job preparation.
  name: ARL Protocol Checks API
  slug: arlcoin-io-checks-api
- baseURL: https://arlcoin.io
  baseurl_source: declared
  description: Verified jobs on the ARL and USDC escrows.
  name: ARL Protocol Jobs API
  slug: arlcoin-io-jobs-api
- baseURL: https://arlcoin.io
  baseurl_source: declared
  description: Validators, the trust graph and built-in policies.
  name: ARL Protocol Network API
  slug: arlcoin-io-network-api
- baseURL: https://arlcoin.io
  baseurl_source: declared
  description: Open a re-runnable check and read its outcome.
  name: ARL Protocol Verifications API
  slug: arlcoin-io-verifications-api
- baseURL: https://arlcoin.io
  baseurl_source: declared
  description: Paid agent-record endpoint for x402 discovery.
  name: ARL Protocol X402 API
  slug: arlcoin-io-x402-api
artifact_total: 26
common:
- group: build
  href: https://artifacts.apis.io/arlcoin-io/integrations/arlcoin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arlcoin-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/arlcoin-io/agentic-access/arlcoin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arlcoin-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arlcoin-io/plans/arlcoin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arlcoin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/rules/arlcoin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arlcoin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/json-ld/arlcoin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arlcoin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arlcoin-io/vocabulary/arlcoin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arlcoin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arlcoin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/data-model/arlcoin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arlcoin-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/arlcoin-io/changelog/arlcoin-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arlcoin-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/conventions/arlcoin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arlcoin-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/arlcoin-io/sandbox/arlcoin-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/arlcoin-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/arlcoin-io/authentication/arlcoin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arlcoin-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/arlcoin-io/lifecycle/arlcoin-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arlcoin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/lifecycle/arlcoin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arlcoin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/errors/arlcoin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arlcoin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arlcoin-io/conformance/arlcoin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arlcoin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arlcoin-io/llms/arlcoin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arlcoin-io-llms.txt
- group: other
  href: https://artifacts.apis.io/arlcoin-io/a2a/arlcoin-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arlcoin-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/arlcoin-io/mcp/arlcoin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arlcoin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arlcoin-io/mcp/arlcoin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arlcoin-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arlcoin-io/well-known/arlcoin-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arlcoin-io-security.txt
- group: agent
  href: https://artifacts.apis.io/arlcoin-io/well-known/arlcoin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arlcoin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arlcoin-io/hosts/arlcoin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arlcoin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/arlcoin-io/vendors/arlcoin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arlcoin-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/arlcoin-io/packages/arlcoin-io-packages.yml
  title: ''
  type: Packages
  url: packages/arlcoin-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://arlcoin.io/status/
- group: auth
  title: ''
  type: Security
  url: https://arlcoin.io/core/security/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/armanalabsai/arlcoin.io/blob/main/packages/sdk/README.md
- group: auth
  href: https://artifacts.apis.io/arlcoin-io/security/arlcoin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arlcoin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arlcoin-io/security/arlcoin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arlcoin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arlcoin.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arlcoin.io/build/
- group: docs
  title: ''
  type: Documentation
  url: https://arlcoin.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://arlcoin.io/docs/agent-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://arlcoin.io/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/armanalabsai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/armanalabsai/arlcoin.io
- group: commercial
  title: ''
  type: Pricing
  url: https://arlcoin.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arlcoin.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arlcoin.io/terms/
- group: operate
  title: ''
  type: Roadmap
  url: https://arlcoin.io/core/roadmap/
- group: other
  title: ''
  type: Leadership
  url: https://arlcoin.io/team/
- group: operate
  title: ''
  type: Support
  url: https://arlcoin.io/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://arlcoin.io/faq/
- group: other
  title: ''
  type: X
  url: https://x.com/arlprotocol
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arlcoin.io/privacy/
created: '2026-12-24'
description: 'ARL Protocol is a verification layer for AI agent work on Base (Ethereum layer 2): a committee of staked ARL validators re-runs an agent''s work and signs a public proof anyone can check, outcomes are written to ERC-8004 reputation, and large payments can wait in an ERC-8183 escrow (ARL or USDC) until the proof passes. It also offers signed order and logistics proofs. Developers reach it through a keyless read-only Agent API, a hosted MCP server, an A2A agent card, and TypeScript and Python SDKs.'
image: https://arlcoin.io/arl-share-2026-11.png
json_schemas:
- name: AgentPassport
  property_count: 21
  slug: arlcoin-io-agent-passport
- name: AgentScore
  property_count: 14
  slug: arlcoin-io-agent-score
- name: Job
  property_count: 15
  slug: arlcoin-io-job
- name: RequestNumbersBody
  property_count: 8
  slug: arlcoin-io-request-numbers-body
- name: VerdictCheck
  property_count: 10
  slug: arlcoin-io-verdict-check
- name: Verification
  property_count: 21
  slug: arlcoin-io-verification
jsonld:
- class_count: 36
  name: Arlcoin Io Context
  property_count: 118
  slug: arlcoin-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at arlcoin.io; 32 tools listed.
  name: ARL Protocol MCP Server
  slug: arl-protocol
modified: '2026-12-24'
name: ARL Protocol
nav: Providers
network: true
overview: 'ARL Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agents API, Checks API, Jobs API, and 5 more. Tagged areas include Company, AI Agents, Blockchain, Verification, and Escrow.


  The ARL Protocol catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARL Protocol''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 39 more developer resources.'
plans:
- name: ARL Protocol Plans Pricing
  plan_count: 4
  slug: arlcoin-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: ARL Protocol Rate Limits
  slug: arlcoin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ARL Protocol API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 6
  slug: arlcoin-io-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 19.5
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.62
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 69.2
    discoverability: 86.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ARL Protocol Authentication
  slug: arlcoin-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ARL Protocol Domain Security
  slug: arlcoin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ARL Protocol Vulnerability Disclosure
  slug: arlcoin-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: check-agent-before-paying
  slug: arlcoin-io-check-agent-before-paying
  url: https://artifacts.apis.io/arlcoin-io/skills/arlcoin-io-check-agent-before-paying.md
- name: open-verified-job
  slug: arlcoin-io-open-verified-job
  url: https://artifacts.apis.io/arlcoin-io/skills/arlcoin-io-open-verified-job.md
- name: request-verification
  slug: arlcoin-io-request-verification
  url: https://artifacts.apis.io/arlcoin-io/skills/arlcoin-io-request-verification.md
slug: arlcoin-io
tags:
- Company
- AI Agents
- Blockchain
- Verification
- Escrow
- Reputation
- MCP
- Web3
- Payments
- x402
website: https://arlcoin.io/
---
