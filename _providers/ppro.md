---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-11-28'
api_count: 11
apis:
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Authorization Endpoints API from PPRO — 5 operation(s) for authorization endpoints.
  name: PPRO Authorization Endpoints API
  slug: ppro-authorization-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Capture Endpoints API from PPRO — 2 operation(s) for capture endpoints.
  name: PPRO Capture Endpoints API
  slug: ppro-capture-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Endpoints for generating and retrieving dispute reports
  name: PPRO Dispute Reports API
  slug: ppro-dispute-reports-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Disputes API from PPRO — 6 operation(s) for disputes.
  name: PPRO Disputes API
  slug: ppro-disputes-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Enrollment Endpoints API from PPRO — 2 operation(s) for enrollment endpoints.
  name: PPRO Enrollment Endpoints API
  slug: ppro-enrollment-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Internal API from PPRO — 4 operation(s) for internal.
  name: PPRO Internal API
  slug: ppro-internal-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Merchant management
  name: PPRO Merchants API
  slug: ppro-merchants-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Agreement Revocations API from PPRO — 1 operation(s) for payment agreement revocations.
  name: PPRO Payment Agreement Revocations API
  slug: ppro-payment-agreement-revocations-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Agreements API from PPRO — 2 operation(s) for payment agreements.
  name: PPRO Payment Agreements API
  slug: ppro-payment-agreements-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The payment-charge-controller API from PPRO — 1 operation(s) for payment-charge-controller.
  name: PPRO Payment Charge Controller API
  slug: ppro-payment-charge-controller-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Charges API from PPRO — 1 operation(s) for payment charges.
  name: PPRO Payment Charges API
  slug: ppro-payment-charges-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Instruments API from PPRO — 2 operation(s) for payment instruments.
  name: PPRO Payment Instruments API
  slug: ppro-payment-instruments-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Sessions API from PPRO — 3 operation(s) for payment sessions.
  name: PPRO Payment Sessions API
  slug: ppro-payment-sessions-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Person management
  name: PPRO People API
  slug: ppro-people-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Platform management
  name: PPRO Platforms API
  slug: ppro-platforms-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: PSP management
  name: PPRO PS Ps API
  slug: ppro-psps-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Refund Endpoints API from PPRO — 2 operation(s) for refund endpoints.
  name: PPRO Refund Endpoints API
  slug: ppro-refund-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Void Endpoints API from PPRO — 2 operation(s) for void endpoints.
  name: PPRO Void Endpoints API
  slug: ppro-void-endpoints-api
artifact_total: 31
asyncapis:
- description: ''
  name: Ppro Webhooks
  slug: ppro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ppro/capabilities/ppro-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ppro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ppro/mcp/ppro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ppro-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.ppro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developerhub.ppro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developerhub.ppro.com/global-api/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developerhub.ppro.com/global-api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developerhub.ppro.com/global-api/docs/get-started
- group: auth
  href: https://artifacts.apis.io/ppro/authentication/ppro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ppro-authentication.yml
- group: design
  href: https://artifacts.apis.io/ppro/conventions/ppro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ppro-conventions.yml
- group: design
  href: https://artifacts.apis.io/ppro/conventions/ppro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ppro-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ppro/rate-limits/ppro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ppro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ppro/errors/ppro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ppro-problem-types.yml
- group: build
  href: https://artifacts.apis.io/ppro/errors/ppro-failure-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/ppro-failure-codes.yml
- group: design
  href: https://artifacts.apis.io/ppro/lifecycle/ppro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ppro-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ppro.com/
- group: operate
  href: https://artifacts.apis.io/ppro/changelog/ppro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ppro-changelog.yml
- group: start
  href: https://artifacts.apis.io/ppro/sandbox/ppro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ppro-sandbox.yml
- group: build
  href: https://artifacts.apis.io/ppro/packages/ppro-packages.yml
  title: ''
  type: Packages
  url: packages/ppro-packages.yml
- group: build
  href: https://artifacts.apis.io/ppro/packages/ppro-packages.yml
  title: ''
  type: SDKs
  url: packages/ppro-packages.yml
