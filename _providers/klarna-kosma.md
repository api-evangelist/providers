---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    openapi_examples: documented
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The XS2A API is the server-side endpoint set used by TPPs and merchants to create and control Open Banking sessions and flows under PSD2. The XS2A API drives Account Information Services (AIS) for ret
  name: Klarna Kosma XS2A API
  slug: klarna-kosma-xs2a-api
- description: The Auth API is the client-session companion to the XS2A API. Whenever the Open Banking flow requires consumer interaction (bank selection, strong customer authentication, multi-step form completion),
  name: Klarna Kosma Auth API
  slug: klarna-kosma-auth-api
- description: The Consent API exposes the PSD2 consent lifecycle so TPPs can list, inspect, refresh, and revoke the consents granted by Payment Service Users (PSU). PSD2 obliges Klarna Kosma and its clients to keep
  name: Klarna Kosma Consent API
  slug: klarna-kosma-consent-api
- description: Kosma Insights turns raw Open Banking transaction data into categorised spend, income, and affordability signals. Insights covers 200+ spend categories and surfaces income streams, recurring outflows,
  name: Klarna Kosma Insights API
  slug: klarna-kosma-insights-api
- description: Kosma KYC layers account ownership and identity verification on top of the Kosma AIS connectivity. It confirms that the consumer authenticating against their bank is the legitimate account holder, ret
  name: Klarna Kosma KYC API
  slug: klarna-kosma-kyc-api
- description: 'Kosma Payments is the white-labeled PSD2 Payment Initiation Service (PIS) product. It lets merchants and platforms trigger account-to-account bank transfers directly from a consumer''s bank, bypassing '
  name: Klarna Kosma Payments API
  slug: klarna-kosma-payments-api
artifact_total: 23
common:
- group: company
  title: ''
  type: Website
  url: https://www.klarna.com/
- group: auth
  href: https://artifacts.apis.io/klarna-kosma/security/klarna-kosma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/klarna-kosma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/klarna-kosma/security/klarna-kosma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klarna-kosma-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.klarna.com/kosma/
- group: docs
  title: Klarna Open Banking Documentation
  type: Documentation
  url: https://docs.openbanking.klarna.com/
- group: start
  title: Klarna Open Banking Introduction
  type: GettingStarted
  url: https://docs.openbanking.klarna.com/index.html
- group: docs
  title: XS2A API URLs and Environments
  type: Documentation
  url: https://docs.openbanking.klarna.com/xs2a/urls.html
- group: auth
  title: XS2A Authentication
  type: Authentication
  url: https://docs.openbanking.klarna.com/xs2a/authentication.html
- group: start
  title: PSD2 Test Bank
  type: Sandbox
  url: https://docs.openbanking.klarna.com/xs2a/test-bank-psd2.html
- group: start
  title: Test Banks
  type: Sandbox
  url: https://docs.openbanking.klarna.com/xs2a/test-banks.html
- group: docs
  title: ASPSP Onboarding
  type: Documentation
  url: https://docs.openbanking.klarna.com/xs2a/onboarding_aspsps.html
- group: docs
  title: Go-Live Guide
  type: Documentation
  url: https://docs.openbanking.klarna.com/xs2a/branded-go-live.html
- group: docs
  title: Components Overview
  type: Documentation
  url: https://docs.openbanking.klarna.com/xs2a/components.html
- group: docs
  title: XS2A App
  type: Documentation
  url: https://docs.openbanking.klarna.com/xs2a/xs2a-app.html
- group: build
  title: Form Examples
  type: CodeExamples
  url: https://docs.openbanking.klarna.com/xs2a/xs2a-form/examples.html
- group: operate
  title: Klarna Kosma Launch Announcement (March 2022)
  type: PressRelease
  url: https://www.klarna.com/international/press/klarna-launches-klarna-kosma-sub-brand-and-business-unit-to-harness-rapid-growth-of-open-banking-platform/
- group: operate
  title: Klarna Open Banking Platform Launch
  type: PressRelease
  url: https://www.klarna.com/international/press/klarna-launches-open-banking-platform/
