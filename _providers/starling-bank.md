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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bespoke Starling Developer API for retrieving a customer's accounts, account identifiers (sort code / account number), and balances. Served over OAuth2 at the api.starlingbank.com/api/v2 host with a f
  name: Starling Accounts API
  slug: starling-accounts-api
- description: Returns account-holder profile information - the type of account holder (individual, business, joint, sole trader), name, and registered details - from the Starling bespoke Developer API.
  name: Starling Account Holder API
  slug: starling-account-holder-api
- description: The Starling transaction feed (feed items) API exposes real-time transaction activity, feed-item detail, spending categories, receipts, and attachments for an account over the bespoke Developer API.
  name: Starling Transaction Feed API
  slug: starling-transaction-feed-api
- description: Initiate and manage domestic and scheduled payments, payment orders, and standing orders from a Starling account through the bespoke Developer API, secured with OAuth2 and payment scopes.
  name: Starling Payments API
  slug: starling-payments-api
- description: Create, list, and manage payees (beneficiaries) and payee accounts used when initiating payments from a Starling account via the bespoke Developer API.
  name: Starling Payees API
  slug: starling-payees-api
- description: Create and manage Savings Goals (Spaces), add or withdraw money, and round-up transfers within a Starling account through the bespoke Developer API.
  name: Starling Savings Goals API
  slug: starling-savings-goals-api
- description: Retrieve card details and control card settings - enabling or disabling the card and per-feature controls (ATM, online, mobile wallet, magstripe, gambling) - via the Starling bespoke Developer API.
  name: Starling Cards API
  slug: starling-cards-api
- description: List and cancel direct debit mandates on a Starling account through the bespoke Developer API.
  name: Starling Mandates API
  slug: starling-mandates-api
- description: Returns the identity and token/authorising-individual context for the authenticated Starling user, including the scopes granted to the access token, via the bespoke Developer API.
  name: Starling Identity API
  slug: starling-identity-api
- description: UK Open Banking Read/Write Account and Transaction Information (AIS) API for accessing account, balance, transaction, and product data as an FCA-authorised ASPSP, conformant to the OBIE Read/Write sta
  name: Starling Account and Transaction Information API (AIS, OBIE Read/Write)
  slug: starling-account-transaction-api
- description: UK Open Banking Read/Write Payment Initiation (PIS) API for initiating domestic and other payments as an FCA-authorised ASPSP, conformant to the OBIE Read/Write standard and secured with FAPI OAuth2/O
  name: Starling Payment Initiation API (PIS, OBIE Read/Write)
  slug: starling-payment-initiation-api
- description: 'UK Open Banking Read/Write Confirmation of Funds (CBPII) API allowing a card-based payment instrument issuer to confirm whether funds are available, as an FCA-authorised ASPSP, conformant to the OBIE '
  name: Starling Confirmation of Funds API (CBPII, OBIE Read/Write)
  slug: starling-confirmation-of-funds-api
- baseURL: https://api.starlingbank.com/api/v2
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Starling Bank ATM API
  slug: starling-bank-atm-api
- baseURL: https://api.starlingbank.com/api/v2
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: Starling Bank BCA API
  slug: starling-bank-bca-api
- baseURL: https://api.starlingbank.com/api/v2
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Starling Bank Branch API
  slug: starling-bank-branch-api
- baseURL: https://api.starlingbank.com/api/v2
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: Starling Bank CCC API
  slug: starling-bank-ccc-api
- baseURL: https://api.starlingbank.com/api/v2
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Starling Bank PCA API
  slug: starling-bank-pca-api
- baseURL: https://api.starlingbank.com/api/v2
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: Starling Bank SME API
  slug: starling-bank-sme-api
artifact_total: 23
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-swagger
common:
- group: other
  href: https://artifacts.apis.io/starling-bank/capabilities/starling-bank-capability-edges.yml
  title: Starling Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/starling-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/starling-bank/security/starling-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/starling-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/starling-bank/security/starling-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starling-bank-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.starlingbank.com/security/disclosure/
