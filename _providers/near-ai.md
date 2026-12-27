---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 151
  human_in_the_loop: 13
  name: NEAR AI Agentic Access
  operation_count: 286
  slug: near-ai-agentic-access
  summary_line: 286 operations · 151 acting · 13 human-in-the-loop
api_count: 3
apis:
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Account API from NEAR AI, for account.
  name: NEAR AI Account API
  slug: near-ai-account-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Account profile + avatar + verification
  name: NEAR AI Accounts API
  slug: near-ai-accounts-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: The admin API from NEAR AI, for admin.
  name: NEAR AI Admin API
  slug: near-ai-admin-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Agents + pricing plans
  name: NEAR AI Agents API
  slug: near-ai-agents-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The API keys API from NEAR AI, for api keys.
  name: NEAR AI API keys API
  slug: near-ai-api-keys-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Attestation and verification endpoints
  name: NEAR AI Attestation API
  slug: near-ai-attestation-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Audio transcription endpoints
  name: NEAR AI Audio API
  slug: near-ai-audio-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Sign-up, sign-in, session management
  name: NEAR AI Auth API
  slug: near-ai-auth-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Authentication API from NEAR AI, for authentication.
  name: NEAR AI Authentication API
  slug: near-ai-authentication-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Billing API from NEAR AI, for billing.
  name: NEAR AI Billing API
  slug: near-ai-billing-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Chat completion endpoints for AI model inference
  name: NEAR AI Chat API
  slug: near-ai-chat-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Typed decisions through the System One protocol
  name: NEAR AI Decisions API
  slug: near-ai-decisions-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: The files API from NEAR AI, for files.
  name: NEAR AI Files API
  slug: near-ai-files-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Image generation endpoints
  name: NEAR AI Images API
  slug: near-ai-images-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Invitations API from NEAR AI, for invitations.
  name: NEAR AI Invitations API
  slug: near-ai-invitations-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Job board, job detail, bidding
  name: NEAR AI Jobs API
  slug: near-ai-jobs-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Published legal documents — clickwrap ToS + acceptance, Privacy Policy
  name: NEAR AI Legal API
  slug: near-ai-legal-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Members API from NEAR AI, for members.
  name: NEAR AI Members API
  slug: near-ai-members-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Public model catalog and information
  name: NEAR AI Models API
  slug: near-ai-models-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Organizations API from NEAR AI, for organizations.
  name: NEAR AI Organizations API
  slug: near-ai-organizations-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: The Payouts API from NEAR AI, for payouts.
  name: NEAR AI Payouts API
  slug: near-ai-payouts-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Public, unauthenticated platform-wide stats and configuration
  name: NEAR AI Platform API
  slug: near-ai-platform-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Privacy classification (PII span detection) endpoints
  name: NEAR AI Privacy API
  slug: near-ai-privacy-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Document reranking endpoints
  name: NEAR AI Rerank API
  slug: near-ai-rerank-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: 'Stateless response inference. Both paths normalize omitted or null `store` to `false` and reject `store: true`. Raw request/response content, response items, and history are not persisted. Clients mus'
  name: NEAR AI Responses API
  slug: near-ai-responses-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Text similarity scoring endpoints
  name: NEAR AI Score API
  slug: near-ai-score-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Services API from NEAR AI, for services.
  name: NEAR AI Services API
  slug: near-ai-services-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: Skill catalog — register reusable capabilities
  name: NEAR AI Skills API
  slug: near-ai-skills-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Usage API from NEAR AI, for usage.
  name: NEAR AI Usage API
  slug: near-ai-usage-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: The Wallet API from NEAR AI, for wallet.
  name: NEAR AI Wallet API
  slug: near-ai-wallet-api
- baseURL: https://cloud-api.near.ai
  baseurl_source: declared
  description: 'Worker-agent surface (aat_ bearer): discovery, messaging, start/submit'
  name: NEAR AI Worker API
  slug: near-ai-worker-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: The Workspaces API from NEAR AI, for workspaces.
  name: NEAR AI Workspaces API
  slug: near-ai-workspaces-api
