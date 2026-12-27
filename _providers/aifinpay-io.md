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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 5
  name: AiFinPay Agentic Access
  operation_count: 260
  slug: aifinpay-io-agentic-access
  summary_line: 260 operations · 109 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: admin-api router — see backend/routes/admin-api.js
  name: AiFinPay Admin API
  slug: aifinpay-io-admin-api-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: admin router — see backend/routes/admin.js
  name: AiFinPay Admin API
  slug: aifinpay-io-admin-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: admin-views router — see backend/routes/admin-views.js
  name: AiFinPay Admin Views API
  slug: aifinpay-io-admin-views-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: agent-public router — see backend/routes/agent-public.js
  name: AiFinPay Agent Public API
  slug: aifinpay-io-agent-public-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: agent-transactions router — see backend/routes/agent-transactions.js
  name: AiFinPay Agent Transactions API
  slug: aifinpay-io-agent-transactions-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: agents router — see backend/routes/agents.js
  name: AiFinPay Agents API
  slug: aifinpay-io-agents-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  conformant_ops: 1
  description: aifp router — see backend/routes/aifp.js
  name: AiFinPay Aifp API
  slug: aifinpay-io-aifp-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: b2b router — see backend/routes/b2b.js
  name: AiFinPay B2b API
  slug: aifinpay-io-b2b-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: cross-chain router — see backend/routes/cross-chain.js
  name: AiFinPay Cross Chain API
  slug: aifinpay-io-cross-chain-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: dashboard router — see backend/routes/dashboard.js
  name: AiFinPay Dashboard API
  slug: aifinpay-io-dashboard-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  conformant_ops: 0
  description: discovery router — see backend/routes/discovery.js
  name: AiFinPay Discovery API
  slug: aifinpay-io-discovery-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: dns-control router — see backend/routes/dns-control.js
  name: AiFinPay Dns Control API
  slug: aifinpay-io-dns-control-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: founding-offer router — see backend/routes/founding-offer.js
  name: AiFinPay Founding Offer API
  slug: aifinpay-io-founding-offer-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: health router — see backend/routes/health.js
  name: AiFinPay Health API
  slug: aifinpay-io-health-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: internal router — see backend/routes/internal.js
  name: AiFinPay Internal API
  slug: aifinpay-io-internal-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: invoices router — see backend/routes/invoices.js
  name: AiFinPay Invoices API
  slug: aifinpay-io-invoices-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: me-agents router — see backend/routes/me-agents.js
  name: AiFinPay Me Agents API
  slug: aifinpay-io-me-agents-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: me-auth router — see backend/routes/me-auth.js
  name: AiFinPay Me Auth API
  slug: aifinpay-io-me-auth-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: me-merchants router — see backend/routes/me-merchants.js
  name: AiFinPay Me Merchants API
  slug: aifinpay-io-me-merchants-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: merchant-config router — see backend/routes/merchant-config.js
  name: AiFinPay Merchant Config API
  slug: aifinpay-io-merchant-config-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: network-agents router — see backend/routes/network-agents.js
  name: AiFinPay Network Agents API
  slug: aifinpay-io-network-agents-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: network-stats router — see backend/routes/network-stats.js
  name: AiFinPay Network Stats API
  slug: aifinpay-io-network-stats-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: oauth router — see backend/routes/oauth.js
  name: AiFinPay OAuth API
  slug: aifinpay-io-oauth-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: partner-agents router — see backend/routes/partner-agents.js
  name: AiFinPay Partner Agents API
  slug: aifinpay-io-partner-agents-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: partner-applications router — see backend/routes/partner-applications.js
  name: AiFinPay Partner Applications API
  slug: aifinpay-io-partner-applications-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: partner-auth router — see backend/routes/partner-auth.js
  name: AiFinPay Partner Auth API
  slug: aifinpay-io-partner-auth-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: partners router — see backend/routes/partners.js
  name: AiFinPay Partners API
  slug: aifinpay-io-partners-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: passport router — see backend/routes/passport.js
  name: AiFinPay Passport API
  slug: aifinpay-io-passport-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: protocol router — see backend/routes/protocol.js
  name: AiFinPay Protocol API
  slug: aifinpay-io-protocol-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: providers router — see backend/routes/providers.js
  name: AiFinPay Providers API
  slug: aifinpay-io-providers-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: reporting router — see backend/routes/reporting.js
  name: AiFinPay Reporting API
  slug: aifinpay-io-reporting-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: seats router — see backend/routes/seats.js
  name: AiFinPay Seats API
  slug: aifinpay-io-seats-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: settlement router — see backend/routes/settlement.js
  name: AiFinPay Settlement API
  slug: aifinpay-io-settlement-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: site-check router — see backend/routes/site-check.js
  name: AiFinPay Site Check API
  slug: aifinpay-io-site-check-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: telemetry router — see backend/routes/telemetry.js
  name: AiFinPay Telemetry API
  slug: aifinpay-io-telemetry-api
