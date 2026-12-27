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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Checkout Page Agentic Access
  operation_count: 100
  slug: checkoutpage-com-agentic-access
  summary_line: 100 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Account API from Checkout Page — 1 operation(s) for account.
  name: Checkout Page Account API
  slug: checkoutpage-com-account-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Checkout Pages API from Checkout Page — 7 operation(s) for checkout pages.
  name: Checkout Page Checkout Pages API
  slug: checkoutpage-com-checkout-pages-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Coupons API from Checkout Page — 2 operation(s) for coupons.
  name: Checkout Page Coupons API
  slug: checkoutpage-com-coupons-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Customers API from Checkout Page — 2 operation(s) for customers.
  name: Checkout Page Customers API
  slug: checkoutpage-com-customers-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Events API from Checkout Page — 17 operation(s) for events.
  name: Checkout Page Events API
  slug: checkoutpage-com-events-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Files API from Checkout Page — 3 operation(s) for files.
  name: Checkout Page Files API
  slug: checkoutpage-com-files-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Forms API from Checkout Page — 7 operation(s) for forms.
  name: Checkout Page Forms API
  slug: checkoutpage-com-forms-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Invoices API from Checkout Page — 3 operation(s) for invoices.
  name: Checkout Page Invoices API
  slug: checkoutpage-com-invoices-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Payments API from Checkout Page — 3 operation(s) for payments.
  name: Checkout Page Payments API
  slug: checkoutpage-com-payments-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Products API from Checkout Page — 2 operation(s) for products.
  name: Checkout Page Products API
  slug: checkoutpage-com-products-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Subscription Payments API from Checkout Page — 2 operation(s) for subscription payments.
  name: Checkout Page Subscription Payments API
  slug: checkoutpage-com-subscription-payments-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Subscriptions API from Checkout Page — 3 operation(s) for subscriptions.
  name: Checkout Page Subscriptions API
  slug: checkoutpage-com-subscriptions-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Tax Rates API from Checkout Page — 2 operation(s) for tax rates.
  name: Checkout Page Tax Rates API
  slug: checkoutpage-com-tax-rates-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Themes API from Checkout Page — 2 operation(s) for themes.
  name: Checkout Page Themes API
  slug: checkoutpage-com-themes-api
- baseURL: https://api.checkoutpage.com
  baseurl_source: declared
  description: The Webhooks API from Checkout Page — 2 operation(s) for webhooks.
  name: Checkout Page Webhooks API
  slug: checkoutpage-com-webhooks-api
artifact_total: 49
asyncapis:
- description: ''
  name: Checkoutpage Com Webhooks
  slug: checkoutpage-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/capabilities/checkoutpage-com-capability-edges.yml
  title: Checkout Page Business Capability Map
  type: CapabilityMap
  url: capabilities/checkoutpage-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/checkoutpage-com/agentic-access/checkoutpage-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkoutpage-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/checkoutpage-com/rate-limits/checkoutpage-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkoutpage-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkoutpage-com/plans/checkoutpage-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkoutpage-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/rules/checkoutpage-com-rules.yml
  title: ''
  type: Spectral
  url: rules/checkoutpage-com-rules.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/json-ld/checkoutpage-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkoutpage-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/vocabulary/checkoutpage-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkoutpage-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/checkoutpage-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/asyncapi/checkoutpage-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/checkoutpage-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/data-model/checkoutpage-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkoutpage-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/components/checkoutpage-com-components.yml
  title: ''
  type: Components
  url: components/checkoutpage-com-components.yml
- group: build
  href: https://artifacts.apis.io/checkoutpage-com/cli/checkoutpage-com-cli.yml
  title: ''
  type: CLI
  url: cli/checkoutpage-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/checkoutpage-com/changelog/checkoutpage-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/checkoutpage-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/conventions/checkoutpage-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkoutpage-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/checkoutpage-com/sandbox/checkoutpage-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/checkoutpage-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://checkoutpage.com/security
- group: operate
  href: https://artifacts.apis.io/checkoutpage-com/lifecycle/checkoutpage-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/checkoutpage-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/lifecycle/checkoutpage-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/checkoutpage-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/errors/checkoutpage-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkoutpage-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkoutpage-com/conformance/checkoutpage-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkoutpage-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/overlays/checkoutpage-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/checkoutpage-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/checkoutpage-com/llms/checkoutpage-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkoutpage-com-llms.txt
- group: build
  href: https://artifacts.apis.io/checkoutpage-com/mcp/checkoutpage-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/checkoutpage-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/checkoutpage-com/mcp/checkoutpage-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkoutpage-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/checkoutpage-com/well-known/checkoutpage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkoutpage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/hosts/checkoutpage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkoutpage-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/checkoutpage-com/integrations/checkoutpage-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/checkoutpage-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/vendors/checkoutpage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/checkoutpage-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/checkoutpage-com/packages/checkoutpage-com-packages.yml
  title: ''
  type: SDKs
  url: packages/checkoutpage-com-packages.yml
- group: build
  href: https://artifacts.apis.io/checkoutpage-com/packages/checkoutpage-com-packages.yml
  title: ''
  type: Packages
  url: packages/checkoutpage-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://checkoutpage.com/blog/stripe-for-nonprofits
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.checkoutpage.com</span
- group: auth
  href: https://artifacts.apis.io/checkoutpage-com/authentication/checkoutpage-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkoutpage-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://checkoutpage.com/
- group: auth
  href: https://artifacts.apis.io/checkoutpage-com/security/checkoutpage-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/checkoutpage-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/checkoutpage-com/security/checkoutpage-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/checkoutpage-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/checkoutpage-com/security/checkoutpage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkoutpage-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://checkoutpage.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://checkoutpage.com/docs/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/checkout-page
