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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A REST/JSON API hosted on Azure API Management for pairing and driving takepayments card machines (Move5000, PAX A920 Pro) from an integrated app or POS. Documented operations include Authentication, '
  name: takepayments Terminal API
  slug: takepayments-terminal-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/takepayments/security/takepayments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takepayments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.takepayments.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.takepayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.takepayments.com/developer-support/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.takepayments.com/apis
- group: build
  title: ''
  type: SDK
  url: https://developer.takepayments.com/online-sdk
- group: build
  title: ''
  type: Plugins
  url: https://www.takepayments.com/developer-support/shopping-carts/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/takepayments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/takepayments-limited/
- group: company
  title: ''
  type: Blog
  url: https://www.takepayments.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.takepayments.com/partner-support/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.takepayments.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.takepayments.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.takepayments.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.takepayments.com/card-machines/
- group: auth
  href: https://artifacts.apis.io/takepayments/authentication/takepayments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/takepayments-authentication.yml
- group: agent
  href: https://artifacts.apis.io/takepayments/well-known/takepayments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/takepayments-well-known.yml
- group: design
  href: https://artifacts.apis.io/takepayments/conventions/takepayments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/takepayments-conventions.yml
- group: start
  href: https://artifacts.apis.io/takepayments/sandbox/takepayments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/takepayments-sandbox.yml
- group: build
  href: https://artifacts.apis.io/takepayments/packages/takepayments-packages.yml
  title: ''
  type: Packages
  url: packages/takepayments-packages.yml
- group: build
  href: https://artifacts.apis.io/takepayments/packages/takepayments-packages.yml
  title: ''
  type: SDKs
  url: packages/takepayments-packages.yml
- group: design
  href: https://artifacts.apis.io/takepayments/conformance/takepayments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/takepayments-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.takepayments.com/pci-compliance/
- group: design
  href: https://artifacts.apis.io/takepayments/errors/takepayments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/takepayments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/takepayments/lifecycle/takepayments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/takepayments-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/takepayments/mcp/takepayments-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/takepayments-mcp.yml
- group: agent
  href: https://artifacts.apis.io/takepayments/llms/takepayments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/takepayments-llms.txt
- group: commercial
  href: https://artifacts.apis.io/takepayments/terms/takepayments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/takepayments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/takepayments/eligibility/takepayments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/takepayments-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/takepayments/data-license/takepayments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/takepayments-data-license.yml
created: '2026-07-24'
description: takepayments (a trading name of Payzone UK Limited) is a United Kingdom payment gateway and merchant-services provider that lets businesses accept card payments online, in person, and over the phone. Its online payment gateway offers Hosted (redirect) and Direct (server-to-server) integrations for e-commerce checkouts, delivered as SOAP v1.1 XML and HTTPS form-POST requests authenticated with a merchant ID and a pre-shared-key signature hash, alongside ready-made shopping-cart plugins and backend SDK code packs. Its newer Terminal API is a modern REST/JSON surface hosted on Azure API Management, secured with OAuth 2.0 client-credentials via Microsoft Azure AD, that pairs and drives card machines (Move5000, PAX A920 Pro) for Start-Transaction, Pairing, Split Bill & Gratuity, and Pay at Table flows. takepayments runs a real public developer portal at developer.takepayments.com but does not publish a downloadable OpenAPI/Swagger definition; its API reference is documentation-only,
  and merchant onboarding is sales-led rather than open self-serve.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: takepayments
nav: Providers
network: true
overview: 'takepayments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and Card Payments.


  takepayments'' developer surface includes documentation, API reference, SDKs, engineering blog, support, pricing, authentication, and 23 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 19.5
      score: 28.1
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/takepayments/takepayments-2026-09-02T162434.png
security:
- kind: authentication
  name: takepayments Authentication
  slug: takepayments-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: takepayments Domain Security
  slug: takepayments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: takepayments
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- Card Payments
- Card Machines
- In-Person Payments
- E-Commerce
- PSP
- Acquiring
website: https://www.takepayments.com/
---
