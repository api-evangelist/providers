---
access_model:
  confidence: medium
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The API surface behind the Klarys tenant application at klarys.app. Klarys markets API and EDI integration with customer ERP, accounting and product-reference systems, and the application serves an an
  name: Klarys Platform API
  slug: klarys-platform-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/klarys/security/klarys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klarys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.klarys.io/
- group: operate
  title: ''
  type: Support
  url: https://www.klarys.io/en/service-client
- group: operate
  title: ''
  type: Contact
  url: https://www.klarys.io/en/contact
- group: company
  title: ''
  type: Blog
  url: https://www.klarys.io/en/resources
- group: company
  title: ''
  type: Press
  url: https://www.klarys.io/en/press
- group: other
  title: ''
  type: CaseStudies
  url: https://www.klarys.io/en/case-studies
- group: company
  title: ''
  type: About
  url: https://www.klarys.io/en/who-are-we
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/procsea
- group: start
  title: ''
  type: Login
  url: https://klarys.app/fr/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klarys.io/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klarys.io/en/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.klarys.io/en/legal-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.klarys.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/klarys/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/klarys_io
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/@klarys_io
- group: agent
  href: https://artifacts.apis.io/klarys/well-known/klarys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klarys-well-known.yml
- group: auth
  href: https://artifacts.apis.io/klarys/authentication/klarys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/klarys-authentication.yml
- group: auth
  href: https://artifacts.apis.io/klarys/scopes/klarys-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/klarys-scopes.yml
- group: design
  href: https://artifacts.apis.io/klarys/conformance/klarys-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klarys-conformance.yml
- group: design
  href: https://artifacts.apis.io/klarys/errors/klarys-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/klarys-problem-types.yml
- group: design
  href: https://artifacts.apis.io/klarys/conventions/klarys-conventions.yml
  title: ''
  type: Conventions
  url: conventions/klarys-conventions.yml
- group: design
  href: https://artifacts.apis.io/klarys/lifecycle/klarys-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/klarys-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/klarys/packages/klarys-packages.yml
  title: ''
  type: Packages
  url: packages/klarys-packages.yml
- group: agent
  href: https://artifacts.apis.io/klarys/llms/klarys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klarys-llms.txt
- group: commercial
  href: https://artifacts.apis.io/klarys/plans/klarys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klarys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/klarys/rate-limits/klarys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klarys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/klarys/terms/klarys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klarys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klarys/eligibility/klarys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klarys-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/klarys/data-license/klarys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klarys-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Klarys runs a Django REST Framework API with a live OpenAPI schema endpoint, but https://klarys.app/api/schema/?format=json answers HTTP 401 {"code":1003,"error":"User is unauthenticated"} with Content-Type application/vnd.oai.openapi+json — the spec is real and served only to an authenticated tenant, and there is no developer portal, API reference or pricing page anywhere on www.klarys.io (all 134 sitemap URLs walked).
  evidence:
  - status: 401
    url: https://klarys.app/api/schema/?format=json
  - status: 200
    url: https://klarys.app/.well-known/oauth-authorization-server
  - status: 404
    url: https://www.klarys.io/llms.txt
  - status: 404
    url: https://klarys.app/.well-known/oauth-protected-resource
  reason: customer-only-docs
  state: gated
created: '2026-08-17'
description: 'Klarys — formerly ProcSea, renamed in 2023 — is a French SaaS eProcurement platform built for the fresh-food supply chain: seafood, fruit and vegetables, meat and dairy. It connects retail, wholesale and foodservice buyers with their suppliers, wholesalers and mareyeurs through a standardized fresh-food product catalog, a supplier sales interface, a centralized purchasing interface, a central purchasing module for store networks, a supplier invoicing module and a business-intelligence module. Klarys states that the platform "integrates with all your business systems and applications via API and EDI" — ERP, accounting tools and product reference systems. Founded in 2016 in Rennes, France with operations in Switzerland, it is a Serena portfolio company, a member of the SAP.iO acceleration program and listed on the SAP Store. The tenant application runs at klarys.app and publishes an RFC 8414 OAuth 2.0 authorization-server metadata document anonymously — including mcp:read and
  mcp:write scopes — but no public API reference, OpenAPI, or developer portal: the schema endpoint requires an authenticated tenant account.'
image: https://cdn.prod.website-files.com/645262ac6eca60aef2a6ff24/6487761d3ac838e6ec321735_klarys%20the%20fresh%20food%20platform.webp
layout: provider
modified: '2026-08-17'
name: Klarys
nav: Providers
network: true
overview: 'Klarys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, eProcurement, Procurement, and Supply Chain.


  Klarys'' developer surface includes support, engineering blog, legal docs, YouTube channel, authentication, and 26 more developer resources.'
plans:
- name: Klarys Plans Pricing
  plan_count: 0
  slug: klarys-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Klarys Rate Limits
  slug: klarys-rate-limits
scopes:
- name: Klarys Scopes
  scope_count: 6
  slug: klarys-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 25.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klarys/klarys-2026-09-02T150110.png
security:
- kind: authentication
  name: Klarys Authentication
  slug: klarys-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Klarys Domain Security
  slug: klarys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: klarys
tags:
- Company
- Software-as-a-Service
- eProcurement
- Procurement
- Supply Chain
- Food and Beverage
- Seafood
- Fresh Food
- Retail
- EDI
- Invoicing
- France
website: https://www.klarys.io/
---
