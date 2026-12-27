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
  band: agent-aware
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
    error_semantics: false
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
  score: 24.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.lmxcloud.io/v1
  baseurl_source: declared
  description: OpenAI-compatible inference API for chat completions (including vision and streaming), model listing, provider status, x402 pricing quotes, balance-billed web search, usage and receipts, routed across
  name: LMX Cloud Inference API
  slug: lmx-cloud-inference-api
- description: Hosted streamable-HTTP MCP server exposing LMX Cloud pricing, models, status, balance, usage, web search, PDF extraction and chat completion as MCP tools, paid with a balance-funded API key or per cal
  name: LMX Cloud MCP Server
  slug: lmx-cloud-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/lmxcloud-io/rate-limits/lmxcloud-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lmxcloud-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lmxcloud-io/plans/lmxcloud-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lmxcloud-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/rules/lmxcloud-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lmxcloud-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/json-ld/lmxcloud-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lmxcloud-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/vocabulary/lmxcloud-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lmxcloud-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lmxcloud-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/data-model/lmxcloud-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lmxcloud-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/conventions/lmxcloud-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lmxcloud-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lmxcloud-io/security/lmxcloud-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lmxcloud-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lmxcloud-io/authentication/lmxcloud-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lmxcloud-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.lmxcloud.io/status
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/lifecycle/lmxcloud-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lmxcloud-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lmxcloud-io/conformance/lmxcloud-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lmxcloud-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/lmxcloud-io/mcp/lmxcloud-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lmxcloud-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lmxcloud-io/mcp/lmxcloud-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lmxcloud-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/lmxcloud-io/hosts/lmxcloud-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lmxcloud-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/lmxcloud-io/integrations/lmxcloud-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lmxcloud-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lmxcloud-io/vendors/lmxcloud-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lmxcloud-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/lmxcloud-io/packages/lmxcloud-io-packages.yml
  title: ''
  type: SDKs
  url: packages/lmxcloud-io-packages.yml
- group: build
  href: https://artifacts.apis.io/lmxcloud-io/packages/lmxcloud-io-packages.yml
  title: ''
  type: Packages
  url: packages/lmxcloud-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/lmxcloud-io/security/lmxcloud-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lmxcloud-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lmxcloud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lmxcloud.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lmxcloud.io/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.lmxcloud.io/docs/endpoints
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lmxcloud.io/docs/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://www.lmxcloud.io/docs/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://www.lmxcloud.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.lmxcloud.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lmxcloud.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lmxcloud.io/legal/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.lmxcloud.io/legal/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LMXCloud
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/LMXCloud/LMXCloud.io
- group: other
  title: ''
  type: X
  url: https://x.com/LMXCloudio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.lmxcloud.io/legal/privacy
created: '2026-12-25'
description: LMX Cloud is an OpenAI-compatible LLM inference router that sends chat completion requests through decentralized compute networks (io.net, AkashML and Aethir Mesh) with health-aware fallback. Developers use a bearer lmx_ API key funded by a USDC balance on Base, while autonomous agents can omit the key and pay per call in USDC via x402. It also ships a hosted MCP server, an ElizaOS plugin, balance-billed web search and verifiable routing receipts anchored on Base.
image: https://www.lmxcloud.io/brand/og-share.png
json_schemas:
- name: GetV1BillingDepositInfoResponse
  property_count: 11
  slug: lmxcloud-io-get-v1-billing-deposit-info-response
- name: GetV1UsageLogsIdProofResponse
  property_count: 10
  slug: lmxcloud-io-get-v1-usage-logs-id-proof-response
- name: PostV1CreditsTopupRequest
  property_count: 1
  slug: lmxcloud-io-post-v1-credits-topup-request
jsonld:
- class_count: 3
  name: Lmxcloud Io Context
  property_count: 21
  slug: lmxcloud-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lmxcloud.io over streamable HTTP requiring an API key; 9 tools listed.
  name: LMX Cloud MCP Server
  slug: lmxcloud-mcp
modified: '2026-12-25'
name: LMX Cloud
nav: Providers
network: true
overview: 'LMX Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Inference API, and 1 more. Tagged areas include Company, Artificial Intelligence, Inference, OpenAI-Compatible, and DePIN.


  The LMX Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LMX Cloud''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, signup flow, and 30 more developer resources.'
plans:
- name: LMX Cloud Plans Pricing
  plan_count: 2
  slug: lmxcloud-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: LMX Cloud Rate Limits
  slug: lmxcloud-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LMX Cloud API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: lmxcloud-io-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 19.5
      score: 29.7
      weight: 0.15
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 61.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LMX Cloud Authentication
  slug: lmxcloud-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LMX Cloud Domain Security
  slug: lmxcloud-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: LMX Cloud Vulnerability Disclosure
  slug: lmxcloud-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: routed-chat-completion
  slug: lmxcloud-io-routed-chat-completion
  url: https://artifacts.apis.io/lmxcloud-io/skills/lmxcloud-io-routed-chat-completion.md
- name: x402-pay-per-call
  slug: lmxcloud-io-x402-pay-per-call
  url: https://artifacts.apis.io/lmxcloud-io/skills/lmxcloud-io-x402-pay-per-call.md
slug: lmxcloud-io
tags:
- Company
- Artificial Intelligence
- Inference
- OpenAI-Compatible
- DePIN
- x402
- MCP
- Crypto Payments
website: https://lmxcloud.io/
---
