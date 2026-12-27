---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OpenID Connect / OAuth 2.0 authorization surface behind MainStreet sign-in, served from login.mainstreet.com on an Auth0 tenant. It publishes a complete OIDC Discovery 1.0 document and an RFC 8414
  name: MainStreet Identity (OpenID Connect)
  slug: identity
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://mainstreet.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mainstreet.ai/knowledge-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://mainstreet.ai/knowledge-hub/library/
- group: start
  title: ''
  type: GettingStarted
  url: https://mainstreet.ai/rd-credit.html
- group: operate
  title: ''
  type: Support
  url: https://help.mainstreet.com/
- group: company
  title: ''
  type: Blog
  url: https://mainstreet.ai/articles.html
- group: commercial
  title: ''
  type: Pricing
  url: https://mainstreet.ai/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.mainstreet.com/welcome
- group: start
  title: ''
  type: Login
  url: https://login.mainstreet.com/u/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mainstreet.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainstreet.ai/privacy.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://mainstreet.ai/updates.html
- group: operate
  href: https://artifacts.apis.io/mainstreet/changelog/mainstreet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mainstreet-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mainstreet/authentication/mainstreet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mainstreet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mainstreet/scopes/mainstreet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mainstreet-scopes.yml
- group: agent
  href: https://artifacts.apis.io/mainstreet/well-known/mainstreet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mainstreet-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mainstreet/llms/mainstreet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainstreet-llms.txt
- group: design
  href: https://artifacts.apis.io/mainstreet/conformance/mainstreet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mainstreet-conformance.yml
- group: design
  href: https://artifacts.apis.io/mainstreet/lifecycle/mainstreet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mainstreet-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/mainstreet/security/mainstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainstreet-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/mainstreet_stock/
- group: commercial
  href: https://artifacts.apis.io/mainstreet/terms/mainstreet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mainstreet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mainstreet/privacy/mainstreet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mainstreet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mainstreet/eligibility/mainstreet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mainstreet-eligibility.yml
created: '2026-08-04'
description: MainStreet is a US small-business tax-credit and back-office platform that identifies, calculates, and files R&D tax credits alongside a client's CPA. Its service covers qualified research expense (QRE) identification under IRC §41, the IRS four-part test, business-component documentation, Form 6765 preparation (including the mandatory Section G component-level reporting that begins with tax years starting after 31 December 2025), the §41(h) payroll-tax offset for pre-revenue startups, and state R&D credits across 30+ states. Beyond R&D it claims SECURE Act retirement-plan credits, the Small Business Health Care Tax Credit, and the Disabled Access Credit, and it sells adjacent back-office services — entity formation, banking, expense tracking, and bookkeeping and tax filing. MainStreet was founded in 2019 as a venture-backed R&D tax-credit fintech and was acquired by Employer.com in May 2025; the brand now operates as part of that back-office suite. MainStreet ships no public
  product API, developer portal, or OpenAPI definition — it is an API consumer (payroll data via Finch, document generation via Anvil) rather than an API producer. Its only public machine-readable contract is the OpenID Connect and RFC 8414 discovery pair served by its identity host.
image: https://www.mainstreet.com/opengraph.jpg
layout: provider
modified: '2026-08-04'
name: MainStreet
nav: Providers
network: true
overview: 'MainStreet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Tax Credits, Accounting, and Financial Services.


  MainStreet''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 17 more developer resources.'
random_paper: 4
scopes:
- name: MainStreet Scopes
  scope_count: 14
  slug: mainstreet-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/implicit/deviceCode
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 18.8
      score: 28.0
      weight: 0.15
    base: 28.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 29.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mainstreet/mainstreet-2026-08-07T171931.png
security:
- kind: authentication
  name: MainStreet Authentication
  slug: mainstreet-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: MainStreet Domain Security
  slug: mainstreet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mainstreet
tags:
- Company
- Tax
- Tax Credits
- Accounting
- Financial Services
- Small Business
- Fintech
- Bookkeeping
- Compliance
- Payroll
website: https://mainstreet.ai/
---