- group: company
  title: ''
  type: Blog
  url: https://checkoutpage.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://checkoutpage.com/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://checkoutpage.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://checkoutpage.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://checkoutpage.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.checkoutpage.com
- group: auth
  title: ''
  type: Security
  url: https://checkoutpage.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkoutpage.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkoutpage.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/checkoutpage-com/terms/checkoutpage-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checkoutpage-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/privacy/checkoutpage-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkoutpage-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/compliance/checkoutpage-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/checkoutpage-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/checkoutpage-com/eligibility/checkoutpage-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checkoutpage-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/checkoutpage-com/ai-preferences/checkoutpage-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/checkoutpage-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/checkout-page/ecommerce-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/checkout-page/claude-plugin
created: '2026-11-03'
description: Checkout Page (Checkout Page Technologies Inc.) is a no-code checkout page builder that lets businesses sell products, subscriptions, event tickets, services and donations on their own Stripe account. It offers hosted payment pages, embedded checkout, payment pop-ups, payment links, payment plans, forms, discount codes, license keys and cart abandonment, plus a public REST API reference, a knowledge base and a Checkout Page MCP server for AI tools.
image: https://checkoutpage.com/api/og
json_schemas:
- name: Account
  property_count: 4
  slug: checkoutpage-com-account
- name: Booking
  property_count: 71
  slug: checkoutpage-com-booking
- name: Coupon
  property_count: 21
  slug: checkoutpage-com-coupon
- name: CreateEventPageInput
  property_count: 60
  slug: checkoutpage-com-create-event-page-input
- name: Customer
  property_count: 14
  slug: checkoutpage-com-customer
- name: DownloadFileResponse
  property_count: 2
  slug: checkoutpage-com-download-file-response
- name: HistoricalTaxRateSnapshot
  property_count: 9
  slug: checkoutpage-com-historical-tax-rate-snapshot
- name: Payment
  property_count: 80
  slug: checkoutpage-com-payment
- name: PriceSnapshot
  property_count: 18
  slug: checkoutpage-com-price-snapshot
- name: SubscriptionDetailResponse
  property_count: 1
  slug: checkoutpage-com-subscription-detail-response
- name: SubscriptionPaymentDetailResponse
  property_count: 1
  slug: checkoutpage-com-subscription-payment-detail-response
- name: SubscriptionPaymentsListResponse
  property_count: 3
  slug: checkoutpage-com-subscription-payments-list-response
- name: TaxRate
  property_count: 9
  slug: checkoutpage-com-tax-rate
- name: ThemeOverridesInput
  property_count: 5
  slug: checkoutpage-com-theme-overrides-input
- name: UniqueIdentifier
  property_count: 0
  slug: checkoutpage-com-unique-identifier
- name: UpdateEventPageInput
  property_count: 58
  slug: checkoutpage-com-update-event-page-input
- name: UpdateProductRequest
  property_count: 27
  slug: checkoutpage-com-update-product-request
- name: UploadFileResponse
  property_count: 9
  slug: checkoutpage-com-upload-file-response
jsonld:
- class_count: 96
  name: Checkoutpage Com Context
  property_count: 357
  slug: checkoutpage-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.checkoutpage.com over streamable HTTP requiring OAuth; 69 tools listed.
  name: Checkout Page MCP
  slug: checkout-page-mcp
modified: '2026-11-03'
name: Checkout Page
nav: Providers
network: true
overview: 'Checkout Page publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Checkout Pages API, Coupons API, and 12 more. Tagged areas include Company, Payments, Checkout, Stripe, and No-Code.


  The Checkout Page catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Checkout Page''s developer surface includes CLI, changelog, sandbox, getting-started guide, authentication, documentation, API reference, and 49 more developer resources.'
plans:
- name: Checkout Page Plans Pricing
  plan_count: 4
  slug: checkoutpage-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Checkout Page Rate Limits
  slug: checkoutpage-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Checkout Page API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 11
  slug: checkoutpage-com-rules
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.27
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 75.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/checkoutpage-com/checkoutpage-com-2026-12-08T195903.png
security:
- kind: authentication
  name: Checkout Page Authentication
  slug: checkoutpage-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Checkout Page Domain Security
  slug: checkoutpage-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Checkout Page Vulnerability Disclosure
  slug: checkoutpage-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Checkout Page Trust Center
  slug: checkoutpage-com-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 5
skills:
- name: answer-a-billing-question
  slug: checkoutpage-com-answer-a-billing-question
  url: https://artifacts.apis.io/checkoutpage-com/skills/checkoutpage-com-answer-a-billing-question.md
- name: build-a-form-and-read-submissions
  slug: checkoutpage-com-build-a-form-and-read-submissions
  url: https://artifacts.apis.io/checkoutpage-com/skills/checkoutpage-com-build-a-form-and-read-submissions.md
- name: launch-a-checkout-page
  slug: checkoutpage-com-launch-a-checkout-page
  url: https://artifacts.apis.io/checkoutpage-com/skills/checkoutpage-com-launch-a-checkout-page.md
- name: register-a-webhook
  slug: checkoutpage-com-register-a-webhook
  url: https://artifacts.apis.io/checkoutpage-com/skills/checkoutpage-com-register-a-webhook.md
- name: set-up-an-event-with-tickets
  slug: checkoutpage-com-set-up-an-event-with-tickets
  url: https://artifacts.apis.io/checkoutpage-com/skills/checkoutpage-com-set-up-an-event-with-tickets.md
slug: checkoutpage-com
tags:
- Company
- Payments
- Checkout
- Stripe
- No-Code
- E-Commerce
- Subscription
- Event Ticketing
website: https://checkoutpage.com/
---
