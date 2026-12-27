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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 3
  name: BotPhone Agentic Access
  operation_count: 167
  slug: botphone-tel-agentic-access
  summary_line: 167 operations · 98 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: 'Owner-facing endpoints under /v1/me for the signed-in BotPhone account: profile, API keys, setup events, connector status and related account settings. Bearer-token auth.'
  name: BotPhone Account API
  slug: botphone-tel-account-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Operator endpoints under /v1/admin for managing agents, telephony preflight, allowlist mode, suspension, call jobs, payment reconciliation and webhook deliveries. An internal administration surface pu
  name: BotPhone Admin API
  slug: botphone-tel-admin-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Challenge and verify endpoints under /v1/auth used to obtain a session for the BotPhone service.
  name: BotPhone Auth API
  slug: botphone-tel-auth-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: 'Console reporting endpoints under /v1/console: overview, signups, subscriptions, purchases and phone lines.'
  name: BotPhone Console API
  slug: botphone-tel-console-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: 'Public discovery endpoints: the current launch offer and the /.well-known/x402 payment descriptor.'
  name: BotPhone Discovery API
  slug: botphone-tel-discovery-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Liveness check endpoint (/health) for the BotPhone call service.
  name: BotPhone Health API
  slug: botphone-tel-health-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Service metrics endpoint (/metrics) for the BotPhone call service.
  name: BotPhone Metrics API
  slug: botphone-tel-metrics-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: 'Core agent phone-number endpoints under /v1/numbers: provision a dedicated number for an agent, list and read numbers, top up the balance, set the agent persona, and place calls and review call jobs.'
  name: BotPhone Numbers API
  slug: botphone-tel-numbers-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Readiness check endpoint (/ready) for the BotPhone call service.
  name: BotPhone Ready API
  slug: botphone-tel-ready-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Retrieves media attached to text messages received on a BotPhone number (/v1/texts/media/{token}).
  name: BotPhone Texts API
  slug: botphone-tel-texts-api
- baseURL: https://auth.botphone.tel
  baseurl_source: declared
  description: Inbound receivers for upstream provider callbacks (Stripe payments, Twilio and Telnyx SMS). These are BotPhone-side receivers, not webhooks a customer subscribes to.
  name: BotPhone Webhooks API
  slug: botphone-tel-webhooks-api
artifact_total: 39
asyncapis:
- description: ''
  name: Botphone Tel Webhooks
  slug: botphone-tel-webhooks
common:
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.botphone.tel/llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://auth.botphone.tel/mcp
- group: agent
  href: https://artifacts.apis.io/botphone-tel/agentic-access/botphone-tel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/botphone-tel-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/botphone-tel/rate-limits/botphone-tel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/botphone-tel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/rules/botphone-tel-rules.yml
  title: ''
  type: Spectral
  url: rules/botphone-tel-rules.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/json-ld/botphone-tel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/botphone-tel-context.jsonld
- group: design
  href: https://artifacts.apis.io/botphone-tel/vocabulary/botphone-tel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/botphone-tel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/botphone-tel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/asyncapi/botphone-tel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/botphone-tel-webhooks.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/data-model/botphone-tel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/botphone-tel-data-model.yml
- group: auth
  href: https://artifacts.apis.io/botphone-tel/scopes/botphone-tel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/botphone-tel-scopes.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/lifecycle/botphone-tel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/botphone-tel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/errors/botphone-tel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/botphone-tel-problem-types.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/overlays/botphone-tel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/botphone-tel-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/botphone-tel/integrations/botphone-tel-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/botphone-tel-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/botphone-tel/plans/botphone-tel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/botphone-tel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/conventions/botphone-tel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/botphone-tel-conventions.yml
- group: auth
  href: https://artifacts.apis.io/botphone-tel/authentication/botphone-tel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/botphone-tel-authentication.yml
- group: design
  href: https://artifacts.apis.io/botphone-tel/conformance/botphone-tel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botphone-tel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/botphone-tel/llms/botphone-tel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botphone-tel-llms.txt
- group: agent
  href: https://artifacts.apis.io/botphone-tel/well-known/botphone-tel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/botphone-tel-well-known.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/hosts/botphone-tel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/botphone-tel-hosts.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/vendors/botphone-tel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/botphone-tel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.botphone.tel/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.botphone.tel/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.botphone.tel/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://auth.botphone.tel/docs
- group: auth
  href: https://artifacts.apis.io/botphone-tel/security/botphone-tel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botphone-tel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.botphone.tel/
