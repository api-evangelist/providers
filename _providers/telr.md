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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Telr Agentic Access
  operation_count: 5
  slug: telr-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- description: Marketplace / split-payment Service API for sub-merchant onboarding, multi-split payments, debit/credit of sub-merchant accounts, payouts, and transaction reconciliation. Authenticated with HTTP Basic
  name: Telr Accounts and Split Payments API
  slug: telr-accounts-split-payments-api
- description: Remote creation of QuickLink payment links and e-invoices with extra data fields, for merchants who collect payment without a full checkout integration.
  name: Telr QuickLink and E-Invoicing API
  slug: telr-quicklink-einvoicing-api
- description: EMV Secure Remote Commerce (Click to Pay) checkout, available as a seamless integration or through the remote JSON API for tokenized card-on-file payments.
  name: Telr Click to Pay (C2P) API
  slug: telr-click-to-pay-api
- baseURL: https://secure.telr.com/gateway
  baseurl_source: declared
  description: Repeat billing / recurring agreement management.
  name: Telr Agreements API
  phrasing_intents:
  - id: manageAgreement
    intent: Create, amend or charge a repeat-billing agreement
    question: How do I set up a recurring charge against a stored card?
  phrasing_ops: 1
  slug: telr-agreements-api
- baseURL: https://secure.telr.com/gateway
  baseurl_source: declared
  description: Redirect-based hosted checkout (order.json).
  name: Telr Hosted Payment Page API
  phrasing_intents:
  - id: createHostedOrder
    intent: Create or check a hosted payment order
    question: How do I send a customer to a hosted payment page?
  phrasing_ops: 1
  slug: telr-hosted-payment-page-api
- baseURL: https://secure.telr.com/gateway
  baseurl_source: declared
  description: Newer REST order API with HTTP Basic auth.
  name: Telr Payments API
  phrasing_intents:
  - id: createOrder
    intent: Create a payment order
    question: How do I create a new payment order through the REST API?
  - id: getOrder
    intent: Get a payment order's status
    question: What is the current status of a payment order?
  phrasing_ops: 2
  slug: telr-payments-api-api
- baseURL: https://secure.telr.com/gateway
  baseurl_source: declared
  description: Direct server-to-server card and wallet transactions (remote.json).
  name: Telr Remote API
  phrasing_intents:
  - id: createRemoteTransaction
    intent: Process a remote card or wallet sale
    question: How do I take a card payment server to server without a checkout page?
  phrasing_ops: 1
  slug: telr-remote-api
artifact_total: 28
asyncapis:
- description: ''
  name: Telr Webhooks
  slug: telr-webhooks
collections:
- collection_type: postman
  name: Telr Payment Gateway Agreements API
  slug: postman-telr-agreements-api
- collection_type: postman
  name: Telr Payment Gateway Agreements Hosted Payment Page API
  slug: postman-telr-hosted-payment-page-api
- collection_type: postman
  name: Telr Payment Gateway Agreements Payments API API
  slug: postman-telr-payments-api-api
- collection_type: postman
  name: Telr Payment Gateway Agreements Remote API
  slug: postman-telr-remote-api
- collection_type: open
  name: Telr Payment Gateway Agreements API
  slug: open-telr-agreements-api
- collection_type: open
  name: Telr Payment Gateway Agreements Hosted Payment Page API
  slug: open-telr-hosted-payment-page-api
- collection_type: open
  name: Telr Payment Gateway Agreements Payments API API
  slug: open-telr-payments-api-api
- collection_type: open
  name: Telr Payment Gateway Agreements Remote API
  slug: open-telr-remote-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://telr.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/telr/capabilities/telr-capability-edges.yml
  title: Telr Business Capability Map
  type: CapabilityMap
  url: capabilities/telr-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/telr/overview
- group: agent
  href: https://artifacts.apis.io/telr/agentic-access/telr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telr/security/telr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/telr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/telr/security/telr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/telr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telr/security/telr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telr/authentication/telr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://telr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.telr.com/
- group: commercial
  href: https://artifacts.apis.io/telr/plans/telr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/telr/rate-limits/telr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/telr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/telr/finops/telr-finops.yml
  title: ''
  type: FinOps
  url: finops/telr-finops.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telr
