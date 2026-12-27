---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The American API from Deluxe Corporation — 3 operation(s) for american.
  name: Deluxe Corporation American API
  slug: deluxe-american-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The batches API from Deluxe Corporation — 1 operation(s) for batches.
  name: Deluxe Corporation Batches API
  slug: deluxe-batches-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The customers API from Deluxe Corporation — 3 operation(s) for customers.
  name: Deluxe Corporation Customers API
  slug: deluxe-customers-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The emv API from Deluxe Corporation — 5 operation(s) for emv.
  name: Deluxe Corporation Emv API
  slug: deluxe-emv-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The events API from Deluxe Corporation — 5 operation(s) for events.
  name: Deluxe Corporation Events API
  slug: deluxe-events-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The invoices API from Deluxe Corporation — 8 operation(s) for invoices.
  name: Deluxe Corporation Invoices API
  slug: deluxe-invoices-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The payments API from Deluxe Corporation — 6 operation(s) for payments.
  name: Deluxe Corporation Payments API
  slug: deluxe-payments-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The refunds API from Deluxe Corporation — 2 operation(s) for refunds.
  name: Deluxe Corporation Refunds API
  slug: deluxe-refunds-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The reports API from Deluxe Corporation — 8 operation(s) for reports.
  name: Deluxe Corporation Reports API
  slug: deluxe-reports-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The Secservices API from Deluxe Corporation — 1 operation(s) for secservices.
  name: Deluxe Corporation Secservices API
  slug: deluxe-secservices-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The subscriptions API from Deluxe Corporation — 2 operation(s) for subscriptions.
  name: Deluxe Corporation Subscriptions API
  slug: deluxe-subscriptions-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The Payment Links API from Deluxe — 2 operation(s) for payment links.
  name: Deluxe Payment Links API
  slug: deluxe-payment-links-api
- baseURL: https://api.deluxe.com/dpp/v1
  baseurl_source: declared
  description: The Payment Methods API from Deluxe — 7 operation(s) for payment methods.
  name: Deluxe Payment Methods API
  slug: deluxe-payment-methods-api
artifact_total: 30
asyncapis:
- description: ''
  name: Deluxe Webhooks
  slug: deluxe-webhooks
collections:
- collection_type: open
  name: DPP Gateway Experience API
  slug: open-deluxe-dpp-gateway
- collection_type: open
  name: DPP Invoice Experience API
  slug: open-deluxe-dpp-invoices
- collection_type: open
  name: DPP Reports Experience API
  slug: open-deluxe-dpp-reports
- collection_type: open
  name: Deluxe Postman-Sandbox
  slug: open-deluxe-postman-sandbox
common:
- group: other
  href: https://artifacts.apis.io/deluxe/overlays/deluxe-dpp-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deluxe-dpp-gateway-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deluxe/overlays/deluxe-dpp-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deluxe-dpp-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deluxe/overlays/deluxe-dpp-invoices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deluxe-dpp-invoices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deluxe/overlays/deluxe-postman-sandbox-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deluxe-postman-sandbox-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/deluxe/openapi/_original/deluxe-dpp-gateway-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/deluxe-dpp-gateway-openapi.yml
- group: auth
  href: https://artifacts.apis.io/deluxe/authentication/deluxe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deluxe-authentication.yml
- group: design
  href: https://artifacts.apis.io/deluxe/conventions/deluxe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deluxe-conventions.yml
- group: design
  href: https://artifacts.apis.io/deluxe/data-model/deluxe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deluxe-data-model.yml
- group: design
  href: https://artifacts.apis.io/deluxe/errors/deluxe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deluxe-problem-types.yml
- group: build
  href: https://artifacts.apis.io/deluxe/errors/deluxe-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/deluxe-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/deluxe/lifecycle/deluxe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deluxe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deluxe/conformance/deluxe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deluxe-conformance.yml
- group: start
  href: https://artifacts.apis.io/deluxe/sandbox/deluxe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/deluxe-sandbox.yml
- group: design
  href: https://artifacts.apis.io/deluxe/components/deluxe-components.yml
  title: ''
  type: Components
  url: components/deluxe-components.yml
- group: build
  href: https://artifacts.apis.io/deluxe/packages/deluxe-packages.yml
  title: ''
  type: Packages
  url: packages/deluxe-packages.yml
- group: agent
  href: https://artifacts.apis.io/deluxe/mcp/deluxe-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/deluxe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deluxe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/deluxe/llms/deluxe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deluxe-llms.txt
- group: design
  href: https://artifacts.apis.io/deluxe/asyncapi/deluxe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deluxe-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/deluxe/plans/deluxe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deluxe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deluxe/rate-limits/deluxe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deluxe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deluxe/finops/deluxe-finops.yml
  title: ''
  type: FinOps
  url: finops/deluxe-finops.yml