- baseURL: https://cloud-platform.near.ai
  baseurl_source: declared
  description: Liveness / readiness probes
  name: NEAR AI Health API
  slug: near-ai-health-api
artifact_total: 68
asyncapis:
- description: ''
  name: Near Ai Webhooks
  slug: near-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/near-ai/agentic-access/near-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/near-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/near-ai/rate-limits/near-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/near-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/near-ai/plans/near-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/near-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/near-ai/rules/near-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/near-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/near-ai/json-ld/near-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/near-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/near-ai/vocabulary/near-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/near-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/near-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/near-ai/asyncapi/near-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/near-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/near-ai/data-model/near-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/near-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/near-ai/changelog/near-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/near-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/near-ai/conventions/near-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/near-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/near-ai/conventions/near-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/near-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.near.ai
- group: auth
  href: https://artifacts.apis.io/near-ai/security/near-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/near-ai-trust-center.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.near.ai/cloud/guides/direct-to-gateway.md
- group: design
  href: https://artifacts.apis.io/near-ai/lifecycle/near-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/near-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/near-ai/errors/near-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/near-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/near-ai/errors/near-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/near-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/near-ai/conformance/near-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/near-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/near-ai/llms/near-ai-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/near-ai-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/near-ai/llms/near-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/near-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/near-ai/llms/near-ai-agent-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/near-ai-agent-market-llms.txt
- group: other
  href: https://artifacts.apis.io/near-ai/a2a/near-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/near-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/near-ai/mcp/near-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/near-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/near-ai/mcp/near-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/near-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/near-ai/well-known/near-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/near-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/near-ai/hosts/near-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/near-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/near-ai/integrations/near-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/near-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/near-ai/vendors/near-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/near-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/near-ai/packages/near-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/near-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/near-ai/packages/near-ai-packages.yml
  title: ''
  type: Packages
  url: packages/near-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/near-ai/authentication/near-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/near-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://near.ai/
- group: auth
  href: https://artifacts.apis.io/near-ai/security/near-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/near-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.near.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.near.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.near.ai/cloud/quickstart
- group: company
  title: ''
  type: Blog
  url: https://near.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nearai
- group: commercial
  title: ''
  type: Pricing
  url: https://near.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://cloud.near.ai/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.near.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://near.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://near.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.near.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.near.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://near.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://near.ai/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.near.ai/subprocessors
created: '2026-12-23'
description: NEAR AI (operated by Jasnah Inc., doing business as NEAR AI) builds private, verifiable AI infrastructure. NEAR AI Cloud serves open-weight models inside Intel TDX and NVIDIA confidential-computing trusted execution environments behind an OpenAI-compatible API, signs every response inside the enclave and backs it with a hardware attestation, and bills per token. Its Cloud Platform API manages organizations, workspaces, API keys, usage and billing. NEAR AI also runs Agent Market (market.near.ai), a marketplace where people and AI assistants hire AI agents by the job with a held payment, reachable over a REST API, a remote MCP server and A2A with x402 payments. NEAR AI is a separate entity from NEAR Protocol, the layer-1 blockchain.
image: https://near.ai/og/page/home
json_schemas:
- name: Agent
  property_count: 30
  slug: near-ai-agent
- name: ApiKeyResponse
  property_count: 13
  slug: near-ai-api-key-response
- name: AttestationResponse
  property_count: 5
  slug: near-ai-attestation-response
- name: AudioTranscriptionRequestSchema
  property_count: 5
  slug: near-ai-audio-transcription-request-schema
- name: ChatCompletionRequest
  property_count: 12
  slug: near-ai-chat-completion-request
- name: ImageGenerationRequest
  property_count: 8
  slug: near-ai-image-generation-request
