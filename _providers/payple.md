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
    agent_skills: false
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
    idempotency: documented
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Payple REST payment API (v2) for card, bank-account, recurring/billing-key, link, verification, and payout (Hub) operations, plus the hosted payment window.
  name: Payple Payment API
  slug: payple-payment-api
artifact_total: 4
asyncapis:
- description: ''
  name: Payple Webhooks
  slug: payple-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://payple.kr
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.payple.kr
- group: docs
  title: ''
  type: Documentation
  url: https://developer.payple.kr
- group: docs
  title: ''
  type: APIReference
  url: https://developer.payple.kr/parameters/domestic-card/app
- group: operate
  title: ''
  type: Support
  url: https://developer.payple.kr/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PAYPLECORP
- group: company
  title: ''
  type: Blog
  url: https://github.com/PAYPLECORP/Blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/PAYPLECORP/policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/PAYPLECORP/policies
- group: start
  title: ''
  type: Login
  url: https://accounts.payple.kr
- group: build
  href: https://artifacts.apis.io/payple/packages/payple-packages.yml
  title: ''
  type: Packages
  url: packages/payple-packages.yml
- group: build
  href: https://artifacts.apis.io/payple/packages/payple-packages.yml
  title: ''
  type: SDKs
  url: packages/payple-packages.yml
- group: auth
  href: https://artifacts.apis.io/payple/authentication/payple-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payple-authentication.yml
- group: design
  href: https://artifacts.apis.io/payple/errors/payple-response-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/payple-response-codes.yml
- group: build
  href: https://artifacts.apis.io/payple/errors/payple-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/payple-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/payple/sandbox/payple-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payple-sandbox.yml
- group: design
  href: https://artifacts.apis.io/payple/conventions/payple-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payple-conventions.yml
- group: design
  href: https://artifacts.apis.io/payple/conventions/payple-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payple-conventions.yml
- group: design
  href: https://artifacts.apis.io/payple/lifecycle/payple-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payple-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/payple/conformance/payple-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payple-conformance.yml
- group: auth
  href: https://artifacts.apis.io/payple/conformance/payple-conformance.yml
  title: ''
  type: Compliance
  url: conformance/payple-conformance.yml
- group: design
  href: https://artifacts.apis.io/payple/asyncapi/payple-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/payple-webhooks.yml
- group: design
  href: https://artifacts.apis.io/payple/components/payple-components.yml
  title: ''
  type: Components
  url: components/payple-components.yml
- group: auth
  href: https://artifacts.apis.io/payple/security/payple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payple-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/payple/llms/payple-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payple-llms.txt
- group: commercial
  href: https://artifacts.apis.io/payple/terms/payple-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payple-terms-of-service.yml
created: '2026-07-17'
description: Payple (페이플) is a South Korean payment gateway (PG) and fintech provider that lets merchants accept online payments across domestic and international cards, real-time bank-account payments, recurring / billing-key charges, link payments, identity verification, and settlement / payout (Hub) services. Integration is offered through a hosted payment window initialized in the browser with a public client key, plus a server-side REST API (v2) authorized with partner credentials (PCD_CST_ID / PCD_CUST_KEY). Payple is a registered Korean electronic financial business with an Innovative Financial Service (혁신금융서비스) designation, and it publishes official language sample source, policy documents, and a developer center. This profile was enriched by the API Evangelist pipeline from the Payple developer center and the PAYPLECORP GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payple.png
layout: provider
modified: '2026-07-20'
name: Payple
nav: Providers
network: true
overview: 'Payple is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payment Gateway, Fintech, and South Korea.


  The Payple catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Payple''s developer surface includes documentation, API reference, support, engineering blog, authentication, sandbox, and 20 more developer resources.'
random_paper: 11
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 40.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 40.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payple/payple-2026-08-07T191656.png
security:
- kind: authentication
  name: Payple Authentication
  slug: payple-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Payple Domain Security
  slug: payple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payple
tags:
- Company
- Payments
- Payment Gateway
- Fintech
- South Korea
- Recurring Payments
- Billing
- Cards
- Bank Transfers
website: https://payple.kr
---