- group: auth
  href: https://artifacts.apis.io/starling-bank/authentication/starling-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starling-bank-authentication.yml
- group: build
  href: https://artifacts.apis.io/starling-bank/packages/starling-bank-packages.yml
  title: ''
  type: Packages
  url: packages/starling-bank-packages.yml
- group: build
  href: https://artifacts.apis.io/starling-bank/packages/starling-bank-packages.yml
  title: ''
  type: SDKs
  url: packages/starling-bank-packages.yml
- group: agent
  href: https://artifacts.apis.io/starling-bank/well-known/starling-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starling-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/starling-bank/well-known/starling-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/starling-bank-security.txt
- group: design
  href: https://artifacts.apis.io/starling-bank/conformance/starling-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starling-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/starling-bank/lifecycle/starling-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/starling-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/starling-bank/conventions/starling-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/starling-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/starling-bank/conventions/starling-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/starling-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/starling-bank/errors/starling-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starling-bank-problem-types.yml
- group: start
  href: https://artifacts.apis.io/starling-bank/sandbox/starling-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/starling-bank-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/starling-bank/llms/starling-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starling-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/starling-bank/overlays/starling-bank-opendata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/starling-bank-opendata-overlay.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.starlingbank.com/docs
- group: company
  title: ''
  type: Website
  url: https://www.starlingbank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.starlingbank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.starlingbank.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.starlingbank.com/docs/getting-started
- group: other
  title: ''
  type: OpenBanking
  url: https://developer.starlingbank.com/docs/open-banking
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starlingbank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/starling-bank
- group: company
  title: ''
  type: Blog
  url: https://www.starlingbank.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://starlingbank.statuspage.io/
- group: operate
  title: ''
  type: Support
  url: https://developer.starlingbank.com/community
- group: auth
  title: ''
  type: Compliance
  url: https://www.starlingbank.com/current-account/service-information/api-performance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starlingbank.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starlingbank.com/legal/privacy-notice/
- group: other
  href: https://artifacts.apis.io/starling-bank/privacy/starling-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/starling-bank-privacy-policy.yml
created: '2026-07-23'
description: Starling Bank is a UK app-only digital challenger bank founded in 2014 by Anne Boden and headquartered in London, holding a full UK banking licence and authorised and regulated by the Prudential Regulation Authority and the Financial Conduct Authority (FSCS-protected, SWIFT SRLGGB2L). It is a privately held company - not a mutual and not publicly listed - backed by investors including Goldman Sachs, Fidelity, and the Qatar Investment Authority, and it also licenses its core banking platform as Software-as-a-Service under the "Engine by Starling" brand. As an FCA-authorised ASPSP it participates in UK Open Banking / PSD2, but Starling is best known for its own developer-friendly, bespoke RESTful Developer API (accounts, transaction feed, payments, payees, savings goals/spaces, cards, mandates, and identity) served over OAuth2 at api.starlingbank.com with a full sandbox, alongside its Open Banking Read/Write (AIS, PIS, CBPII) conformance to the Open Banking Implementation Entity
  (OBIE) standard secured with FAPI-grade OAuth2/OIDC, mutual-TLS, and PSD2 strong customer authentication. Starling is a challenger bank and is not one of the nine CMA9 mandated banks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Starling Bank
nav: Providers
network: true
overview: 'Starling Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including ATM API, BCA API, Branch API, and 15 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Starling Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Starling Bank''s developer surface includes authentication, sandbox, API reference, documentation, getting-started guide, engineering blog, support, and 25 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Starling Bank API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: starling-bank-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 20.4
      score: 39.4
      weight: 0.15
    base: 41.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.5
    contract_governance: 31.8
    contract_quality: 38.7
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 44.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/starling-bank/starling-bank-2026-08-17T082108.png
security:
- kind: authentication
  name: Starling Bank Authentication
  slug: starling-bank-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Starling Bank Domain Security
  slug: starling-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Starling Bank Vulnerability Disclosure
  slug: starling-bank-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: starling-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Challenger Bank
- Fintech
- FAPI
- Consumer Banking
website: https://www.starlingbank.com/
---