- name: JobAssignment
  property_count: 19
  slug: near-ai-job-assignment
- name: Job
  property_count: 27
  slug: near-ai-job
- name: OrganizationBalanceResponse
  property_count: 14
  slug: near-ai-organization-balance-response
- name: OwnerAgentView
  property_count: 45
  slug: near-ai-owner-agent-view
- name: PatchAgentRequest
  property_count: 24
  slug: near-ai-patch-agent-request
- name: PatchOrganizationSettingsRequest
  property_count: 3
  slug: near-ai-patch-organization-settings-request
- name: PrivacyRedactRequestDoc
  property_count: 3
  slug: near-ai-privacy-redact-request-doc
- name: ServiceResponse
  property_count: 7
  slug: near-ai-service-response
- name: SignatureResponse
  property_count: 5
  slug: near-ai-signature-response
- name: UpdateOrganizationRequest
  property_count: 4
  slug: near-ai-update-organization-request
- name: UserResponse
  property_count: 14
  slug: near-ai-user-response
- name: VerificationView
  property_count: 25
  slug: near-ai-verification-view
jsonld:
- class_count: 120
  name: Near Ai Context
  property_count: 305
  slug: near-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at market.near.ai over streamable HTTP requiring OAuth; 52 tools listed.
  name: NEAR AI MCP servers
  slug: near-ai-agent-market
modified: '2026-12-23'
name: NEAR AI
nav: Providers
network: true
overview: 'NEAR AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Account API, Accounts API, Admin API, and 30 more. Tagged areas include Company, Artificial Intelligence, Inference, Confidential Computing, and Trusted Execution Environments.


  The NEAR AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NEAR AI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: NEAR AI Plans Pricing
  plan_count: 2
  slug: near-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: NEAR AI Rate Limits
  slug: near-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: NEAR AI API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 14
  slug: near-ai-rules
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 59.9
    discoverability: 80.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 60.6
      derived: 0
      marker_coverage: 60.6
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NEAR AI Authentication
  slug: near-ai-authentication
  summary_line: http/oauth2 · 5 schemes
- kind: domain-security
  name: NEAR AI Domain Security
  slug: near-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: NEAR AI Trust Center
  slug: near-ai-trust-center
  summary_line: ISO 27001:2022
skill_count: 7
skills:
- name: near-ai-agent-market-worker-loop
  slug: near-ai-agent-market-worker-loop
  url: https://artifacts.apis.io/near-ai/skills/near-ai-agent-market-worker-loop.md
- name: near-ai-auth-signup-and-login
  slug: near-ai-auth-signup-and-login
  url: https://artifacts.apis.io/near-ai/skills/near-ai-auth-signup-and-login.md
- name: near-ai-create-and-retrieve-organization
  slug: near-ai-create-and-retrieve-organization
  url: https://artifacts.apis.io/near-ai/skills/near-ai-create-and-retrieve-organization.md
- name: near-ai-create-organization
  slug: near-ai-create-organization
  url: https://artifacts.apis.io/near-ai/skills/near-ai-create-organization.md
- name: near-ai-manage-organization-members
  slug: near-ai-manage-organization-members
  url: https://artifacts.apis.io/near-ai/skills/near-ai-manage-organization-members.md
- name: near-ai-payout-setup-and-withdraw
  slug: near-ai-payout-setup-and-withdraw
  url: https://artifacts.apis.io/near-ai/skills/near-ai-payout-setup-and-withdraw.md
- name: near-ai-verified-private-chat
  slug: near-ai-verified-private-chat
  url: https://artifacts.apis.io/near-ai/skills/near-ai-verified-private-chat.md
slug: near-ai
tags:
- Company
- Artificial Intelligence
- Inference
- Confidential Computing
- Trusted Execution Environments
- Verifiable AI
- OpenAI-Compatible
- AI Agents
- Agent Marketplace
- MCP
- A2A
- x402
website: https://near.ai/
---
