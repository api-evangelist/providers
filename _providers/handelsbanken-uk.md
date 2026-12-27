---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The Great Britain market Account Information Service (AIS) API - retrieve account details, balances, and transactions for consenting Handelsbanken UK customers. Published to the Berlin Group NextGenPS
  name: Handelsbanken UK PSD2 Account Information API
  slug: handelsbanken-uk-account-information-api
- description: The Great Britain market Card Account Information (AIS) API - retrieve card account details, balances, and card transactions for consenting customers, to the Berlin Group NextGenPSD2 standard; consume
  name: Handelsbanken UK PSD2 Card Account Information API
  slug: handelsbanken-uk-card-account-information-api
- description: The Great Britain market Payment Initiation Service (PIS) API - initiate and manage payments from consenting Handelsbanken UK customer accounts, to the Berlin Group NextGenPSD2 standard; consumed unde
  name: Handelsbanken UK PSD2 Payment Initiation API
  slug: handelsbanken-uk-payment-initiation-api
- description: 'The Great Britain market Confirmation of Funds (CBPII / PIISP) API - check whether a specified amount is available on a consenting customer account, to the Berlin Group NextGenPSD2 standard; consumed '
  name: Handelsbanken UK PSD2 Confirmation of Funds API
  slug: handelsbanken-uk-confirmation-of-funds-api
- description: TPP enrolment API - register as a third-party provider and attach a PSD2 eIDAS (QWAC) or UK Open Banking (OBWAC) certificate to access live data on the production gateway. POST/PUT to /openbanking/psd
  name: Handelsbanken UK PSD2 Third-Parties API
  slug: handelsbanken-uk-third-parties-api
- description: First-party premium (beyond-PSD2) Accounts API documented on the Handelsbanken developer portal for commercial account data access outside the regulated Open Banking mandate.
  name: Handelsbanken UK Premium Accounts API
  slug: handelsbanken-uk-premium-accounts-api
- description: First-party premium (beyond-PSD2) Foreign Exchange API documented on the Handelsbanken developer portal for commercial FX rate and transaction services outside the regulated Open Banking mandate.
  name: Handelsbanken UK Premium FX API
  slug: handelsbanken-uk-premium-fx-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/handelsbanken-uk/security/handelsbanken-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handelsbanken-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.handelsbanken.co.uk/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.handelsbanken.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.handelsbanken.com/api/psd2
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.handelsbanken.com/api/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.handelsbanken.com/api/user/register
- group: operate
  title: ''
  type: Support
  url: https://developer.handelsbanken.com/api/support
- group: other
  title: ''
  type: OpenBanking
  url: https://www.handelsbanken.com/en/open-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/handelsbanken
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.handelsbanken.co.uk/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.handelsbanken.co.uk/en/privacy-notice
- group: company
  title: ''
  type: About
  url: https://www.handelsbanken.co.uk/en/about-us
- group: auth
  title: ''
  type: Compliance
  url: https://register.fca.org.uk/s/firm?id=0010X000049MNcuQAG
- group: auth
  href: https://artifacts.apis.io/handelsbanken-uk/authentication/handelsbanken-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/handelsbanken-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/handelsbanken-uk/conventions/handelsbanken-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/handelsbanken-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/handelsbanken-uk/conventions/handelsbanken-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/handelsbanken-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/handelsbanken-uk/conformance/handelsbanken-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handelsbanken-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/handelsbanken-uk/lifecycle/handelsbanken-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/handelsbanken-uk-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.handelsbanken.com/api/changelog
- group: operate
  href: https://artifacts.apis.io/handelsbanken-uk/changelog/handelsbanken-uk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/handelsbanken-uk-changelog.yml
- group: start
  href: https://artifacts.apis.io/handelsbanken-uk/sandbox/handelsbanken-uk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/handelsbanken-uk-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/handelsbanken-uk/llms/handelsbanken-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handelsbanken-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/handelsbanken-uk/privacy/handelsbanken-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/handelsbanken-uk-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/handelsbanken-uk/deprecation/handelsbanken-uk-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/handelsbanken-uk-deprecation-policy.yml
created: '2026-07-23'
description: Handelsbanken UK (Handelsbanken plc) is the UK relationship bank of Svenska Handelsbanken AB (publ), the Swedish banking group, and operates a decentralised network of over 200 local branches serving personal and business customers across Britain. Incorporated as a wholly-owned UK subsidiary and authorised by the Prudential Regulation Authority and regulated by the FCA and PRA (Financial Services Register number 806852, authorised since 2018), it is a full-service home-market bank rather than one of the CMA9-mandated institutions. Handelsbanken meets its UK Open Banking / PSD2 obligations through the group developer portal at developer.handelsbanken.com, where its Great Britain market APIs - Account Information (AIS), Card Account Information, Payment Initiation (PIS), and Confirmation of Funds - are published to the Berlin Group NextGenPSD2 standard rather than the OBIE Read/Write standard used by the CMA9. Third-party providers enrol against the production gateway at api.handelsbanken.com
  using a PSD2 eIDAS (QWAC/QSEALC) or UK Open Banking (OBWAC) certificate, with OAuth2 client authentication, mutual-TLS, and PSD2 strong customer authentication, and can test against a sandbox before going live.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Handelsbanken UK
nav: Providers
network: true
overview: 'Handelsbanken UK is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Open Banking, Financial Services, PSD2, and Berlin Group.


  Handelsbanken UK''s developer surface includes documentation, getting-started guide, signup flow, support, authentication, changelog, sandbox, and 17 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 20.4
      score: 32.0
      weight: 0.15
    base: 33.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 35.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handelsbanken-uk/handelsbanken-uk-2026-07-25T220612.png
security:
- kind: authentication
  name: Handelsbanken UK Authentication
  slug: handelsbanken-uk-authentication
  summary_line: oauth2/mutualTLS · 4 schemes
- kind: domain-security
  name: Handelsbanken UK Domain Security
  slug: handelsbanken-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: handelsbanken-uk
tags:
- Banking
- Open Banking
- Financial Services
- PSD2
- Berlin Group
- NextGenPSD2
- Payments
- Account Information
- United Kingdom
- Fintech
website: https://www.handelsbanken.co.uk/en/
---