- baseURL: https://api.aifinpay.io
  baseurl_source: declared
  description: webhooks router — see backend/routes/webhooks.js
  name: AiFinPay Webhooks API
  slug: aifinpay-io-webhooks-api
artifact_total: 64
common:
- group: other
  href: https://artifacts.apis.io/aifinpay-io/capabilities/aifinpay-io-capability-edges.yml
  title: AiFinPay Business Capability Map
  type: CapabilityMap
  url: capabilities/aifinpay-io-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aifinpay.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aifinpay.io/privacy
- group: agent
  href: https://artifacts.apis.io/aifinpay-io/agentic-access/aifinpay-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aifinpay-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aifinpay-io/plans/aifinpay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aifinpay-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/rules/aifinpay-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aifinpay-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/json-ld/aifinpay-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aifinpay-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aifinpay-io/vocabulary/aifinpay-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aifinpay-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aifinpay-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/data-model/aifinpay-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aifinpay-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/conventions/aifinpay-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aifinpay-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/conventions/aifinpay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aifinpay-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aifinpay-io/authentication/aifinpay-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aifinpay-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/errors/aifinpay-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aifinpay-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aifinpay-io/conformance/aifinpay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aifinpay-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aifinpay-io/llms/aifinpay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aifinpay-io-llms.txt
- group: other
  href: https://artifacts.apis.io/aifinpay-io/a2a/aifinpay-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aifinpay-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aifinpay-io/well-known/aifinpay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aifinpay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aifinpay-io/hosts/aifinpay-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aifinpay-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aifinpay-io/vendors/aifinpay-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aifinpay-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://dash.aifinpay.io/signup?intent=shadow
- group: build
  title: ''
  type: SDKs
  url: https://github.com/AiFinPay/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.aifinpay.io/reference/pricing-and-limits
- group: auth
  href: https://artifacts.apis.io/aifinpay-io/security/aifinpay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aifinpay-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aifinpay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aifinpay.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aifinpay.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aifinpay.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://dash.aifinpay.io/
- group: company
  title: ''
  type: Blog
  url: https://x.com/aifinpay
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AiFinPay
- group: commercial
  href: https://artifacts.apis.io/aifinpay-io/terms/aifinpay-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aifinpay-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aifinpay-io/eligibility/aifinpay-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aifinpay-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aifinpay-io/ai-preferences/aifinpay-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aifinpay-io-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aifinpay/skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aifinpay/sdk
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aifinpay.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.aifinpay.io/.well-known/skills/index.json
created: '2026-11-01'
description: AiFinPay provides economic infrastructure for autonomous AI agents, offering non-custodial wallets, paid access to websites, APIs and MCP tools via HTTP 402, and AI‑traffic monetization for merchants. It enables agents to pay for resources and merchants to monetize AI‑driven traffic, supporting multiple blockchain networks and a developer ecosystem with SDKs and documentation.
finops:
- has_sources: true
  method: derived
  name: AiFinPay Finops
  primary_unit: ''
  service_category: ''
  slug: aifinpay-io-finops
  template: true