- group: company
  title: ''
  type: Blog
  url: https://telr.com/blog/
- group: build
  href: https://artifacts.apis.io/telr/packages/telr-packages.yml
  title: ''
  type: Packages
  url: packages/telr-packages.yml
- group: build
  href: https://artifacts.apis.io/telr/packages/telr-packages.yml
  title: ''
  type: SDKs
  url: packages/telr-packages.yml
- group: agent
  href: https://artifacts.apis.io/telr/llms/telr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telr-llms.txt
- group: agent
  href: https://artifacts.apis.io/telr/mcp/telr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/telr-mcp.yml
- group: other
  href: https://artifacts.apis.io/telr/overlays/telr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/telr-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/telr/conformance/telr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telr-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://telr.com/secure
- group: design
  href: https://artifacts.apis.io/telr/errors/telr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telr-problem-types.yml
- group: build
  href: https://artifacts.apis.io/telr/errors/telr-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/telr-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/telr/lifecycle/telr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telr/conventions/telr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telr-conventions.yml
- group: start
  href: https://artifacts.apis.io/telr/sandbox/telr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telr-sandbox.yml
- group: design
  href: https://artifacts.apis.io/telr/data-model/telr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telr-data-model.yml
- group: design
  href: https://artifacts.apis.io/telr/asyncapi/telr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telr-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/telr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/telr/collections/telr.postman_collection.json
  title: ''
  type: Postman
  url: collections/telr.postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Telr-PG
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.telr.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.telr.com/reference/get-started
- group: operate
  title: ''
  type: Support
  url: https://telr.com/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://telr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://telr.com/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://telr.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telr.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/telr/terms/telr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telr/privacy/telr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telr/compliance/telr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/telr-compliance.yml
- group: other
  href: https://artifacts.apis.io/telr/eligibility/telr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telr-eligibility.yml
created: '2026-07-17'
description: Telr is a Dubai-headquartered online payment gateway operating across the MENA region (UAE, Saudi Arabia, Bahrain, Jordan), supporting 120+ currencies and 30 languages. Its HTTPS/JSON gateway exposes a Hosted Payment Page, a Remote (direct) card and wallet API, repeat-billing agreements, mobile SDKs, and a newer REST Payments API - all PCI DSS v4.0 Level 1 and NESA certified.
finops:
- has_sources: true
  method: derived
  name: Telr Finops
  primary_unit: monthly fee
  service_category: ''
  slug: telr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telr.png
layout: provider
modified: '2026-10-06'
name: Telr
nav: Providers
network: true
overview: 'Telr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agreements API, Hosted Payment Page API, Payments API, and 4 more. Tagged areas include Payments, Payment Gateway, Fintech, MENA, and United Arab Emirates.


  The Telr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Telr''s developer surface includes authentication, documentation, engineering blog, sandbox, getting-started guide, support, pricing, and 36 more developer resources.'
plans:
- name: Telr Plans Pricing
  plan_count: 8
  slug: telr-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Telr Rate Limits
  slug: telr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Telr API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: telr-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.82
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 57.3
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/telr/telr-2026-08-17T082306.png
security:
- kind: authentication
  name: Telr Authentication
  slug: telr-authentication
  summary_line: http/custom · 2 schemes
- kind: domain-security
  name: Telr Domain Security
  slug: telr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Telr Vulnerability Disclosure
  slug: telr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Telr Trust Center
  slug: telr-trust-center
  summary_line: PCI DSS v4.0 Level 1, NESA, Central Bank of the UAE Retail Payment Services License, 3-D Secure, GDPR
skill_count: 3
skills:
- name: Telr hosted payment page checkout
  slug: telr-hosted-checkout
  url: https://artifacts.apis.io/telr/skills/telr-hosted-checkout.md
- name: Telr direct (remote) card or wallet transaction
  slug: telr-remote-transaction
  url: https://artifacts.apis.io/telr/skills/telr-remote-transaction.md
- name: Telr repeat-billing agreement management
  slug: telr-repeat-billing
  url: https://artifacts.apis.io/telr/skills/telr-repeat-billing.md
slug: telr
tags:
- Payments
- Payment Gateway
- Fintech
- MENA
- United Arab Emirates
website: https://telr.com/
---