- group: auth
  href: https://artifacts.apis.io/deluxe/security/deluxe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deluxe-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.deluxe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deluxe.com/docs/deluxe-payments-platform/zoi9qoo2d5tf2-deluxe-payments-platform
- group: docs
  title: ''
  type: APIReference
  url: https://developer.deluxe.com/api-ref/merchant-services/payments
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.deluxe.com/docs-content/payments/merchant-services/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.deluxe.com/about/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.deluxe.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deluxe.com/policy/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deluxe.com/policy/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deluxe-corporation
- group: other
  title: ''
  type: X
  url: https://twitter.com/Deluxe
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@deluxe
- group: company
  title: ''
  type: Website
  url: https://www.deluxe.com
- group: commercial
  href: https://artifacts.apis.io/deluxe/terms/deluxe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deluxe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deluxe/privacy/deluxe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deluxe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deluxe/eligibility/deluxe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deluxe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deluxe/ai-preferences/deluxe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deluxe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deluxe/data-license/deluxe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deluxe-data-license.yml
created: '2026-04-19'
description: 'Deluxe Corporation (NYSE: DLX) is a US payments and data company that has moved from its origin as a check printer into merchant services, treasury management, payroll and marketing data. Its developer surface is the Deluxe Payments Platform (DPP), a gateway sold to independent software vendors and merchants and documented at developer.deluxe.com. DPP publishes three RAML 1.0 APIs covering 56 operations: a Gateway Experience API for card and ACH/EFT sales, authorizations, captures, voids, refunds, batches, EMV card-present processing on Ingenico terminals, customer vault and tokenization, subscriptions, payment links and an eight-event webhook surface; a Reports Experience API for daily card and ACH settlement, monthly fee statements and authorized/captured/settled transaction reports; and an Invoice Experience API for drafting, editing, sharing, cloning and downloading invoices. Deluxe also ships two browser-embeddable payment surfaces — a Hosted Payment Form and an Embedded
  Payments JavaScript SDK — both of which keep the integrator out of PCI DSS scope. Access is not self-serve: credentials are issued by the Deluxe integrations team after an email request, and no pricing is published.'
finops:
- has_sources: true
  method: generated
  name: Deluxe Finops
  primary_unit: varies
  service_category: Payments / Treasury / Business Services
  slug: deluxe-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deluxe.png
layout: provider
modified: '2026-09-16'
name: Deluxe
nav: Providers
network: true
overview: 'Deluxe publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Corporation American API, Corporation Batches API, Corporation Customers API, and 10 more. Tagged areas include Payments, Merchant Services, Card Processing, ACH, and Invoicing.


  The Deluxe catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Deluxe''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: Deluxe Plans Pricing
  plan_count: 0
  slug: deluxe-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Deluxe Rate Limits
  slug: deluxe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Deluxe API Rules
  rule_count: 57
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 12
  slug: deluxe-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 35
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 22.8
    developer_ergonomics: 61.0
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 84.6
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deluxe/deluxe-2026-06-20T175905.png
security:
- kind: authentication
  name: Deluxe Authentication
  slug: deluxe-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Deluxe Domain Security
  slug: deluxe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: deluxe-authenticate
  slug: deluxe-authenticate
  url: https://artifacts.apis.io/deluxe/skills/deluxe-authenticate.md
- name: deluxe-issue-an-invoice
  slug: deluxe-issue-an-invoice
  url: https://artifacts.apis.io/deluxe/skills/deluxe-issue-an-invoice.md
- name: deluxe-pull-settlement-reports
  slug: deluxe-pull-settlement-reports
  url: https://artifacts.apis.io/deluxe/skills/deluxe-pull-settlement-reports.md
- name: deluxe-subscribe-to-events
  slug: deluxe-subscribe-to-events
  url: https://artifacts.apis.io/deluxe/skills/deluxe-subscribe-to-events.md
- name: deluxe-take-a-card-payment
  slug: deluxe-take-a-card-payment
  url: https://artifacts.apis.io/deluxe/skills/deluxe-take-a-card-payment.md
- name: deluxe-vault-a-customer
  slug: deluxe-vault-a-customer
  url: https://artifacts.apis.io/deluxe/skills/deluxe-vault-a-customer.md
slug: deluxe
tags:
- Payments
- Merchant Services
- Card Processing
- ACH
- Invoicing
- Subscription
- Tokenization
- Webhook
- Reporting
- Data Analytics
- Marketing
- Small Business
website: https://www.deluxe.com
---
