---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The production 4.screen API. Automakers and mobility service providers integrate it into infotainment and navigation systems to render 4.screen content in the vehicle, and the 4.screen customer portal
  name: 4.screen Mobility Experience Cloud API
  slug: mobility-experience-cloud
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/4screen/security/4screen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/4screen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/4screen/security/4screen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4screen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://4screen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://4screen.com/faqs/
- group: operate
  title: ''
  type: Support
  url: https://4screen.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://4screen.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/4screen
- group: start
  title: ''
  type: SignUp
  url: https://portal.4screen.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://4screen.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://4screen.com/advertising-conditions-europe/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/4screen/
- group: other
  title: ''
  type: CaseStudies
  url: https://4screen.com/case-studies/
- group: auth
  href: https://artifacts.apis.io/4screen/authentication/4screen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/4screen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/4screen/scopes/4screen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/4screen-scopes.yml
- group: agent
  href: https://artifacts.apis.io/4screen/well-known/4screen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/4screen-well-known.yml
- group: auth
  href: https://artifacts.apis.io/4screen/well-known/4screen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/4screen-security.txt
- group: design
  href: https://artifacts.apis.io/4screen/conformance/4screen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/4screen-conformance.yml
- group: design
  href: https://artifacts.apis.io/4screen/lifecycle/4screen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/4screen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/4screen/conventions/4screen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/4screen-conventions.yml
- group: agent
  href: https://artifacts.apis.io/4screen/llms/4screen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4screen-llms.txt
- group: commercial
  href: https://artifacts.apis.io/4screen/plans/4screen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/4screen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/4screen/rate-limits/4screen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/4screen-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/4screen/security/4screen-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/4screen-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/4screen/errors/4screen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/4screen-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/4screen/terms/4screen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4screen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4screen/privacy/4screen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4screen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4screen/eligibility/4screen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4screen-eligibility.yml
coverage:
  checked: '2026-09-05'
  detail: 4.screen's API is real and central to the product — its own FAQ says automakers "can implement the 4screen API into their infotainment systems ... easily within days" — but api.4screen.com answers HTTP 401 AUTHENTICATION_FAILED on every path including /openapi.json, /v3/api-docs and /graphql, docs.4screen.com and developer.4screen.com do not resolve in DNS, and both the OEM page and the advertiser page replace a reference with a "Book an OEM Partnership Meeting" form. The only machine-readable contract 4.screen publishes anonymously is its Keycloak OIDC/OAuth discovery document.
  evidence:
  - status: 401
    url: https://api.4screen.com/v3/api-docs
  - status: 401
    url: https://api.4screen.com/openapi.json
  - status: 401
    url: https://api.4screen.com/graphql
  - status: 200
    url: https://4screen.com/4-automotives/
  - status: 200
    url: https://api.4screen.com/auth/realms/fourscreen/.well-known/openid-configuration
  reason: sales-gate
  state: gated
created: '2026-09-05'
description: '4.screen GmbH (Munich, Germany) operates the Driver Interaction Platform — a two-sided in-car marketplace connecting businesses with drivers in real time through the vehicle''s built-in navigation and infotainment screen. Its Mobility Experience Cloud (MXC) connects by API to automaker vehicle backends, and brands buy four placement formats through it: Branded Pins (a logo on the in-car map at a business location), Sponsored Search (paid ranking in in-car navigation results), Recommendations (context-aware offers driven by vehicle signals) and Detail Screen (an interactive promotion with engagement tracking). OEM partners include Audi, Volkswagen, Skoda, Nissan, Hyundai, Kia and the Stellantis brands; advertisers include McDonald''s, Shell, KFC, Waitrose, Kaufland and Coop. The API is real and central to the product, but entirely gated: api.4screen.com answers HTTP 401 on every path, and there is no public developer portal, reference or specification.'
image: https://4screen.com/wp-content/uploads/2024/06/4screen_logo.svg
layout: provider
modified: '2026-09-05'
name: 4.screen
nav: Providers
network: true
overview: '4.screen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Automotive, and Mobility.


  4.screen''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 22 more developer resources.'
plans:
- name: 4.screen Plans Pricing
  plan_count: 0
  slug: 4screen-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: 4.screen Rate Limits
  slug: 4screen-rate-limits
scopes:
- name: 4.screen Scopes
  scope_count: 14
  slug: 4screen-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.61
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/4screen/4screen-2026-10-11T092127.png
security:
- kind: authentication
  name: 4.screen Authentication
  slug: 4screen-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 4.screen Domain Security
  slug: 4screen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 4.screen Vulnerability Disclosure
  slug: 4screen-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 4screen
tags:
- Company
- Advertising
- AdTech
- Automotive
- Mobility
- Connected Vehicles
- In-Car Commerce
- Location
- Navigation
- Marketing
- Germany
website: https://4screen.com/
---
