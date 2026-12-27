---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server-to-server REST API for Sunbit partners and SaaS platforms. Covers pre-qualification links, "As Low As" payment estimation, Text to Pay-Over-Time SMS links, checkout transaction initialization a
  name: Sunbit Partner API
  slug: sunbit-partner-api
- description: 'Hosted, asynchronously loaded browser SDK (the SUNBIT global) that renders Sunbit''s client-side surfaces: the "As Low As" estimate text element and disclaimer, the check-financing-options link, the Ch'
  name: Sunbit JavaScript SDK
  slug: sunbit-javascript-sdk
artifact_total: 11
asyncapis:
- description: ''
  name: Sunbit Webhooks
  slug: sunbit-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://sunbit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sunbit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sunbit.com/docs/overview/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sunbit.com/docs/api-integrations/sunbit-pre-qualification
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sunbit.com/docs/overview/getting-started
- group: company
  title: ''
  type: Blog
  url: https://sunbit.com/knowledge-center/
- group: operate
  title: ''
  type: Support
  url: https://sunbit.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://sunbit.com/im-a-merchant/become-a-partner/
- group: commercial
  title: ''
  type: Pricing
  url: https://sunbit.com/rates_and_terms/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunbit.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunbit.com/consumer_privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sunbit.com/
- group: build
  title: ''
  type: Integrations
  url: https://sunbit.com/integration-partners/
- group: auth
  href: https://artifacts.apis.io/sunbit/authentication/sunbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunbit-authentication.yml
- group: design
  href: https://artifacts.apis.io/sunbit/conventions/sunbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sunbit-conventions.yml
- group: design
  href: https://artifacts.apis.io/sunbit/errors/sunbit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunbit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sunbit/asyncapi/sunbit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sunbit-webhooks.yml
- group: start
  href: https://artifacts.apis.io/sunbit/sandbox/sunbit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sunbit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sunbit/components/sunbit-components.yml
  title: ''
  type: Components
  url: components/sunbit-components.yml
- group: build
  href: https://artifacts.apis.io/sunbit/packages/sunbit-packages.yml
  title: ''
  type: Packages
  url: packages/sunbit-packages.yml
- group: build
  href: https://artifacts.apis.io/sunbit/packages/sunbit-packages.yml
  title: ''
  type: SDKs
  url: packages/sunbit-packages.yml
- group: design
  href: https://artifacts.apis.io/sunbit/data-model/sunbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunbit-data-model.yml
- group: design
  href: https://artifacts.apis.io/sunbit/conformance/sunbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunbit-conformance.yml
- group: design
  href: https://artifacts.apis.io/sunbit/lifecycle/sunbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sunbit-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/sunbit/well-known/sunbit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunbit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sunbit/well-known/sunbit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sunbit-security.txt
- group: auth
  href: https://artifacts.apis.io/sunbit/security/sunbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sunbit-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://sunbit.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/sunbit/security/sunbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunbit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sunbit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sunbit/llms/sunbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunbit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sunbit/terms/sunbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sunbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sunbit/privacy/sunbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunbit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sunbit/eligibility/sunbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sunbit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sunbit/data-license/sunbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sunbit-data-license.yml
created: '2026-07-31'
description: 'Sunbit is a Los Angeles based financial technology company that builds point-of-sale buy now, pay-over-time financing for everyday needs — auto service and dealerships, dental, eyewear, veterinary, med spa, home services, and general retail. Merchants and SaaS platforms integrate Sunbit through a partner API and a hosted JavaScript SDK covering four products: Pre-Qualification (send a customer a no-hard-credit-check qualification link), Sunbit Estimate (an "As Low As" monthly payment shown on a price, estimate or invoice), Checkout (Sunbit added as a payment method via a tokenized server-to-server flow and a modal), and Text to Pay-Over-Time (an SMS payment link). The platform also exposes merchant onboarding, transaction lookup, void and partial refund, reporting, and HMAC-SHA256 signed webhooks. Loans are originated through regulated bank partners.'
image: https://sunbit.com/wp-content/uploads/2021/06/sunbit-logo.png
layout: provider
modified: '2026-07-31'
name: Sunbit
nav: Providers
network: true
overview: 'Sunbit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Buy Now Pay Later, Point of Sale Financing, Consumer Lending, Payments, and Fintech.


  The Sunbit catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sunbit''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, pricing, and 28 more developer resources.'
random_paper: 21
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 43.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.71
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 44.7
  provenance:
    conformance: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunbit/sunbit-2026-08-17T082155.png
security:
- kind: authentication
  name: Sunbit Authentication
  slug: sunbit-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Sunbit Domain Security
  slug: sunbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sunbit Vulnerability Disclosure
  slug: sunbit-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: Take a Sunbit checkout payment
  slug: sunbit-checkout-transaction
  url: https://artifacts.apis.io/sunbit/skills/sunbit-checkout-transaction.md
- name: Onboard a merchant location to Sunbit
  slug: sunbit-onboard-merchant
  url: https://artifacts.apis.io/sunbit/skills/sunbit-onboard-merchant.md
- name: Pre-qualify a Sunbit customer
  slug: sunbit-prequalify-customer
  url: https://artifacts.apis.io/sunbit/skills/sunbit-prequalify-customer.md
- name: Verify a Sunbit webhook signature
  slug: sunbit-verify-webhook-signature
  url: https://artifacts.apis.io/sunbit/skills/sunbit-verify-webhook-signature.md
- name: Void or partially refund a Sunbit transaction
  slug: sunbit-void-and-refund
  url: https://artifacts.apis.io/sunbit/skills/sunbit-void-and-refund.md
slug: sunbit
tags:
- Buy Now Pay Later
- Point of Sale Financing
- Consumer Lending
- Payments
- Fintech
- Checkout
- Merchant Onboarding
- Webhook
- Automotive
- Dental
- Veterinary
- Eyewear
- Healthcare Financing
- Embedded Finance
website: https://sunbit.com/
---