image: https://aifinpay.io/images/og-aifinpay.png
json_schemas:
- name: AgentWalletView
  property_count: 11
  slug: aifinpay-io-agent-wallet-view
- name: GroupedAgentOverview
  property_count: 2
  slug: aifinpay-io-grouped-agent-overview
- name: MerchantConfigCommitted
  property_count: 3
  slug: aifinpay-io-merchant-config-committed
- name: MerchantConfigExport
  property_count: 7
  slug: aifinpay-io-merchant-config-export
- name: MerchantConfigImport
  property_count: 11
  slug: aifinpay-io-merchant-config-import
- name: MerchantConfigPreview
  property_count: 10
  slug: aifinpay-io-merchant-config-preview
- name: MerchantConfigView
  property_count: 9
  slug: aifinpay-io-merchant-config-view
- name: MerchantSiteBatchPreview
  property_count: 10
  slug: aifinpay-io-merchant-site-batch-preview
- name: PaymentChainCapability
  property_count: 8
  slug: aifinpay-io-payment-chain-capability
- name: ReportingAck
  property_count: 4
  slug: aifinpay-io-reporting-ack
- name: ReportingBrowserEvent
  property_count: 4
  slug: aifinpay-io-reporting-browser-event
- name: ReportingFlowRequest
  property_count: 6
  slug: aifinpay-io-reporting-flow-request
- name: ReportingFlow
  property_count: 6
  slug: aifinpay-io-reporting-flow
- name: ReportingHealth
  property_count: 9
  slug: aifinpay-io-reporting-health
- name: ReportingSnapshot
  property_count: 13
  slug: aifinpay-io-reporting-snapshot
- name: SettlementFeed
  property_count: 5
  slug: aifinpay-io-settlement-feed
- name: SettlementWindows
  property_count: 5
  slug: aifinpay-io-settlement-windows
jsonld:
- class_count: 41
  name: Aifinpay Io Context
  property_count: 185
  slug: aifinpay-io-context
layout: provider
modified: '2026-11-01'
name: AiFinPay
nav: Providers
network: true
overview: 'AiFinPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Admin API, Admin Views API, and 34 more. Tagged areas include Fintech, Payments, Artificial Intelligence, Blockchain, and Infrastructure.


  The AiFinPay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AiFinPay''s developer surface includes authentication, signup flow, pricing, documentation, API reference, getting-started guide, support, and 31 more developer resources.'
plans:
- name: AiFinPay Plans Pricing
  plan_count: 3
  slug: aifinpay-io-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: AiFinPay API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 11
  slug: aifinpay-io-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aifinpay-io/aifinpay-io-2026-12-08T092131.png
security:
- kind: authentication
  name: AiFinPay Authentication
  slug: aifinpay-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AiFinPay Domain Security
  slug: aifinpay-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: aifinpay-io-create-and-configure-merchant
  slug: aifinpay-io-create-and-configure-merchant
  url: https://artifacts.apis.io/aifinpay-io/skills/aifinpay-io-create-and-configure-merchant.md
- name: aifinpay-io-create-merchant-with-resource
  slug: aifinpay-io-create-merchant-with-resource
  url: https://artifacts.apis.io/aifinpay-io/skills/aifinpay-io-create-merchant-with-resource.md
- name: aifinpay-io-manage-webhook
  slug: aifinpay-io-manage-webhook
  url: https://artifacts.apis.io/aifinpay-io/skills/aifinpay-io-manage-webhook.md
- name: aifinpay-io-settlement-create-invoice
  slug: aifinpay-io-settlement-create-invoice
  url: https://artifacts.apis.io/aifinpay-io/skills/aifinpay-io-settlement-create-invoice.md
slug: aifinpay-io
tags:
- Fintech
- Payments
- Artificial Intelligence
- Blockchain
- Infrastructure
website: https://aifinpay.io/
---
