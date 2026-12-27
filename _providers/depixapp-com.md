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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: DePix App Agentic Access
  operation_count: 48
  slug: depixapp-com-agentic-access
  summary_line: 48 operations · 25 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The @depixapp/mcp MCP server. Per depixapp.com/llms.txt, Level 1 is hosted at https://mcp.depixapp.com/mcp (MCP Streamable HTTP, OAuth 2.1, receive-only tools) and Level 2 runs locally via npx -y @dep
  name: DePix MCP Server
  slug: depix-mcp
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: Account self-service — the verification state that gates the merchant tools.
  name: DePix App Account API
  slug: depixapp-com-account-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  conformant_ops: 1
  description: Agent self-onboarding (keypair-signed). Registration requires an operator token (anti-farm anchor).
  name: DePix App Agents API
  slug: depixapp-com-agents-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: Charging via checkouts (scopes `merchant_write`/`merchant_read`).
  name: DePix App Checkouts API
  slug: depixapp-com-checkouts-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: Merchant profile self-service — edit the light fields (scope `merchant_write`); read via GET /api/me (`merchant_read`).
  name: DePix App Merchant API
  slug: depixapp-com-merchant-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service metadata.
  name: DePix App Meta API
  slug: depixapp-com-meta-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: Deposits and withdrawals by API key (scopes `wallet_write` for money movement, `wallet_read` for status).
  name: DePix App Pay API
  slug: depixapp-com-pay-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: Reusable products (scopes `merchant_write`/`merchant_read`).
  name: DePix App Products API
  slug: depixapp-com-products-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: Unauthenticated payer-side endpoints.
  name: DePix App Public API
  slug: depixapp-com-public-api
- baseURL: https://api.depixapp.com
  baseurl_source: declared
  description: The support API from DePix App — 6 operation(s) for support.
  name: DePix App Support API
  slug: depixapp-com-support-api
artifact_total: 49
asyncapis:
- description: ''
  name: Depixapp Com Webhooks
  slug: depixapp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/depixapp-com/capabilities/depixapp-com-capability-edges.yml
  title: DePix App Business Capability Map
  type: CapabilityMap
  url: capabilities/depixapp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/depixapp-com/agentic-access/depixapp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/depixapp-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/depixapp-com/rate-limits/depixapp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/depixapp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/depixapp-com/plans/depixapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/depixapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/rules/depixapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/depixapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/json-ld/depixapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/depixapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/depixapp-com/vocabulary/depixapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/depixapp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/depixapp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/asyncapi/depixapp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/depixapp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/data-model/depixapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/depixapp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/components/depixapp-com-components.yml
  title: ''
  type: Components
  url: components/depixapp-com-components.yml
- group: build
  href: https://artifacts.apis.io/depixapp-com/cli/depixapp-com-cli.yml
  title: ''
  type: CLI
  url: cli/depixapp-com-cli.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/conventions/depixapp-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/depixapp-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/conventions/depixapp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/depixapp-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/depixapp-com/sandbox/depixapp-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/depixapp-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/depixapp-com/security/depixapp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/depixapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/depixapp-com/scopes/depixapp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/depixapp-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/lifecycle/depixapp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/depixapp-com-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/depixapp-com/errors/depixapp-com-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/depixapp-com-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/errors/depixapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/depixapp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/depixapp-com/conformance/depixapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/depixapp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/depixapp-com/overlays/depixapp-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/depixapp-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/depixapp-com/llms/depixapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/depixapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/depixapp-com/a2a/depixapp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/depixapp-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/depixapp-com/mcp/depixapp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/depixapp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/depixapp-com/mcp/depixapp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/depixapp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/depixapp-com/well-known/depixapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/depixapp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/depixapp-com/well-known/depixapp-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/depixapp-com-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/depixapp-com/well-known/depixapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/depixapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/depixapp-com/hosts/depixapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/depixapp-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/depixapp-com/integrations/depixapp-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/depixapp-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/depixapp-com/vendors/depixapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/depixapp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/depixapp-com/packages/depixapp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/depixapp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/depixapp-com/packages/depixapp-com-packages.yml
  title: ''
  type: Packages
  url: packages/depixapp-com-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.depixapp.com</span
- group: auth
  href: https://artifacts.apis.io/depixapp-com/authentication/depixapp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/depixapp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/depixapp-com/security/depixapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/depixapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/depixapp-com/security/depixapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/depixapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://depixapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://depixapp.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://depixapp.com/blog/
- group: start
  title: ''
  type: Login
  url: https://depixapp.com/app/login
- group: start
  title: ''
  type: SignUp
  url: https://depixapp.com/app/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://depixapp.com/termos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://depixapp.com/privacidade/
- group: company
  title: ''
  type: About
  url: https://depixapp.com/blog/about/
- group: commercial
  href: https://artifacts.apis.io/depixapp-com/terms/depixapp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/depixapp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/depixapp-com/privacy/depixapp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/depixapp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/depixapp-com/eligibility/depixapp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/depixapp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/depixapp-com/ai-preferences/depixapp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/depixapp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/depixapp-com/data-license/depixapp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/depixapp-com-data-license.yml
