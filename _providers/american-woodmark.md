---
access_model:
  confidence: medium
  label: No public API access. Credentials for the identity provider and the Online Ordering portal are issued to dealers and trade customers out of band.
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - https://go.woodmark.com/onlineordering/orders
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: American Woodmark's OpenID Connect / OAuth 2.0 authorization server, an IdentityServer deployment that authenticates users of the company's dealer and customer applications including the Online Orderi
  name: American Woodmark Identity Provider
  slug: american-woodmark-identity
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.americanwoodmark.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/american-woodmark
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmericanWoodmark
- group: company
  title: ''
  type: Blog
  url: https://www.americanwoodmark.com/our-story/articles
- group: operate
  title: ''
  type: Support
  url: https://www.americanwoodmark.com/resources
- group: start
  title: ''
  type: Login
  url: https://go.woodmark.com/onlineordering/orders
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.americanwoodmark.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.americanwoodmark.com/terms-of-use
- group: agent
  href: https://artifacts.apis.io/american-woodmark/well-known/american-woodmark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/american-woodmark-well-known.yml
- group: auth
  href: https://artifacts.apis.io/american-woodmark/authentication/american-woodmark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/american-woodmark-authentication.yml
- group: auth
  href: https://artifacts.apis.io/american-woodmark/scopes/american-woodmark-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/american-woodmark-scopes.yml
- group: design
  href: https://artifacts.apis.io/american-woodmark/conformance/american-woodmark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/american-woodmark-conformance.yml
- group: build
  href: https://artifacts.apis.io/american-woodmark/packages/american-woodmark-packages.yml
  title: ''
  type: Packages
  url: packages/american-woodmark-packages.yml
- group: agent
  href: https://artifacts.apis.io/american-woodmark/llms/american-woodmark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/american-woodmark-llms.txt
- group: commercial
  href: https://artifacts.apis.io/american-woodmark/plans/american-woodmark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/american-woodmark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/american-woodmark/rate-limits/american-woodmark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/american-woodmark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/american-woodmark/finops/american-woodmark-finops.yml
  title: ''
  type: FinOps
  url: finops/american-woodmark-finops.yml
- group: auth
  href: https://artifacts.apis.io/american-woodmark/security/american-woodmark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-woodmark-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/american-woodmark/terms/american-woodmark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/american-woodmark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/american-woodmark/privacy/american-woodmark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/american-woodmark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/american-woodmark/eligibility/american-woodmark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/american-woodmark-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/american-woodmark/data-license/american-woodmark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/american-woodmark-data-license.yml
created: '2026-04-19'
description: 'American Woodmark Corporation (NASDAQ: AMWD) is one of the largest manufacturers of kitchen, bath and home organization cabinetry in the United States, headquartered in Winchester, Virginia and operating manufacturing plants and service centers across the US and Mexico. It sells through home centers, homebuilders and independent dealers under brands including Timberlake, Waypoint Living Spaces, Shenandoah and 1951 Cabinetry. It is a manufacturer rather than a software vendor and runs no developer program: it publishes no API documentation, no OpenAPI, AsyncAPI, GraphQL or WSDL contract, and no SDKs. The only machine-readable contract it serves publicly is the OpenID Connect discovery document for its identity provider at id.woodmark.com, which fronts its dealer Online Ordering application. Trading-partner integration is conducted over ANSI ASC X12 EDI under bilateral trade agreements rather than through a public HTTP API.'
finops:
- has_sources: true
  method: generated
  name: American Woodmark Finops
  primary_unit: ''
  service_category: Building Products
  slug: american-woodmark-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/american-woodmark.png
layout: provider
modified: '2026-09-02'
name: American Woodmark
nav: Providers
network: true
overview: 'American Woodmark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cabinetry, Home Products, Construction, Building Products, and Manufacturing.


  American Woodmark''s developer surface includes engineering blog, support, authentication, and 19 more developer resources.'
plans:
- name: American Woodmark Plans Pricing
  plan_count: 0
  slug: american-woodmark-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: American Woodmark Rate Limits
  slug: american-woodmark-rate-limits
scopes:
- name: American Woodmark Scopes
  scope_count: 9
  slug: american-woodmark-scopes
  summary_line: 9 scopes
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.86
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
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/american-woodmark/american-woodmark-2026-06-20T171920.png
security:
- kind: authentication
  name: American Woodmark Authentication
  slug: american-woodmark-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: American Woodmark Domain Security
  slug: american-woodmark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: american-woodmark
tags:
- Cabinetry
- Home Products
- Construction
- Building Products
- Manufacturing
- Kitchen and Bath
- Home Improvement
- Identity
- EDI
- Supply Chain
website: https://www.americanwoodmark.com
---
