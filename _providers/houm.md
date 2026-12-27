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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/houm/security/houm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/houm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://houm.com
- group: company
  title: ''
  type: Blog
  url: https://blog.houm.com
- group: operate
  title: ''
  type: Support
  url: https://help.houm.com/cl
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.houm.com/cl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.houm.com/cl/articles/104/politic-1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.houm.com/cl/articles/397/t-1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/houm-com
- group: agent
  href: https://artifacts.apis.io/houm/llms/houm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/houm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/houm/plans/houm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/houm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/houm/rate-limits/houm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/houm-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/houm/well-known/houm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/houm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/houm/authentication/houm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/houm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/houm/scopes/houm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/houm-scopes.yml
- group: design
  href: https://artifacts.apis.io/houm/conformance/houm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/houm-conformance.yml
- group: build
  href: https://artifacts.apis.io/houm/packages/houm-packages.yml
  title: ''
  type: Packages
  url: packages/houm-packages.yml
- group: commercial
  href: https://artifacts.apis.io/houm/terms/houm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/houm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/houm/privacy/houm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/houm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/houm/eligibility/houm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/houm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/houm/data-license/houm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/houm-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: 'Houm ships software only as an end-user product — no developer portal, no API reference and no machine-readable contract exists anywhere in its estate: developers.houm.com does not resolve, docs.houm.com is an AWS API Gateway custom domain with no route mapped (403 Missing Authentication Token), api.houm.com refuses every anonymous path with 403 Forbidden, the github.com/houm-com organization has 0 public repositories, and help.houm.com is an end-user help centre with no developer section. The only anonymously readable machine-readable surfaces are Houm''s own Auth0 OIDC discovery documents at auth.houm.com and the stock WordPress REST API on its blog host, neither of which is a Houm product API.'
  evidence:
  - status: 0
    url: https://developers.houm.com/
  - status: 403
    url: https://docs.houm.com/
  - status: 403
    url: https://api.houm.com/
  - status: 404
    url: https://houm.com/openapi.json
  - status: 200
    url: https://api.github.com/orgs/houm-com/repos
  - status: 200
    url: https://auth.houm.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Houm (Houm Technologies SpA) is a Chilean proptech operating a digital real-estate brokerage and rental-management marketplace across Chile, Mexico and Colombia, with operations in Santiago, Viña del Mar, Concepcion, Bogota and Ciudad de Mexico. Founded in 2018 by Benjamin Labra and Nicolas Knockaert, the company lets owners list, rent and sell apartments and houses without a guarantor (sin aval), guarantees on-time rent payment to the owner even when the tenant does not pay, and runs a network of freelance field agents ("Houmers") who photograph, show and manage properties. Its ReV pricing algorithm (houm.com/cl/algoritmo-precio) values a property online, and it also runs an investor product and a broker exchange (Houm Aliados / Canje Corredores). Houm raised a $35M Series A in 2021 led by Goodwater Capital. As of this profile Houm publishes no public developer program, API reference or machine-readable contract; its production backend at api.houm.com answers 403 to every anonymous
  request and carries no published documentation.
image: https://houm.com/static/images/seo/preview-cl.jpg
layout: provider
modified: '2026-08-22'
name: Houm
nav: Providers
network: true
overview: 'Houm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Property Management, and Rentals.


  Houm''s developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: Houm Plans Pricing
  plan_count: 0
  slug: houm-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Houm Rate Limits
  slug: houm-rate-limits
scopes:
- name: Houm Scopes
  scope_count: 14
  slug: houm-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    - colombia
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 17.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/houm/houm-2026-09-02T145752.png
security:
- kind: authentication
  name: Houm Authentication
  slug: houm-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Houm Domain Security
  slug: houm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: houm
tags:
- Company
- Real Estate
- PropTech
- Property Management
- Rentals
- Marketplace
- Latin America
- Chile
- Mexico
- Colombia
website: https://houm.com
---