created: '2026-11-05'
description: DePix App is a Brazilian non-custodial Pix payment gateway built on the Liquid Network. Merchants and individuals accept ordinary Pix payments and receive DePix, a BRL-pegged stablecoin (1 DePix = 1 real), into their own wallet. A REST API with API-key auth (sandbox sk_test_ keys) covers checkouts, products, dated charges, BRL on-ramp to DePix and off-ramp to Pix, alongside a BTCPay Server plugin and an MCP server (@depixapp/mcp) for AI agents. The site is Portuguese-first (pt_BR) with an English version.
finops:
- has_sources: true
  method: derived
  name: DePix App Finops
  primary_unit: ''
  service_category: ''
  slug: depixapp-com-finops
  template: true
image: https://depixapp.com/social-preview.png
json_schemas:
- name: AgentRegisterResponse
  property_count: 1
  slug: depixapp-com-agent-register-response
- name: CheckoutCreateRequest
  property_count: 10
  slug: depixapp-com-checkout-create-request
- name: CheckoutListResponse
  property_count: 4
  slug: depixapp-com-checkout-list-response
- name: FeaturedResponse
  property_count: 2
  slug: depixapp-com-featured-response
- name: HealthResponse
  property_count: 5
  slug: depixapp-com-health-response
- name: MerchantCheckoutRequest
  property_count: 6
  slug: depixapp-com-merchant-checkout-request
- name: MerchantUpdateRequest
  property_count: 5
  slug: depixapp-com-merchant-update-request
- name: MerchantUpdateResponse
  property_count: 2
  slug: depixapp-com-merchant-update-response
- name: ProductCheckoutsResponse
  property_count: 4
  slug: depixapp-com-product-checkouts-response
- name: ProductCreateRequest
  property_count: 14
  slug: depixapp-com-product-create-request
- name: ProductCreateResponse
  property_count: 1
  slug: depixapp-com-product-create-response
- name: ProductGetResponse
  property_count: 2
  slug: depixapp-com-product-get-response
- name: ProductUpdateRequest
  property_count: 13
  slug: depixapp-com-product-update-request
- name: TicketAttachmentRequest
  property_count: 4
  slug: depixapp-com-ticket-attachment-request
- name: TicketCreateRequest
  property_count: 3
  slug: depixapp-com-ticket-create-request
- name: TicketGetResponse
  property_count: 2
  slug: depixapp-com-ticket-get-response
- name: TicketListResponse
  property_count: 4
  slug: depixapp-com-ticket-list-response
- name: TicketMessageRequest
  property_count: 1
  slug: depixapp-com-ticket-message-request
- name: TicketMessageResponse
  property_count: 2
  slug: depixapp-com-ticket-message-response
- name: VaultStatusResponse
  property_count: 9
  slug: depixapp-com-vault-status-response
- name: VerificationStatusResponse
  property_count: 13
  slug: depixapp-com-verification-status-response
- name: WebhookLogDetailResponse
  property_count: 1
  slug: depixapp-com-webhook-log-detail-response
- name: WebhookLogListResponse
  property_count: 1
  slug: depixapp-com-webhook-log-list-response
jsonld:
- class_count: 68
  name: Depixapp Com Context
  property_count: 168
  slug: depixapp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.depixapp.com requiring OAuth.
  name: DePix App MCP Server (@depixapp/mcp)
  slug: depix-app-mcp-server-depixapp-mcp
modified: '2026-11-05'
name: DePix App
nav: Providers
network: true
overview: 'DePix App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Agents API, Checkouts API, and 7 more. Tagged areas include Company, Payments, Pix, Stablecoins, and Cryptocurrency.


  The DePix App catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DePix App''s developer surface includes CLI, sandbox, authentication, documentation, engineering blog, signup flow, and 45 more developer resources.'
plans:
- name: DePix App Plans Pricing
  plan_count: 3
  slug: depixapp-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 37
  name: DePix App Rate Limits
  slug: depixapp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: DePix App API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 9
  slug: depixapp-com-rules
scopes:
- name: DePix App Scopes
  scope_count: 4
  slug: depixapp-com-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 19.5
      score: 36.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.24
  coverage:
    artifact_dirs: 46
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 78.0
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DePix App Authentication
  slug: depixapp-com-authentication
  summary_line: http/signed-request · 3 schemes
- kind: domain-security
  name: DePix App Domain Security
  slug: depixapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DePix App Vulnerability Disclosure
  slug: depixapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: accept-pix-checkout
  slug: depixapp-com-accept-pix-checkout
  url: https://artifacts.apis.io/depixapp-com/skills/depixapp-com-accept-pix-checkout.md
- name: manage-products-and-charges
  slug: depixapp-com-manage-products-and-charges
  url: https://artifacts.apis.io/depixapp-com/skills/depixapp-com-manage-products-and-charges.md
- name: onramp-offramp
  slug: depixapp-com-onramp-offramp
  url: https://artifacts.apis.io/depixapp-com/skills/depixapp-com-onramp-offramp.md
- name: support-ticket
  slug: depixapp-com-support-ticket
  url: https://artifacts.apis.io/depixapp-com/skills/depixapp-com-support-ticket.md
slug: depixapp-com
tags:
- Company
- Payments
- Pix
- Stablecoins
- Cryptocurrency
- Bitcoin
- Liquid Network
- Brazil
- MCP
website: https://depixapp.com/
---
