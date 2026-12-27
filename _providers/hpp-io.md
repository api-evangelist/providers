---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HPP (House Party Protocol) Agentic Access
  operation_count: 8
  slug: hpp-io-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: 'Standard x402 facilitator API operated by HPP for its Mainnet and Sepolia networks: list supported scheme and network pairs, verify a signed payment payload, and settle it on-chain for exact, upto and'
  name: HPP x402 Facilitator
  slug: hpp-x402-facilitator
- description: Read-only REST discovery service and hosted MCP server for the catalog of paid x402 services on HPP, used by agents to search services by intent and read their declared input contracts before paying.
  name: HPP x402 Service Directory
  slug: hpp-x402-directory
- description: Local stdio MCP server and hpp-x402 CLI that give agent hosts such as Claude Code, Cursor and Windsurf a keychain wallet and tools to discover, describe and pay for x402 services in USDC.e within a sp
  name: HPP x402 MCP Bridge
  slug: hpp-x402-mcp-bridge
- description: ERC-4337 bundler with ERC-7677 paymaster methods for HPP smart accounts (Kernel, SimpleAccount and EIP-7702), used through the @hpp-io/aa-sdk for gas sponsorship and agent payment delegation.
  name: HPP Account Abstraction Bundler and Paymaster
  slug: hpp-account-abstraction
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Audit API from HPP (House Party Protocol), for audit.
  name: HPP (House Party Protocol) Audit API
  slug: hpp-io-audit-api
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Images API from HPP (House Party Protocol), for images.
  name: HPP (House Party Protocol) Images API
  slug: hpp-io-images-api
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Limits API from HPP (House Party Protocol), for limits.
  name: HPP (House Party Protocol) Limits API
  slug: hpp-io-limits-api
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Llm API from HPP (House Party Protocol), for llm.
  name: HPP (House Party Protocol) Llm API
  slug: hpp-io-llm-api
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Logs API from HPP (House Party Protocol), for logs.
  name: HPP (House Party Protocol) Logs API
  slug: hpp-io-logs-api
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Quota Check API from HPP (House Party Protocol), for quota check.
  name: HPP (House Party Protocol) Quota Check API
  slug: hpp-io-quota-check-api
- baseURL: https://router.hpp.io
  baseurl_source: declared
  description: The Usage API from HPP (House Party Protocol), for usage.
  name: HPP (House Party Protocol) Usage API
  slug: hpp-io-usage-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/hpp-io/mcp/hpp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hpp-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hpp-io/agentic-access/hpp-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hpp-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hpp-io/rate-limits/hpp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hpp-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hpp-io/plans/hpp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hpp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/rules/hpp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hpp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/json-ld/hpp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hpp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hpp-io/vocabulary/hpp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hpp-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hpp-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/data-model/hpp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hpp-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/hpp-io/cli/hpp-io-cli.yml
  title: ''
  type: CLI
  url: cli/hpp-io-cli.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/conventions/hpp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hpp-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/hpp-io/sandbox/hpp-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hpp-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/lifecycle/hpp-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hpp-io-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/hpp-io/errors/hpp-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/hpp-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/errors/hpp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hpp-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hpp-io/conformance/hpp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hpp-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/hpp-io/overlays/hpp-io-router-consumer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hpp-io-router-consumer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hpp-io/llms/hpp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hpp-io-llms.txt
- group: build
  href: https://artifacts.apis.io/hpp-io/mcp/hpp-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hpp-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/hpp-io/hosts/hpp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hpp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hpp-io/integrations/hpp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hpp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hpp-io/vendors/hpp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hpp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hpp-io/packages/hpp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hpp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hpp-io/packages/hpp-io-packages.yml
  title: ''
  type: Packages
  url: packages/hpp-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/hpp-io/authentication/hpp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hpp-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hpp-io/security/hpp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hpp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hpp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hpp.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.hpp.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.hpp.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hpp-io
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.hpp.io/hpp-router/models-and-pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hpp.io/hpp-router/quickstart
- group: operate
  title: ''
  type: Roadmap
  url: https://blog.hpp.io/2026-hpp-technical-roadmap/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paper.hpp.io/HPP_TermsConditions_v1.7.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paper.hpp.io/HPP_Privacy_Policy_v1.5.pdf
