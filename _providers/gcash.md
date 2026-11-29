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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Merchant-facing payment API for GCash mini programs — cashier payment, payment inquiry, refund and refund inquiry, plus OAuth2 user authorization (authCode -> applyToken). Signed requests (Client-Id +
  name: GCash Mini Program Open API
  slug: gcash-mini-program-open-api
artifact_total: 5
asyncapis:
- description: ''
  name: Gcash Payments Webhooks
  slug: gcash-payments-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://new.gcash.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apiportal.gcash.com
- group: docs
  title: ''
  type: Documentation
  url: https://miniprogram.gcash.com/docs/miniprogram_gcash/mpdev/openapi_overview
- group: docs
  title: ''
  type: APIReference
  url: https://miniprogram.gcash.com/docs/miniprogram_gcash/mpdev/api_api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://miniprogram.gcash.com/docs/miniprogram_gcash/mpdev/developer-guide
- group: operate
  title: ''
  type: Support
  url: https://gcash.com/business/api-portal-faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gcash.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gcash.com/privacy-notice
- group: auth
  href: https://artifacts.apis.io/gcash/authentication/gcash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gcash-authentication.yml
- group: design
  href: https://artifacts.apis.io/gcash/conventions/gcash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gcash-conventions.yml
- group: design
  href: https://artifacts.apis.io/gcash/conventions/gcash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gcash-conventions.yml
- group: design
  href: https://artifacts.apis.io/gcash/errors/gcash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gcash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gcash/asyncapi/gcash-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gcash-payments-webhooks.yml
- group: start
  href: https://artifacts.apis.io/gcash/sandbox/gcash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gcash-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/gcash/mcp/gcash-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gcash-mcp.yml
- group: design
  href: https://artifacts.apis.io/gcash/lifecycle/gcash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gcash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gcash/conformance/gcash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gcash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gcash/well-known/gcash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gcash-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gcash/well-known/gcash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gcash-security.txt
- group: auth
  title: ''
  type: Security
  url: https://gcash.com/vulnerability-disclosure-program/policy
- group: auth
  href: https://artifacts.apis.io/gcash/security/gcash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gcash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gcash/security/gcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gcash-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gcash/terms/gcash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gcash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gcash/privacy/gcash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gcash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gcash/eligibility/gcash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gcash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gcash/ai-preferences/gcash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gcash-ai-preferences.yml
created: '2026-07-17'
description: 'GCash (operated by Mynt / G-Xchange, Inc.) is the Philippines'' largest mobile wallet and e-money platform, offering payments, transfers, QR checkout, bills payment, savings, lending and insurance to tens of millions of users. For developers and businesses it exposes a partner-gated API surface: the GCash API Portal (discover and subscribe to API products such as In-Store QR, Webpay, GLife and Funds Disbursement) and the GCash Mini Program Open API, which lets merchants build in-app mini programs with cashier payments, refunds and user authorization. API requests are secured with per-request RSA256/ECC224 signatures plus an OAuth2 authorization-code user flow, with idempotent payment operations and asynchronous webhook notifications. This profile was seeded as a portfolio lead and enriched from GCash''s public developer documentation.'
image: https://logo.clearbit.com/gcash.com
layout: provider
modified: '2026-07-19'
name: GCash
nav: Providers
network: true
overview: 'GCash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Mobile Wallet, E-Money, and Fintech.


  The GCash catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  GCash''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 20 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    base: 35.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 52.4
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 36.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gcash/gcash-2026-07-25T215519.png
security:
- kind: authentication
  name: GCash Authentication
  slug: gcash-authentication
  summary_line: signature/oauth2 · 3 schemes
- kind: domain-security
  name: GCash Domain Security
  slug: gcash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GCash Vulnerability Disclosure
  slug: gcash-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gcash
tags:
- Company
- Payments
- Mobile Wallet
- E-Money
- Fintech
- Digital Payments
- Philippines
- QR Payments
website: https://new.gcash.com/
---
