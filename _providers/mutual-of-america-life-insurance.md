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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/rate-limits/mutual-of-america-life-insurance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mutual-of-america-life-insurance-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/security/mutual-of-america-life-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mutual-of-america-life-insurance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/well-known/mutual-of-america-life-insurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mutual-of-america-life-insurance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/authentication/mutual-of-america-life-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mutual-of-america-life-insurance-authentication.yml
- group: other
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/well-known/mutual-of-america-life-insurance-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/mutual-of-america-life-insurance-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/scopes/mutual-of-america-life-insurance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mutual-of-america-life-insurance-scopes.yml
- group: design
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/conformance/mutual-of-america-life-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mutual-of-america-life-insurance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/llms/mutual-of-america-life-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mutual-of-america-life-insurance-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/plans/mutual-of-america-life-insurance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mutual-of-america-life-insurance-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.mutualofamerica.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mutualofamerica
- group: operate
  title: ''
  type: Support
  url: https://www.mutualofamerica.com/customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.mutualofamerica.com/insights-and-tools/learning-center/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mutualofamerica.com/legal-information
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mutualofamerica.com/Privacy-Page
- group: start
  title: ''
  type: Login
  url: https://login.mutualofamerica.com
- group: commercial
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/terms/mutual-of-america-life-insurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mutual-of-america-life-insurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/privacy/mutual-of-america-life-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mutual-of-america-life-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/eligibility/mutual-of-america-life-insurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mutual-of-america-life-insurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mutual-of-america-life-insurance/data-license/mutual-of-america-life-insurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mutual-of-america-life-insurance-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: 'Mutual of America ships software only as an end-user product — a plan administration portal, online enrollment and a mobile app — and publishes no developer program: no developer/api/docs subdomain resolves, the 255-URL sitemap contains no developer or API page, and the only integration it markets (Payroll Integration, "Premier" and "Standard") is described in prose as a payroll file transfer with no published file layout, standard, or endpoint.'
  evidence:
  - status: 404
    url: https://www.mutualofamerica.com/openapi.json
  - status: 404
    url: https://www.mutualofamerica.com/llms.txt
  - status: 200
    url: https://www.mutualofamerica.com/employers/services/payroll-integration
  - status: 404
    url: https://api.github.com/orgs/mutualofamerica
  - status: 200
    url: https://login.mutualofamerica.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: Mutual of America Life Insurance Company is a mutual life insurance and retirement services provider headquartered in New York City, offering employer-sponsored retirement plans — 401(k), 403(b), 401(a) and 457 deferred compensation — alongside individual retirement products including Traditional, Roth, Rollover, Managed, Self-Select and Inherited IRAs, flexible premium annuities and interest-account and investment options. It serves nonprofit, business, governmental and tribal employers and their employees through a plan administration portal, payroll integration services, online enrollment and salary deferral, and automatic enrollment. Mutual of America publishes no public developer program, API reference or machine-readable API contract; the only machine-readable discovery documents it serves are the OpenID Connect and OAuth 2.0 authorization-server metadata on its customer identity host, login.mutualofamerica.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mutual-of-america-life-insurance.png
layout: provider
modified: '2026-08-28'
name: Mutual of America Life Insurance Company
nav: Providers
network: true
overview: 'Mutual of America Life Insurance Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Retirement, Financial Services, and Pensions.


  Mutual of America Life Insurance Company''s developer surface includes authentication, support, engineering blog, and 17 more developer resources.'
plans:
- name: Mutual of America Life Insurance Company Plans Pricing
  plan_count: 0
  slug: mutual-of-america-life-insurance-plans-pricing
press:
- date: ''
  title: Mutual of America Financial Group - Overview, News & ...
  url: https://www.zoominfo.com/c/mutual-of-america-life-insurance-co/71911491
- date: ''
  title: Virtual Assistant Important Information
  url: https://www.mutualofamerica.com/virtual-assistant-important-information
- date: ''
  title: 'Economic & Market Perspective: Year-End 2025 and 2026 ...'
  url: https://www.mutualofamerica.com/insights-and-tools/learning-center/emp/economic--market-perspective-january-2026
- date: ''
  title: Mutual of America Financial Group Names Christine ...
  url: https://www.prnewswire.com/news-releases/mutual-of-america-financial-group-names-christine-janofsky-as-executive-vice-president-chief-financial-officer-302459614.html
- date: ''
  title: What are some key issues investors should keep an eye on ...
  url: https://www.facebook.com/MutualofAmerica/posts/what-are-some-key-issues-investors-should-keep-an-eye-on-in-2026-joe-gaffoglio-p/866224722689607/
random_paper: 3
rate_limits:
- limit_count: 0
  name: Mutual of America Life Insurance Company Rate Limits
  slug: mutual-of-america-life-insurance-rate-limits
scopes:
- name: Mutual of America Life Insurance Company Scopes
  scope_count: 7
  slug: mutual-of-america-life-insurance-scopes
  summary_line: 7 scopes
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mutual-of-america-life-insurance/mutual-of-america-life-insurance-2026-10-11T111329.png
security:
- kind: authentication
  name: Mutual of America Life Insurance Company Authentication
  slug: mutual-of-america-life-insurance-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mutual of America Life Insurance Company Domain Security
  slug: mutual-of-america-life-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mutual-of-america-life-insurance
tags:
- Insurance
- Life Insurance
- Retirement
- Financial Services
- Pensions
- Annuities
- Wealth Management
- Identity
website: https://www.mutualofamerica.com
---
