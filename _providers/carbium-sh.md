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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 3
  name: Carbium Agentic Access
  operation_count: 54
  slug: carbium-sh-agentic-access
  summary_line: 54 operations · 30 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://services.carbium.sh
  baseurl_source: declared
  description: Solana mainnet JSON-RPC, DAS asset methods, the quote and swap methods (routes, prices and unsigned transactions) and WebSocket subscriptions, all served at services.carbium.sh with the API key in the
  name: Carbium Services JSON-RPC
  slug: carbium-services-json-rpc
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: 'REST API for running a Carbium account: service keys and their scopes, caps, IP allowlists and limits, webhooks and their delivery logs, usage and latency telemetry, balance, invoices, payments, modul'
  name: Carbium Account API
  slug: carbium-account-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Api Key API from Carbium, for api key.
  name: Carbium Api Key API
  slug: carbium-sh-api-key-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Auth API from Carbium, for auth.
  name: Carbium Auth API
  slug: carbium-sh-auth-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Balance API from Carbium, for balance.
  name: Carbium Balance API
  slug: carbium-sh-balance-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Billing API from Carbium, for billing.
  name: Carbium Billing API
  slug: carbium-sh-billing-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Invoices API from Carbium, for invoices.
  name: Carbium Invoices API
  slug: carbium-sh-invoices-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Keys API from Carbium, for keys.
  name: Carbium Keys API
  slug: carbium-sh-keys-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Login API from Carbium, for login.
  name: Carbium Login API
  slug: carbium-sh-login-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Logout API from Carbium, for logout.
  name: Carbium Logout API
  slug: carbium-sh-logout-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Modules API from Carbium, for modules.
  name: Carbium Modules API
  slug: carbium-sh-modules-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Payments API from Carbium, for payments.
  name: Carbium Payments API
  slug: carbium-sh-payments-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Plans API from Carbium, for plans.
  name: Carbium Plans API
  slug: carbium-sh-plans-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Signup API from Carbium, for signup.
  name: Carbium Signup API
  slug: carbium-sh-signup-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Terms API from Carbium, for terms.
  name: Carbium Terms API
  slug: carbium-sh-terms-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Usage API from Carbium, for usage.
  name: Carbium Usage API
  slug: carbium-sh-usage-api
- baseURL: https://carbium.sh
  baseurl_source: declared
  description: The Webhooks API from Carbium, for webhooks.
  name: Carbium Webhooks API
  slug: carbium-sh-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Carbium Sh Webhooks Catalog
  slug: carbium-sh-webhooks-catalog
common:
- group: auth
  href: https://artifacts.apis.io/carbium-sh/well-known/carbium-sh-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carbium-sh-www-security.txt
- group: agent
  href: https://artifacts.apis.io/carbium-sh/agentic-access/carbium-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carbium-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/carbium-sh/rate-limits/carbium-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carbium-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carbium-sh/plans/carbium-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carbium-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/rules/carbium-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/carbium-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/json-ld/carbium-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carbium-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/carbium-sh/vocabulary/carbium-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carbium-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/carbium-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/asyncapi/carbium-sh-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/carbium-sh-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/data-model/carbium-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carbium-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/carbium-sh/cli/carbium-sh-cli.yml
  title: ''
  type: CLI
  url: cli/carbium-sh-cli.yml
- group: operate
  href: https://artifacts.apis.io/carbium-sh/changelog/carbium-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carbium-sh-changelog.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/conventions/carbium-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carbium-sh-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.carbium.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://carbium.sh/system
- group: design
  href: https://artifacts.apis.io/carbium-sh/lifecycle/carbium-sh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carbium-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/errors/carbium-sh-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/carbium-sh-error-codes.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/errors/carbium-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carbium-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carbium-sh/conformance/carbium-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbium-sh-conformance.yml
- group: other
  href: https://artifacts.apis.io/carbium-sh/overlays/carbium-sh-account-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/carbium-sh-account-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/carbium-sh/llms/carbium-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carbium-sh-llms.txt
- group: build
  href: https://artifacts.apis.io/carbium-sh/mcp/carbium-sh-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/carbium-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/carbium-sh/mcp/carbium-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/carbium-sh-mcp.yml
- group: auth
  href: https://artifacts.apis.io/carbium-sh/well-known/carbium-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carbium-sh-security.txt
- group: auth
  href: https://artifacts.apis.io/carbium-sh/well-known/carbium-sh-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carbium-sh-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/carbium-sh/well-known/carbium-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carbium-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/carbium-sh/hosts/carbium-sh-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/carbium-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/carbium-sh/integrations/carbium-sh-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/carbium-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/carbium-sh/vendors/carbium-sh-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/carbium-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/carbium-sh/packages/carbium-sh-packages.yml
  title: ''
  type: Packages
  url: packages/carbium-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/carbium-sh/authentication/carbium-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carbium-sh-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://carbium.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://carbium.sh/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.carbium.sh/