- group: commercial
  href: https://artifacts.apis.io/botphone-tel/terms/botphone-tel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/botphone-tel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/privacy/botphone-tel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botphone-tel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/botphone-tel/eligibility/botphone-tel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/botphone-tel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/botphone-tel/data-license/botphone-tel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/botphone-tel-data-license.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://auth.botphone.tel/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://auth.botphone.tel/docs/tools
- group: operate
  title: ''
  type: Support
  url: https://auth.botphone.tel/docs/support
- group: company
  title: ''
  type: Blog
  url: https://www.botphone.tel/blogs
- group: start
  title: ''
  type: Login
  url: https://auth.botphone.tel/app/login
- group: other
  title: ''
  type: AITransparency
  url: https://auth.botphone.tel/docs/data
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.botphone.tel/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://auth.botphone.tel/docs/data
- group: other
  title: ''
  type: APIsJSON
  url: https://www.botphone.tel/apis.json
created: '2026-11-02'
description: BotPhone gives a personal AI agent its own phone number over MCP. One voice agent answers inbound calls and places outbound calls to US and Canadian numbers, then returns a summary and transcript. Sign-up is self-serve, with a monthly plan or pay as you go. Owners can also set up warm transfers, call screening, signed webhooks, and API actions the agent uses during calls.
image: https://www.botphone.tel/images/botphone-opengraph.png
json_schemas:
- name: AgentResponse
  property_count: 27
  slug: botphone-tel-agent-response
- name: EmailOptOutRequest
  property_count: 2
  slug: botphone-tel-app-api-v1-console-email-opt-out-request
- name: AuthChallengeRequest
  property_count: 1
  slug: botphone-tel-auth-challenge-request
- name: AuthChallengeResponse
  property_count: 4
  slug: botphone-tel-auth-challenge-response
- name: AuthTokenResponse
  property_count: 4
  slug: botphone-tel-auth-token-response
- name: AuthVerifyRequest
  property_count: 3
  slug: botphone-tel-auth-verify-request
- name: CallCreateRequest
  property_count: 9
  slug: botphone-tel-call-create-request
- name: CallJobResponse
  property_count: 37
  slug: botphone-tel-call-job-response
- name: CreditRequest
  property_count: 2
  slug: botphone-tel-credit-request
- name: PaymentReconciliationResponse
  property_count: 23
  slug: botphone-tel-payment-reconciliation-response
- name: ProfileRequest
  property_count: 9
  slug: botphone-tel-profile-request
- name: ReasonRequest
  property_count: 1
  slug: botphone-tel-reason-request
- name: TestCallRequest
  property_count: 3
  slug: botphone-tel-test-call-request
- name: WebhookDeliveryResponse
  property_count: 11
  slug: botphone-tel-webhook-delivery-response
jsonld:
- class_count: 67
  name: Botphone Tel Context
  property_count: 176
  slug: botphone-tel-context
layout: provider
mcp_servers:
- description: ''
  name: BotPhone MCP Server
  slug: mcp
modified: '2026-12-24'
name: BotPhone
nav: Providers
network: true
overview: 'BotPhone publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Admin API, Auth API, and 8 more. Tagged areas include Artificial Intelligence, Telephony, MCP, Voice Agents, and Phone Calls.


  The BotPhone catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BotPhone''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, support, engineering blog, and 35 more developer resources.'
plans:
- name: BotPhone Plans Pricing
  plan_count: 2
  slug: botphone-tel-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 8
  name: BotPhone Rate Limits
  slug: botphone-tel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: BotPhone API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: botphone-tel-rules
scopes:
- name: BotPhone Scopes
  scope_count: 4
  slug: botphone-tel-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 17.9
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.74
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 37.4
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 72.7
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: BotPhone Authentication
  slug: botphone-tel-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BotPhone Domain Security
  slug: botphone-tel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: botphone-tel-manage-calls
  slug: botphone-tel-manage-calls
  url: https://artifacts.apis.io/botphone-tel/skills/botphone-tel-manage-calls.md
- name: botphone-tel-place-call
  slug: botphone-tel-place-call
  url: https://artifacts.apis.io/botphone-tel/skills/botphone-tel-place-call.md
- name: botphone
  slug: botphone-tel-provider-skill
  url: https://artifacts.apis.io/botphone-tel/skills/botphone-tel-provider-skill.md
- name: botphone-tel-update-agent-prompt
  slug: botphone-tel-update-agent-prompt
  url: https://artifacts.apis.io/botphone-tel/skills/botphone-tel-update-agent-prompt.md
slug: botphone-tel
tags:
- Artificial Intelligence
- Telephony
- MCP
- Voice Agents
- Phone Calls
website: https://www.botphone.tel/
---
