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
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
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
  score: 25.2
  scored_at: '2026-11-28'
api_count: 5
apis:
- description: The core RESTful payment API of the ACI Open Payment Platform (PAY.ON gateway). Server-to-Server integration lets merchants and PSPs run end-to-end payment workflows — preauthorization, debit, capture
  name: ACI Open Payment Platform — Server-to-Server API
  slug: open-payment-platform-server-to-server
- description: COPYandPAY is ACI's secure, PCI-friendly embedded payments widget for merchants and integrators. It renders a hosted card and alternative-payment form that tokenizes and submits sensitive data directl
  name: ACI COPYandPAY
  slug: copyandpay
- description: BackOffice operations on the Open Payment Platform let integrators process and manage previously authorized transactions — captures, refunds, reversals, and related post-authorization actions — via th
  name: ACI BackOffice API
  slug: backoffice
- description: Pay By Link lets merchants create secure, customizable hosted payment link pages and collect payments without a full checkout integration, built on the Open Payment Platform gateway.
  name: ACI Pay By Link API
  slug: pay-by-link
- description: The ACI Mobile SDK lets developers accept payments inside native mobile apps, wrapping the Open Payment Platform's card and alternative-payment flows with device-side tokenization and 3-D Secure suppo
  name: ACI Mobile SDK
  slug: mobile-sdk
artifact_total: 9
asyncapis:
- description: ''
  name: Aci Worldwide Webhooks
  slug: aci-worldwide-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aciworldwide.com/feed
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.aciworldwide.com/integrations/agentic/mcp-server
- group: auth
  href: https://artifacts.apis.io/aci-worldwide/security/aci-worldwide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aci-worldwide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aciworldwide.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aciworldwide.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aciworldwide.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aciworldwide.com/reference/parameters
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aciworldwide.com/integrations/widget
- group: operate
  title: ''
  type: Support
  url: https://docs.aciworldwide.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.aciworldwide.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aciworldwide.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aciworldwide.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/aci-worldwide/authentication/aci-worldwide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aci-worldwide-authentication.yml
- group: design
  href: https://artifacts.apis.io/aci-worldwide/conventions/aci-worldwide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aci-worldwide-conventions.yml
- group: design
  href: https://artifacts.apis.io/aci-worldwide/errors/aci-worldwide-result-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aci-worldwide-result-codes.yml
- group: build
  href: https://artifacts.apis.io/aci-worldwide/errors/aci-worldwide-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/aci-worldwide-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/aci-worldwide/asyncapi/aci-worldwide-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aci-worldwide-webhooks.yml
- group: design
  href: https://artifacts.apis.io/aci-worldwide/lifecycle/aci-worldwide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aci-worldwide-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aciworldwide.com/reference/release-notes
- group: operate
  href: https://artifacts.apis.io/aci-worldwide/changelog/aci-worldwide-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aci-worldwide-changelog.yml
- group: start
  href: https://artifacts.apis.io/aci-worldwide/sandbox/aci-worldwide-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aci-worldwide-sandbox.yml
- group: design
  href: https://artifacts.apis.io/aci-worldwide/components/aci-worldwide-components.yml
  title: ''
  type: Components
  url: components/aci-worldwide-components.yml
- group: design
  href: https://artifacts.apis.io/aci-worldwide/conformance/aci-worldwide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aci-worldwide-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aci-worldwide/conformance/aci-worldwide-conformance.yml
  title: ''
  type: Compliance
  url: conformance/aci-worldwide-conformance.yml
- group: build
  href: https://artifacts.apis.io/aci-worldwide/packages/aci-worldwide-packages.yml
  title: ''
  type: Packages
  url: packages/aci-worldwide-packages.yml
- group: build
  href: https://artifacts.apis.io/aci-worldwide/packages/aci-worldwide-packages.yml
  title: ''
  type: SDKs
  url: packages/aci-worldwide-packages.yml
- group: agent
  href: https://artifacts.apis.io/aci-worldwide/llms/aci-worldwide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aci-worldwide-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aci-worldwide/terms/aci-worldwide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aci-worldwide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aci-worldwide/privacy/aci-worldwide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aci-worldwide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aci-worldwide/eligibility/aci-worldwide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aci-worldwide-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aci-worldwide/ai-preferences/aci-worldwide-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aci-worldwide-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aci-worldwide/data-license/aci-worldwide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aci-worldwide-data-license.yml
created: '2026-07-24'
description: 'ACI Worldwide (NASDAQ: ACIW) is a US-headquartered payment-software company that builds real-time payment, card, merchant/eCommerce, and bill-payment technology for banks, processors, merchants, and billers around the world. Its enterprise portfolio spans BASE24 card and ATM switching, the ACI Enterprise Payments Platform for real-time and ISO 20022 account-to-account rails, and ACI Speedpay bill payment — most of which ship as licensed, on-premise or hosted software rather than public self-serve APIs. ACI''s genuinely API-native surface is the ACI Open Payment Platform (the PAY.ON global payment gateway): a unified RESTful API documented at docs.aciworldwide.com that lets merchants and PSPs accept and manage card and alternative-payment transactions through Server-to-Server, COPYandPAY, Mobile SDK, BackOffice, and Pay By Link integrations, authenticated with an Authorization Bearer access token plus a channel entityId and complemented by PAYMENT and REGISTRATION webhook notifications.
  Its home market is the United States, inside the deep, fragmented, API-native US payments landscape.'
image: https://www.aciworldwide.com/wp-content/uploads/2021/05/cropped-android-chrome-512x512-1-192x192.png
layout: provider
mcp_servers:
- description: ''
  name: ACI Worldwide MCP Server
  slug: mcp-server
modified: '2026-10-06'
name: ACI Worldwide
nav: Providers
network: true
overview: 'ACI Worldwide is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United States, Payment Gateway, Payment Processing, and Acquiring.


  The ACI Worldwide catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ACI Worldwide''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 25 more developer resources.'
random_paper: 23
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 19.5
      score: 33.9
      weight: 0.15
    base: 44.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 71.4
    discoverability: 76.7
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 46.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aci-worldwide/aci-worldwide-2026-07-25T181458.png
security:
- kind: authentication
  name: ACI Worldwide Authentication
  slug: aci-worldwide-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: ACI Worldwide Domain Security
  slug: aci-worldwide-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aci-worldwide
tags:
- Payments
- United States
- Payment Gateway
- Payment Processing
- Acquiring
- Card Payments
- E-Commerce
- Fraud Prevention
- Tokenization
- 3D Secure
- Bill Payments
- Real-Time Payments
- ISO 20022
website: https://www.aciworldwide.com/
---