- group: docs
  title: ''
  type: APIReference
  url: https://carbium.sh/docs/rpc
- group: start
  title: ''
  type: GettingStarted
  url: https://carbium.sh/docs/endpoints
- group: commercial
  title: ''
  type: Pricing
  url: https://carbium.sh/pricing.md
- group: build
  title: ''
  type: SDKs
  url: https://carbium.sh/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://carbium.sh/changelog
- group: operate
  title: ''
  type: ChangeLogRSS
  url: https://carbium.sh/changelog.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbium-sh
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carbium.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carbium.sh/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://carbium.sh/refund-policy
- group: start
  title: ''
  type: SignUp
  url: https://carbium.sh/
- group: build
  title: ''
  type: Examples
  url: https://carbium.sh/library/
- group: other
  title: ''
  type: Benchmark
  url: https://carbium.sh/benchmark.html
- group: auth
  href: https://artifacts.apis.io/carbium-sh/security/carbium-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carbium-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/carbium-sh/security/carbium-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbium-sh-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://carbium.sh/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://carbium.sh/privacy
created: '2026-12-24'
description: 'Carbium (carbium services, operated by Carbium, a Wyoming corporation) provides developer API access to Solana mainnet behind one API key: Solana JSON-RPC, the Digital Asset Standard (DAS) API, WebSocket subscriptions, a Yellowstone gRPC stream (Carbon Stream), webhooks that deliver transactions touching watched addresses, and a quote API that returns swap routes, prices and unsigned transactions for the caller''s own wallet to sign. An account API manages service keys, scopes, IP allowlists, per-method caps, webhooks, usage and billing, and accounts can be created with only a Solana keypair. Plans start free and are paid by card through Stripe or in USDC or USDT on Solana.'
image: https://carbium.sh/og.png?v=8
json_schemas:
- name: account_keys.KeyView
  property_count: 9
  slug: carbium-sh-account-keys-key-view
- name: crypto.IntentResp
  property_count: 26
  slug: carbium-sh-crypto-intent-resp
- name: keys.KeyView
  property_count: 13
  slug: carbium-sh-keys-key-view
- name: signup.PaymentView
  property_count: 17
  slug: carbium-sh-signup-payment-view
- name: webhooks.DeliveryView
  property_count: 10
  slug: carbium-sh-webhooks-delivery-view
- name: webhooks.WebhookView
  property_count: 16
  slug: carbium-sh-webhooks-webhook-view
jsonld:
- class_count: 74
  name: Carbium Sh Context
  property_count: 169
  slug: carbium-sh-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 7 tools listed.
  name: Carbium MCP Server
  slug: carbium-mcp
modified: '2026-12-24'
name: Carbium
nav: Providers
network: true
overview: 'Carbium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Services JSON-RPC, Account API, Api Key API, and 14 more. Tagged areas include Blockchain, Solana, JSON-RPC, Web3, and Cryptocurrency.


  The Carbium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Carbium''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: Carbium Plans Pricing
  plan_count: 8
  slug: carbium-sh-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 50
  name: Carbium Rate Limits
  slug: carbium-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Carbium API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: carbium-sh-rules
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 15.1
      score: 37.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.71
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 76.3
    discoverability: 81.7
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Carbium Authentication
  slug: carbium-sh-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Carbium Domain Security
  slug: carbium-sh-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Carbium Vulnerability Disclosure
  slug: carbium-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 8
skills:
- name: carbium-solana-api-account
  slug: carbium-sh-solana-api-account
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-account.md
- name: carbium-solana-api-das
  slug: carbium-sh-solana-api-das
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-das.md
- name: carbium-solana-api-quote
  slug: carbium-sh-solana-api-quote
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-quote.md
- name: carbium-solana-api-rpc
  slug: carbium-sh-solana-api-rpc
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-rpc.md
- name: carbium-solana-api-stream
  slug: carbium-sh-solana-api-stream
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-stream.md
- name: carbium-solana-api-webhooks
  slug: carbium-sh-solana-api-webhooks
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-webhooks.md
- name: carbium-solana-api-websocket
  slug: carbium-sh-solana-api-websocket
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api-websocket.md
- name: carbium-solana-api
  slug: carbium-sh-solana-api
  url: https://artifacts.apis.io/carbium-sh/skills/carbium-sh-solana-api.md
slug: carbium-sh
tags:
- Blockchain
- Solana
- JSON-RPC
- Web3
- Cryptocurrency
- WebSocket
- gRPC
- Webhook
- Developer Tools
- Infrastructure
website: https://carbium.sh/
---