- group: operate
  title: Klarna Press
  type: PressRelease
  url: https://www.klarna.com/international/press/
- group: docs
  title: Klarna AB Open Banking UK Listing
  type: Documentation
  url: https://www.openbanking.org.uk/regulated-providers/klarna-kosma/
- group: company
  title: Klarna Kosma LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/klarna-kosma/
- group: build
  title: Klarna GitHub Organization
  type: GitHubOrganization
  url: https://github.com/klarna
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klarna.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klarna.com/international/privacy-notice/
- group: operate
  title: Contact Kosma Sales
  type: Support
  url: https://www.klarna.com/kosma/
created: '2026-05-25T00:00:00.000Z'
description: Klarna Kosma is the Open Banking platform spun out of Klarna in March 2022 as a dedicated sub-brand and business unit. Built on the connectivity infrastructure Klarna originally created for SOFORT, Kosma offers a single PSD2 XS2A API that aggregates more than 15,000 banks across 27 European and UK markets with >95% per-market coverage. The platform exposes Account Information Services (AIS) and Payment Initiation Services (PIS) plus higher-level products — Kosma Insights (categorised transaction, income, and affordability data across 200+ categories), Kosma KYC (account ownership and identity verification), and Kosma Payments (white-labeled account-to-account bank transfers). Kosma serves banks, lenders, fintechs, merchants, SMEs, and freelancers, and also powers Klarna's own BNPL underwriting and SOFORT bank-transfer rails. The XS2A API is paired with an embeddable XS2A App / JS widget that handles consumer bank selection and Strong Customer Authentication (SCA), and a Consent
  API that exposes the full PSD2 consent lifecycle.
features:
- PSD2-licensed Account Information Service (AIS) across the EEA and UK
- PSD2-licensed Payment Initiation Service (PIS) for account-to-account bank transfers
- Single XS2A API aggregating 15,000+ banks across 27 countries with >95% per-market coverage
- XS2A App — embeddable iframe/JavaScript widget for consumer bank selection and SCA
- Auth API for client-session-scoped consumer interactions and form submission
- Consent API for PSD2 consent lifecycle management (grant, refresh, revoke)
- Kosma Insights — transaction categorisation across 200+ categories with income and affordability signals
- Kosma KYC — account ownership and identity verification on top of AIS connectivity
- Kosma Payments — white-labeled PSD2 PIS for merchant checkout and platform payouts
- PSD2 test bank with embedded, decoupled, and redirect SCA methods
- Sandbox (api.openbanking.playground.klarna.com) and production environments
- Strong Customer Authentication (SCA) orchestration handled end-to-end by Kosma
- Underpins Klarna BNPL underwriting and SOFORT bank-transfer rails internally
- Pan-European regulatory coverage via Klarna Bank AB (publ) licensing
- Spun out as Klarna Kosma sub-brand and dedicated business unit in March 2022
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/klarna-kosma.png
layout: provider
modified: '2026-05-25'
name: Klarna Kosma
nav: Providers
network: true
overview: 'Klarna Kosma is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Open Banking, PSD2, AIS, PI, and Account Information.


  Klarna Kosma''s developer surface includes developer portal, documentation, getting-started guide, authentication, sandbox, code examples, support, and 17 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 20.4
      score: 22.3
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 5
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 53.5
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 26.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klarna-kosma/klarna-kosma-2026-10-11T190244.png
security:
- kind: domain-security
  name: Klarna Kosma Domain Security
  slug: klarna-kosma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Klarna Kosma Vulnerability Disclosure
  slug: klarna-kosma-vulnerability-disclosure
  summary_line: Hackerone
slug: klarna-kosma
tags:
- Open Banking
- PSD2
- AIS
- PI
- Account Information
- Payment Initiation
- KYC
- Identity Verification
- Categorization
- Insights
- Embedded Finance
- Buy Now Pay Later
- Lending
- Fintech
- Banking
website: https://www.klarna.com/
---
