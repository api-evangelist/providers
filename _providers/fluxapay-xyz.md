---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: FluxA Agentic Access
  operation_count: 13
  slug: fluxapay-xyz-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- description: API for FluxA wallet operations, as documented in the HTTP API guide.
  name: FluxA Wallet API
  slug: fluxa-wallet-api
- baseURL: https://agentmarket.fluxapay.xyz
  baseurl_source: declared
  description: Balance of the credential you send.
  name: FluxA Account API
  slug: fluxapay-xyz-account-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Agent API from FluxA, for agent.
  name: FluxA Agent API
  slug: fluxapay-xyz-agent-api
- baseURL: https://agentmarket.fluxapay.xyz
  baseurl_source: declared
  description: The Ask API from FluxA, for ask.
  name: FluxA Ask API
  slug: fluxapay-xyz-ask-api
- baseURL: https://agentmarket.fluxapay.xyz
  baseurl_source: declared
  description: Search the catalog. Free, no credentials.
  name: FluxA Discovery API
  slug: fluxapay-xyz-discovery-api
- baseURL: https://agentmarket.fluxapay.xyz
  baseurl_source: declared
  description: Call LLM models, paid per token from the Balance.
  name: FluxA LLM API
  slug: fluxapay-xyz-llm-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Mandates API from FluxA, for mandates.
  name: FluxA Mandates API
  slug: fluxapay-xyz-mandates-api
- baseURL: https://agentmarket.fluxapay.xyz
  baseurl_source: declared
  description: The Mcp API from FluxA, for mcp.
  name: FluxA MCP API
  slug: fluxapay-xyz-mcp-api
- baseURL: https://agentmarket.fluxapay.xyz
  baseurl_source: declared
  description: Call a listed API, paid per call.
  name: FluxA Paid APIs API
  slug: fluxapay-xyz-paid-apis-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Payment API from FluxA, for payment.
  name: FluxA Payment API
  slug: fluxapay-xyz-payment-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Payment Links API from FluxA, for payment links.
  name: FluxA Payment Links API
  slug: fluxapay-xyz-payment-links-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Payouts API from FluxA, for payouts.
  name: FluxA Payouts API
  slug: fluxapay-xyz-payouts-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Refresh API from FluxA, for refresh.
  name: FluxA Refresh API
  slug: fluxapay-xyz-refresh-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Refundlink API from FluxA, for refundlink.
  name: FluxA Refundlink API
  slug: fluxapay-xyz-refundlink-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Register API from FluxA, for register.
  name: FluxA Register API
  slug: fluxapay-xyz-register-api
- baseURL: https://walletapi.fluxapay.xyz
  baseurl_source: declared
  description: The Verify Vc API from FluxA, for verify vc.
  name: FluxA Verify Vc API
  slug: fluxapay-xyz-verify-vc-api
artifact_total: 43
common:
- group: build
  href: https://artifacts.apis.io/fluxapay-xyz/packages/fluxapay-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/fluxapay-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/fluxapay-xyz/packages/fluxapay-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/fluxapay-xyz-packages.yml
- group: agent
  title: ''
  type: AgentSkill
  url: https://agentmarket.fluxapay.xyz/skill.md
- group: agent
  title: FluxA Agent Wallet skill
  type: AgentSkill
  url: https://fluxapay.xyz/skill.md
- group: build
  title: FluxA AI Wallet MCP
  type: SourceCode
  url: https://github.com/FluxA-Agent-Payment/FluxA-AI-Wallet-MCP
- group: agent
  href: https://artifacts.apis.io/fluxapay-xyz/agentic-access/fluxapay-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluxapay-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/conventions/fluxapay-xyz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fluxapay-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/conventions/fluxapay-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fluxapay-xyz-conventions.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/errors/fluxapay-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluxapay-xyz-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fluxapay-xyz/mcp/fluxapay-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fluxapay-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/fluxapay-xyz/capabilities/fluxapay-xyz-capability-edges.yml
  title: FluxA Business Capability Map
  type: CapabilityMap
  url: capabilities/fluxapay-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fluxapay-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fluxapay-xyz/plans/fluxapay-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxapay-xyz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fluxapay-xyz/changelog/fluxapay-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fluxapay-xyz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fluxapay-xyz/authentication/fluxapay-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluxapay-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/rules/fluxapay-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/fluxapay-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/json-ld/fluxapay-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluxapay-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/vocabulary/fluxapay-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluxapay-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/data-model/fluxapay-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluxapay-xyz-data-model.yml
- group: build
  href: https://artifacts.apis.io/fluxapay-xyz/cli/fluxapay-xyz-cli.yml
  title: ''
  type: CLI
  url: cli/fluxapay-xyz-cli.yml
- group: design
  href: https://artifacts.apis.io/fluxapay-xyz/conformance/fluxapay-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluxapay-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluxapay-xyz/llms/fluxapay-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluxapay-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluxapay-xyz/well-known/fluxapay-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxapay-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxapay-xyz/hosts/fluxapay-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluxapay-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluxapay-xyz/vendors/fluxapay-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluxapay-xyz-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://fluxapay.xyz/playground
- group: auth
  href: https://artifacts.apis.io/fluxapay-xyz/security/fluxapay-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxapay-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxapay.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluxapay.xyz/monetize/