- group: design
  href: https://artifacts.apis.io/ppro/components/ppro-components.yml
  title: ''
  type: Components
  url: components/ppro-components.yml
- group: design
  href: https://artifacts.apis.io/ppro/data-model/ppro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ppro-data-model.yml
- group: design
  href: https://artifacts.apis.io/ppro/conformance/ppro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ppro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ppro/security/ppro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ppro-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ppro.com/
- group: agent
  href: https://artifacts.apis.io/ppro/well-known/ppro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ppro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ppro/llms/ppro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ppro-llms.txt
- group: agent
  href: https://artifacts.apis.io/ppro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/pprodev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PPRO
- group: company
  title: ''
  type: Blog
  url: https://www.ppro.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.ppro.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.ppro.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ppro.com/legal/payment-services-agreement-general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ppro.com/legal/privacy-notice/
- group: commercial
  href: https://artifacts.apis.io/ppro/plans/ppro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ppro-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/ppro/terms/ppro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ppro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ppro/privacy/ppro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ppro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ppro/compliance/ppro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ppro-compliance.yml
- group: other
  href: https://artifacts.apis.io/ppro/eligibility/ppro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ppro-eligibility.yml
created: '2026-08-26'
description: PPRO is a local payments infrastructure company that lets payment service providers, acquirers, platforms and enterprise merchants accept the payment methods consumers actually use in their own market — bank redirects such as iDEAL, BLIK, Przelewy24 and Pay By Bank, wallets such as Alipay, WeChat Pay, Amazon Pay, Cash App Pay, TWINT and Swish, cash and voucher rails such as Boleto, OXXO, Multibanco and Indomaret, SEPA Direct Debit, Pix, UPI, BNPL and stablecoins — through a single REST integration. The PPRO Global API is an OpenAPI 3.1 platform built around four core objects (payment charges, payment instruments, payment agreements and payment sessions) plus captures, refunds, voids, fund statuses, disputes and chargebacks, with CloudEvents 1.0.2 webhooks, an idempotency-key contract, a documented token-bucket rate limit, a Drop-in Checkout component library and a hosted Model Context Protocol server so coding agents can call the platform directly.
finops:
- has_sources: true
  method: derived
  name: PPRO Finops
  primary_unit: ''
  service_category: ''
  slug: ppro-finops
  template: true
image: https://files.readme.io/920bf80-ppro_logo_black.svg
layout: provider
mcp_servers:
- description: PPRO publishes a first-party, hosted Model Context Protocol server that fronts the Global API. It is a streamable-HTTP MCP server (serverInfo global-api-mcp 1.0.0, protocolVersion 2025-06-18) exposing
  name: PPRO Global API MCP Server
  slug: ppro-global-api-mcp-server
modified: '2026-08-26'
name: PPRO
nav: Providers
network: true
overview: 'PPRO publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Authorization Endpoints API, Capture Endpoints API, Dispute Reports API, and 15 more. Tagged areas include Payments, Local Payment Methods, Financial Services, Fintech, and Acquiring.


  The PPRO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PPRO''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 32 more developer resources.'
plans:
- name: PPRO Plans Pricing
  plan_count: 0
  slug: ppro-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: PPRO Rate Limits
  slug: ppro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PPRO API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: ppro-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 61.6
    developer_ergonomics: 64.9
    discoverability: 80.0
    operational_transparency: 69.0
  previous_composite: 56.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ppro/ppro-2026-09-02T151851.png
security:
- kind: authentication
  name: PPRO Authentication
  slug: ppro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PPRO Domain Security
  slug: ppro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PPRO Vulnerability Disclosure
  slug: ppro-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: PPRO Trust Center
  slug: ppro-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: ppro-collect-a-local-payment
  slug: ppro-collect-a-local-payment
- name: ppro-handle-a-dispute
  slug: ppro-handle-a-dispute
- name: ppro-set-up-recurring-payments
  slug: ppro-set-up-recurring-payments
slug: ppro
tags:
- Payments
- Local Payment Methods
- Financial Services
- Fintech
- Acquiring
- Checkout
- E-Commerce
- Digital Wallet
- Recurring Payments
- Disputes
- Chargebacks
- Company
website: https://www.ppro.com/
---
