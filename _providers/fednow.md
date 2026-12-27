---
access_model:
  confidence: high
  label: Fee-based · Participation gated to financial institutions
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - fees
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Account Management API letting a participating financial institution programmatically retrieve its FedNow master account balance information. Documented on the FedLine Developer portal as one of the o
  name: FedNow Account Balance API
  slug: fednow-account-balance-api
- description: Risk Mitigation API providing fraud-prevention and risk signals across the FedNow network to participating institutions. Documented on the FedLine Developer portal as an optional FedNow REST API; acce
  name: FedNow Network Intelligence API
  slug: fednow-network-intelligence-api
- description: Service Management API returning the current list of FedNow Service participants so an institution can confirm reachable routing endpoints before sending a payment. Documented on the FedLine Developer
  name: FedNow Participant List API
  slug: fednow-participant-list-api
- description: Service Management API used to verify connectivity and availability of the FedNow Service from a participant's connection. Documented on the FedLine Developer portal as an optional FedNow REST API; ac
  name: FedNow Ping API
  slug: fednow-ping-api
- description: The core scheme messaging surface of the FedNow Service. FedNow is ISO 20022 native and defines message types for customer credit transfers, requests for payment, interbank liquidity transfers, and sy
  name: FedNow ISO 20022 Message Specifications
  slug: fednow-iso-20022-message-specifications
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/fednow/security/fednow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fednow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frbservices.org/financial-services/fednow
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.frbservices.org/fedline-solutions/fedline-developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.frbservices.org/resources/financial-services/fednow
- group: docs
  title: ''
  type: APIReference
  url: https://www.frbservices.org/fedline-solutions/fedline-developer/fednow-apis
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frbservices.org/resources/fees/fednow-2026
- group: start
  title: ''
  type: SignUp
  url: https://www.frbservices.org/forms/fednow-service
- group: operate
  title: ''
  type: Support
  url: https://www.frbservices.org/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://www.frbservices.org/fedline-solutions/fedline-developer/sign-up
- group: company
  title: ''
  type: Blog
  url: https://www.frbservices.org/news/fed360
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frbservices.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.frbservices.org/terms/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.frbservices.org/app/status/serviceStatus.do
- group: auth
  href: https://artifacts.apis.io/fednow/authentication/fednow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fednow-authentication.yml
- group: design
  href: https://artifacts.apis.io/fednow/conformance/fednow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fednow-conformance.yml
- group: design
  href: https://artifacts.apis.io/fednow/lifecycle/fednow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fednow-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fednow/changelog/fednow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fednow-changelog.yml
- group: start
  href: https://artifacts.apis.io/fednow/sandbox/fednow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fednow-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/fednow/well-known/fednow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fednow-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fednow/llms/fednow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fednow-llms.txt
- group: other
  href: https://artifacts.apis.io/fednow/privacy/fednow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fednow-privacy-policy.yml
created: '2026-07-24'
description: 'The FedNow Service is an instant payments rail operated by the Federal Reserve Banks, launched in July 2023 to move funds between U.S. financial institutions in real time, 24 hours a day, 365 days a year, with immediate interbank settlement in central bank money. It is ISO 20022 native and is one of three domestic U.S. rails alongside The Clearing House''s RTP network and the ACH network. FedNow is a scheme operator, not a consumer-facing PSP; participating banks and credit unions connect over FedLine (Direct or Advantage), exchange ISO 20022 messages for customer credit transfers, requests for payment, liquidity transfers and system/account reporting, and may optionally use a small set of FedNow REST APIs (Account Balance, Network Intelligence, Participant List, Ping) exposed through the credential-gated FedLine Developer portal. Its public developer surface is documentation- and rulebook-first: ISO 20022 message specifications live behind SWIFT MyStandards and API access
  is restricted to enrolled institutions, so there is no open, self-serve public API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: FedNow Service
nav: Providers
network: true
overview: 'FedNow Service is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United States, Real-Time Payments, Instant Payments, and ISO 20022.


  FedNow Service''s developer surface includes documentation, API reference, pricing, signup flow, support, getting-started guide, engineering blog, and 14 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 19.5
      score: 26.9
      weight: 0.15
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 69.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fednow/fednow-2026-07-25T214316.png
security:
- kind: authentication
  name: FedNow Service Authentication
  slug: fednow-authentication
  summary_line: mutualTLS/apiKey · 3 schemes
- kind: domain-security
  name: FedNow Service Domain Security
  slug: fednow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fednow
tags:
- Payments
- United States
- Real-Time Payments
- Instant Payments
- ISO 20022
- Account-to-Account
- Scheme Operator
- Federal Reserve
website: https://www.frbservices.org/financial-services/fednow
---
