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
  href: https://artifacts.apis.io/sentry-insurance-group/security/sentry-insurance-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentry-insurance-group-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentryinsurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sentry
- group: company
  title: ''
  type: Website
  url: https://www.sentry.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.sentry.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.sentry.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.sentry.com/what-we-offer/resources/articles/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.sentry.com/about-us/company-news-and-events
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentry.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentry.com/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://insight.sentry.com/login
- group: company
  title: ''
  type: Careers
  url: https://www.sentry.com/careers
- group: agent
  href: https://artifacts.apis.io/sentry-insurance-group/well-known/sentry-insurance-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentry-insurance-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/sentry-insurance-group/well-known/sentry-insurance-group-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/sentry-insurance-group-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/sentry-insurance-group/authentication/sentry-insurance-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentry-insurance-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sentry-insurance-group/scopes/sentry-insurance-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sentry-insurance-group-scopes.yml
- group: design
  href: https://artifacts.apis.io/sentry-insurance-group/conformance/sentry-insurance-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentry-insurance-group-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sentry-insurance-group/llms/sentry-insurance-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentry-insurance-group-llms.txt
- group: build
  href: https://artifacts.apis.io/sentry-insurance-group/packages/sentry-insurance-group-packages.yml
  title: ''
  type: Packages
  url: packages/sentry-insurance-group-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sentry-insurance-group/plans/sentry-insurance-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentry-insurance-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sentry-insurance-group/rate-limits/sentry-insurance-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sentry-insurance-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sentry-insurance-group/terms/sentry-insurance-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sentry-insurance-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sentry-insurance-group/privacy/sentry-insurance-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sentry-insurance-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sentry-insurance-group/eligibility/sentry-insurance-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sentry-insurance-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sentry-insurance-group/ai-preferences/sentry-insurance-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sentry-insurance-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sentry-insurance-group/data-license/sentry-insurance-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sentry-insurance-group-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: 'Sentry Insurance ships insurance, not software: its 1,000+ URL sitemap.xml contains no /api, /developer or /docs path, its GitHub org holds 15 repositories that are all forks of third-party tooling, and the only machine-readable documents it serves anywhere are the OpenID Connect discovery files for the Okta tenant that logs customers into insight.sentry.com.'
  evidence:
  - status: 404
    url: https://www.sentry.com/developers
  - status: 404
    url: https://www.sentry.com/api
  - status: 404
    url: https://www.sentry.com/openapi.json
  - status: 404
    url: https://www.sentry.com/.well-known/api-catalog
  - status: 404
    url: https://www.dairylandinsurance.com/openapi.json
  - status: 200
    url: https://account.sentry.com/oauth2/default/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: Sentry Insurance is a US mutual insurance holding company headquartered in Stevens Point, Wisconsin, writing commercial property and casualty insurance, workers' compensation, business auto and trucking coverage, group life and health, annuities and 401(k) retirement plans for businesses and individuals. Its personal-lines brand is Dairyland, acquired in 1966, which writes non-standard auto and motorcycle policies, and the group agreed to acquire The General from American Family Insurance. Sentry holds an AM Best Financial Strength Rating of A+ (Superior) and also operates SentryWorld, a golf and event venue. Sentry Insurance publishes no public API, developer portal or machine-readable product contract; business is transacted through appointed independent agents and authenticated customer portals. Not to be confused with Sentry (Functional Software, Inc.) at sentry.io, the unrelated application error-monitoring company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sentry-insurance-group.png
layout: provider
modified: '2026-08-29'
name: Sentry Insurance
nav: Providers
network: true
overview: 'Sentry Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Insurance, Property and Casualty, Commercial Insurance, and Workers Compensation.


  Sentry Insurance''s developer surface includes support, engineering blog, authentication, and 23 more developer resources.'
plans:
- name: Sentry Insurance Plans Pricing
  plan_count: 0
  slug: sentry-insurance-group-plans-pricing
press:
- date: ''
  title: Sentry Lloyds of TX 'AApi' Financial Strength Rating Affirmed
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/133737
- date: ''
  title: APCIA Announces 2024 Class of Emerging Leaders
  url: https://www.publicnow.com/view/659C381469DE64D5A91998C958D93C8DB8C58B01
- date: ''
  title: David Shah-Pettyjohn, AINS - Claims Representative at ...
  url: https://www.linkedin.com/in/david-pettyjohn
- date: ''
  title: Affirms Ratings of Sentry Ins Group Members - Best's News
  url: https://news.ambest.com/newscontent.aspx?altsrc=149&refnum=233871
- date: ''
  title: Dairyland Privacy Policy
  url: https://www.dairylandinsurance.com/privacy
random_paper: 12
rate_limits:
- limit_count: 0
  name: Sentry Insurance Rate Limits
  slug: sentry-insurance-group-rate-limits
scopes:
- name: Sentry Insurance Scopes
  scope_count: 25
  slug: sentry-insurance-group-scopes
  summary_line: 25 scopes
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 16.6
      score: 28.2
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sentry-insurance-group/sentry-insurance-group-2026-10-11T125715.png
security:
- kind: authentication
  name: Sentry Insurance Authentication
  slug: sentry-insurance-group-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sentry Insurance Domain Security
  slug: sentry-insurance-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentry-insurance-group
tags:
- Fortune 1000
- Insurance
- Property and Casualty
- Commercial Insurance
- Workers Compensation
- Auto Insurance
- Retirement
- Annuities
- Mutual Insurance
- Financial Services
- Trucking
- Wisconsin
- United States
website: https://www.sentry.com
---