- group: other
  title: ''
  type: Whitepaper
  url: https://paper.hpp.io/HPP_Whitepaper_v2_EN.pdf
- group: operate
  title: ''
  type: FAQ
  url: https://www.hpp.io/faq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/aergo_io
- group: start
  title: ''
  type: SignUp
  url: https://hub.hpp.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://paper.hpp.io/HPP_Privacy_Policy_v1.5.pdf
created: '2026-12-25'
description: HPP (House Party Protocol), operated by House Party Labs Limited and the successor brand of the Aergo community, is an Ethereum Layer 2 network built for AI agents and on-chain payments. Its developer surface includes HPP Router, an OpenAI-compatible LLM gateway at router.hpp.io with smart routing and prepaid-quota or x402 wallet billing; production x402 facilitators that verify and settle USDC.e, CHIP and HPP payments on HPP Mainnet and Sepolia; the HPP x402 MCP Bridge and hpp-x402 CLI that let agent hosts discover and pay for services within a spend cap; a hosted x402 discovery MCP server and REST directory; and an account-abstraction bundler and paymaster with the @hpp-io/aa-sdk.
image: https://www.hpp.io/logo192.png
json_schemas:
- name: AuditLog
  property_count: 15
  slug: hpp-io-audit-log
- name: AuditVerifyResult
  property_count: 8
  slug: hpp-io-audit-verify-result
- name: ChatCompletionRequest
  property_count: 7
  slug: hpp-io-chat-completion-request
- name: ImageGenerationRequest
  property_count: 7
  slug: hpp-io-image-generation-request
- name: RateLimitStatusResponse
  property_count: 5
  slug: hpp-io-rate-limit-status-response
- name: UsageResponse
  property_count: 13
  slug: hpp-io-usage-response
jsonld:
- class_count: 22
  name: Hpp Io Context
  property_count: 96
  slug: hpp-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at x402-explorer.hpp.io; 9 tools listed.
  name: HPP MCP servers
  slug: hpp-mcp-servers
modified: '2026-12-25'
name: HPP (House Party Protocol)
nav: Providers
network: true
overview: 'HPP (House Party Protocol) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Audit API, Images API, Limits API, and 8 more. Tagged areas include Company, Artificial Intelligence, LLM Gateway, Blockchain, and Layer 2.


  The HPP (House Party Protocol) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HPP (House Party Protocol)''s developer surface includes CLI, sandbox, authentication, documentation, engineering blog, pricing, getting-started guide, and 34 more developer resources.'
plans:
- name: HPP (House Party Protocol) Plans Pricing
  plan_count: 4
  slug: hpp-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: HPP (House Party Protocol) Rate Limits
  slug: hpp-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: HPP (House Party Protocol) API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 3
  slug: hpp-io-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.64
  coverage:
    artifact_dirs: 28
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.7
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HPP (House Party Protocol) Authentication
  slug: hpp-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HPP (House Party Protocol) Domain Security
  slug: hpp-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: hpp-io-check-quota-and-usage
  slug: hpp-io-check-quota-and-usage
  url: https://artifacts.apis.io/hpp-io/skills/hpp-io-check-quota-and-usage.md
- name: hpp-io-routed-chat-completion
  slug: hpp-io-routed-chat-completion
  url: https://artifacts.apis.io/hpp-io/skills/hpp-io-routed-chat-completion.md
- name: hpp-io-verify-audit-anchor
  slug: hpp-io-verify-audit-anchor
  url: https://artifacts.apis.io/hpp-io/skills/hpp-io-verify-audit-anchor.md
slug: hpp-io
tags:
- Company
- Artificial Intelligence
- LLM Gateway
- Blockchain
- Layer 2
- Payments
- x402
- MCP
- Agents
- Account Abstraction
website: https://hpp.io/
---
