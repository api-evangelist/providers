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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hokodo's B2B Buy Now, Pay Later REST API. Create companies and customers, request credit offers, place orders, and manage deferred payment plans and trade accounts. Versioned at /v1/; authenticated wi
  name: Hokodo BNPL API
  slug: hokodo-bnpl-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hokodo.co/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hokodo.co/resources/rss.xml
- group: auth
  href: https://artifacts.apis.io/hokodo/security/hokodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hokodo-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hokodo.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hokodo.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hokodo.co/
- group: start
  title: ''
  type: SignUp
  url: https://sandbox.hokodo.co/
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.hokodo.co/
- group: operate
  title: ''
  type: Support
  url: https://hokodo.freshdesk.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://hokodo.co/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hokodo-tech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.hokodo.co/shared/hokodotermsandconditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.hokodo.co/shared/hokodoprivacypolicy.pdf
- group: company
  title: ''
  type: Website
  url: https://www.hokodo.co/
- group: build
  href: https://artifacts.apis.io/hokodo/packages/hokodo-packages.yml
  title: ''
  type: Packages
  url: packages/hokodo-packages.yml
- group: build
  href: https://artifacts.apis.io/hokodo/packages/hokodo-packages.yml
  title: ''
  type: SDKs
  url: packages/hokodo-packages.yml
- group: auth
  href: https://artifacts.apis.io/hokodo/authentication/hokodo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hokodo-authentication.yml
- group: design
  href: https://artifacts.apis.io/hokodo/conventions/hokodo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hokodo-conventions.yml
- group: design
  href: https://artifacts.apis.io/hokodo/errors/hokodo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hokodo-problem-types.yml
- group: start
  href: https://artifacts.apis.io/hokodo/sandbox/hokodo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hokodo-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/hokodo/llms/hokodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hokodo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hokodo/terms/hokodo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hokodo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hokodo/privacy/hokodo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hokodo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hokodo/eligibility/hokodo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hokodo-eligibility.yml
created: '2026-07-17'
description: Hokodo is a London-based B2B payments and embedded trade-credit fintech that lets merchants and B2B marketplaces offer digital trade accounts and Buy Now, Pay Later at checkout. Buyers get instant credit decisions and flexible terms (30/60/90-day payment terms, instalments, and consolidated trade accounts) while Hokodo underwrites the credit risk, finances the invoice, and protects the merchant against non-payment. The platform is delivered through a versioned REST API (https://api.hokodo.co/v1/) covering companies, customers, credit offers, orders and payment plans, plus prebuilt Magento modules and a JavaScript SDK. Hokodo is backed by Anthemis and other investors and operates across the UK and Europe.
image: https://cdn.prod.website-files.com/5c80a8f7065a7b1940eb8538/684bf894db503831d2c72284_Home.png
layout: provider
modified: '2026-10-06'
name: Hokodo
nav: Providers
network: true
overview: 'Hokodo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, B2B Payments, Buy Now Pay Later, and Trade Credit.


  Hokodo''s developer surface includes engineering blog, documentation, API reference, signup flow, sandbox, support, authentication, and 17 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 40.7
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
  previous_composite: 22.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hokodo/hokodo-2026-07-25T221321.png
security:
- kind: authentication
  name: Hokodo Authentication
  slug: hokodo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hokodo Domain Security
  slug: hokodo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hokodo
tags:
- Company
- Fintech
- B2B Payments
- Buy Now Pay Later
- Trade Credit
- Embedded Finance
- Invoice Financing
- Payments API
website: https://www.hokodo.co/
---