- group: start
  title: ''
  type: Portal
  url: https://agentmarket.fluxapay.xyz/
- group: company
  title: ''
  type: Blog
  url: https://fluxapay.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://fluxapay.xyz/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.fluxapay.xyz/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.fluxapay.xyz/legal/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://fluxapay.xyz/learning
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fluxapay.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fluxapay.xyz/wallet/http-api.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FluxA-Agent-Payment
created: '2026-11-04'
description: FluxA is a payment layer built for proactive AI agents. Its products are AgentWallet (agent spending under the user's control), AgentCard (single-use virtual cards for any online checkout), AgentMarket (paid models, APIs, skills and data for agents) and AgentCharge (services accept instant USDC payments from AI agents), alongside the AEP2 embedded payment protocol. Developers integrate through the wallet HTTP API, the FluxA AI Wallet MCP server (npm @fluxa-pay/fluxa-wallet-mcp) and a published Agent Skill, with spend limits, intent mandates and approval workflows.
json_schemas:
- name: GetApiMandatesAgentMandateidResponse
  property_count: 17
  slug: fluxapay-xyz-get-api-mandates-agent-mandateid-response
- name: GetApiPaymentLinksRefundsRefundidResponse
  property_count: 19
  slug: fluxapay-xyz-get-api-payment-links-refunds-refundid-response
- name: GetApiPaymentLinksRefundsResponse
  property_count: 20
  slug: fluxapay-xyz-get-api-payment-links-refunds-response
- name: GetRefundlinkRefundidResponse
  property_count: 7
  slug: fluxapay-xyz-get-refundlink-refundid-response
- name: PostAgentUpdateRequest
  property_count: 1
  slug: fluxapay-xyz-post-agent-update-request
- name: PostAgentUpdateResponse
  property_count: 3
  slug: fluxapay-xyz-post-agent-update-response
- name: PostAgentVcIssueRequest
  property_count: 3
  slug: fluxapay-xyz-post-agent-vc-issue-request
- name: PostAgentVcIssueResponse
  property_count: 6
  slug: fluxapay-xyz-post-agent-vc-issue-response
- name: PostApiPaymentLinksRefundsInitiateResponse
  property_count: 13
  slug: fluxapay-xyz-post-api-payment-links-refunds-initiate-response
- name: PostApiPaymentPaymentidRequest
  property_count: 18
  slug: fluxapay-xyz-post-api-payment-paymentid-request
- name: PostApiPayoutsRequest
  property_count: 11
  slug: fluxapay-xyz-post-api-payouts-request
- name: PostRefreshRequest
  property_count: 2
  slug: fluxapay-xyz-post-refresh-request
- name: PostRefreshResponse
  property_count: 1
  slug: fluxapay-xyz-post-refresh-response
- name: PostRegisterRequest
  property_count: 2
  slug: fluxapay-xyz-post-register-request
- name: PostRegisterResponse
  property_count: 5
  slug: fluxapay-xyz-post-register-response
- name: PostVerifyVcRequest
  property_count: 3
  slug: fluxapay-xyz-post-verify-vc-request
- name: PostVerifyVcResponse
  property_count: 3
  slug: fluxapay-xyz-post-verify-vc-response
jsonld:
- class_count: 26
  name: Fluxapay Xyz Context
  property_count: 100
  slug: fluxapay-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentmarket.fluxapay.xyz.
  name: FluxA MCP servers
  slug: fluxa-mcp-servers
modified: '2026-12-11'
name: FluxA
nav: Providers
network: true
overview: 'FluxA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Agent API, Ask API, and 13 more. Tagged areas include Company, Payments, Artificial Intelligence, Agents, and Infrastructure.


  The FluxA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FluxA''s developer surface includes changelog, authentication, CLI, sandbox, documentation, developer portal, engineering blog, and 31 more developer resources.'
plans:
- name: FluxA Plans Pricing
  plan_count: 3
  slug: fluxapay-xyz-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: FluxA API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 5
  slug: fluxapay-xyz-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 19.5
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.85
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 44.9
    developer_ergonomics: 85.3
    discoverability: 81.7
    operational_transparency: 19.0
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fluxapay-xyz/fluxapay-xyz-2026-12-08T210146.png
security:
- kind: authentication
  name: FluxA Authentication
  slug: fluxapay-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FluxA Domain Security
  slug: fluxapay-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: fluxa-agentmarket
  slug: fluxapay-xyz-agentmarket
  url: https://artifacts.apis.io/fluxapay-xyz/skills/fluxapay-xyz-agentmarket.md
- name: fluxapay-xyz-fluxa-agent-wallet-skill
  slug: fluxapay-xyz-fluxa-agent-wallet-skill
  url: https://artifacts.apis.io/fluxapay-xyz/skills/fluxapay-xyz-fluxa-agent-wallet-skill.md
- name: fluxapay-xyz-update-and-issue-agent
  slug: fluxapay-xyz-update-and-issue-agent
  url: https://artifacts.apis.io/fluxapay-xyz/skills/fluxapay-xyz-update-and-issue-agent.md
slug: fluxapay-xyz
tags:
- Company
- Payments
- Artificial Intelligence
- Agents
- Infrastructure
website: https://fluxapay.xyz/
---
