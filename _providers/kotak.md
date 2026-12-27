---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  - '{''url'': ''https://kotak.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.kotak.bank.in/en/home.html — a different registrable domain (kotak.com -> bank.in), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 1
apis:
- description: 'The Kotak Mahindra Bank enterprise open-banking API platform. A curated corporate banking API stack of 39 published API products across six categories — Account Services, Payment Services, Collection '
  name: Kotak API Platform
  slug: kotak-api-platform
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://kotak.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.kotak.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.kotak.bank.in/en/open-banking.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.kotak.bank.in/explore
- group: start
  title: ''
  type: GettingStarted
  url: https://api.kotak.bank.in/auth/registration
- group: start
  title: ''
  type: SignUp
  url: https://api.kotak.bank.in/auth/registration
- group: start
  title: ''
  type: Login
  url: https://api.kotak.bank.in/auth/login
- group: operate
  title: ''
  type: Support
  url: https://api.kotak.bank.in/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.kotak.bank.in/en/help-center.html
- group: operate
  title: ''
  type: FAQ
  url: https://api.kotak.bank.in/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.kotak.bank.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kotak.com/en/privacy-policy.html
- group: company
  title: ''
  type: Partners
  url: https://api.kotak.bank.in/connectedbanking
- group: start
  href: https://artifacts.apis.io/kotak/sandbox/kotak-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kotak-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/kotak/authentication/kotak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kotak-authentication.yml
- group: design
  href: https://artifacts.apis.io/kotak/conventions/kotak-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kotak-conventions.yml
- group: design
  href: https://artifacts.apis.io/kotak/conformance/kotak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kotak-conformance.yml
- group: build
  href: https://artifacts.apis.io/kotak/packages/kotak-packages.yml
  title: ''
  type: Packages
  url: packages/kotak-packages.yml
- group: agent
  href: https://artifacts.apis.io/kotak/well-known/kotak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kotak-well-known.yml
- group: other
  href: https://artifacts.apis.io/kotak/well-known/kotak-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/kotak-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/kotak/security/kotak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kotak-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kotak/llms/kotak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kotak-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kotak/terms/kotak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kotak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kotak/privacy/kotak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kotak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kotak/eligibility/kotak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kotak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kotak/ai-preferences/kotak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kotak-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kotak/data-license/kotak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kotak-data-license.yml
created: '2026-07-17'
description: Kotak Mahindra Bank Limited is an Indian private-sector bank headquartered in Mumbai, and the first non-banking finance company in India to convert into a full commercial bank. Alongside retail, corporate, and NRI banking it operates the Kotak API Platform (api.kotak.com), an enterprise open-banking developer portal offering a curated stack of corporate banking APIs across six product categories — Account Services (balance enquiry, account statement), Payment Services (24x7 NEFT/RTGS/IFT, CMS bulk payments, corporate IMPS remittance, name enquiry, UPI merchant cashback), Collection Services (UPI web collect and autopay, e-collection virtual accounts, NACH physical/e-mandate/Aadhaar e-mandate, BBPS agent and biller integration, direct debit queryback), Trade Finance (import/export letters of credit, standby LCs, bankers guarantees, collections, inward/outward remittance, shipping guarantee, document upload), Onboarding (application, dedupe, offers, OTP), and Authorization Services
  (OAuth 2.0 access tokens). The platform is aimed at fintechs, ERP providers, and NBFCs through its Connected Banking partner program, and pairs an integrated sandbox testing environment with per-product documentation and downloadable kits that are released after developer registration and login.
image: https://api.kotak.bank.in/commonIcons/API_Banking_Kotak_Bank_Logo.png
layout: provider
modified: '2026-07-19'
name: Kotak Mahindra Bank
nav: Providers
network: true
overview: 'Kotak Mahindra Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Open Banking, and Payments.


  Kotak Mahindra Bank''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, FAQ, sandbox, and 20 more developer resources.'
random_paper: 18
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    base: 28.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.75
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 27.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: IN
      standard: upi
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kotak/kotak-2026-07-25T224245.png
security:
- kind: authentication
  name: Kotak Mahindra Bank Authentication
  slug: kotak-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Kotak Mahindra Bank Domain Security
  slug: kotak-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: kotak
tags:
- Company
- Banking
- Financial Services
- Open Banking
- Payments
- Collection
- Trade Finance
- Corporate Banking
- India
- UPI
website: https://kotak.com
---
