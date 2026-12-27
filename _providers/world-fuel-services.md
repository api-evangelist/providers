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
  href: https://artifacts.apis.io/world-fuel-services/security/world-fuel-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/world-fuel-services-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-fuel-services
- group: company
  title: ''
  type: Website
  url: https://www.world-kinect.com
- group: operate
  title: ''
  type: Support
  url: https://www.world-kinect.com/about-us/contact-world-kinect
- group: company
  title: ''
  type: Blog
  url: https://www.world-kinect.com/news-insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.world-kinect.com/your-privacy-center/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.world-kinect.com/website-terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://myworld.wfscorp.com/
- group: agent
  href: https://artifacts.apis.io/world-fuel-services/well-known/world-fuel-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/world-fuel-services-well-known.yml
- group: auth
  href: https://artifacts.apis.io/world-fuel-services/authentication/world-fuel-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/world-fuel-services-authentication.yml
- group: auth
  href: https://artifacts.apis.io/world-fuel-services/scopes/world-fuel-services-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/world-fuel-services-scopes.yml
- group: design
  href: https://artifacts.apis.io/world-fuel-services/conformance/world-fuel-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/world-fuel-services-conformance.yml
- group: agent
  href: https://artifacts.apis.io/world-fuel-services/llms/world-fuel-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/world-fuel-services-llms.txt
- group: commercial
  href: https://artifacts.apis.io/world-fuel-services/plans/world-fuel-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/world-fuel-services-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/world-fuel-services/rate-limits/world-fuel-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/world-fuel-services-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/world-fuel-services/terms/world-fuel-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/world-fuel-services-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/world-fuel-services/privacy/world-fuel-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/world-fuel-services-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/world-fuel-services/eligibility/world-fuel-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/world-fuel-services-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/world-fuel-services/ai-preferences/world-fuel-services-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/world-fuel-services-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/world-fuel-services/data-license/world-fuel-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/world-fuel-services-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Every World Kinect machine surface sits behind the myWorld customer portal, and portal access is granted only after a sales contact form — the company publishes no developer portal, no API reference and no contract, and the one anonymously readable machine-readable document on any host it controls is the Auth0 OIDC discovery metadata at auth.wfscorp.com.
  evidence:
  - status: 200
    url: https://auth.wfscorp.com/.well-known/openid-configuration
  - status: 200
    url: https://www.world-kinect.com/about-us/contact-us/portal-access-form
  - status: 404
    url: https://www.world-kinect.com/openapi.json
  - status: 200
    url: https://myworld.wfscorp.com/.well-known/agent-card.json
  - status: 0
    url: https://www.world-fuel-services.com
  reason: sales-gate
  state: gated
created: '2026-03-24'
description: 'World Fuel Services, which rebranded as World Kinect Corporation in 2023, is a Miami-based Fortune 100 global energy management company that supplies fuel, energy and related products and services across three segments — aviation, marine and land. It sells and distributes jet fuel, marine bunker fuel, diesel, gasoline, natural gas, power, lubricants and renewable fuels to airlines, business aviation operators, airports and FBOs, shipping fleets and ports, commercial and industrial customers, government and military accounts, and retail petroleum networks in more than 200 countries and territories. Its technology brands include the myWorld aviation portal and app, Trip View, AVCARD and EPIC fuel cards, the World Kinect Online energy portal, and the trip-support business acquired from Universal Weather and Aviation in 2024. Digital delivery is customer-portal-first: integrations such as fuel-price feeds into flight-planning platforms are arranged commercially rather than through
  a public developer program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/world-fuel-services.png
layout: provider
modified: '2026-08-29'
name: World Fuel Services
nav: Providers
network: true
overview: 'World Fuel Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 100, Energy, Aviation Fuel, Marine Fuel, and Fuel Distribution.


  World Fuel Services'' developer surface includes support, engineering blog, authentication, and 17 more developer resources.'
plans:
- name: World Fuel Services Plans Pricing
  plan_count: 0
  slug: world-fuel-services-plans-pricing
press:
- date: ''
  title: World Kinect acquires Universal Weather's Trip Support ...
  url: https://www.linkedin.com/posts/world-fuel-services_aviation-tripsupport-worldkinect-activity-7369021536176857088-xjBn
- date: ''
  title: 0001628280-24-019007 | DEFR14A | iXBRL Viewer
  url: https://ir.world-kinect.com/node/17936/ixbrl-viewer
- date: ''
  title: 418133(1) World Fuel Services 2023 Proxy.indb
  url: https://www.sec.gov/Archives/edgar/data/789460/000130817923000840/int_courtesy-pdf.pdf
- date: ''
  title: World Energy and World Fuel Services extend partnership ...
  url: https://www.prnewswire.com/news-releases/world-energy-and-world-fuel-services-extend-partnership-with-a-six-year-up-to-27-million-gallon-purchasing-agreement-301822314.html
- date: ''
  title: World Fuel Services Corporation Names Sharda Cherwoo to the ...
  url: https://ir.world-kinect.com/news-releases/news-release-details/world-fuel-services-corporation-names-sharda-cherwoo-board
random_paper: 18
rate_limits:
- limit_count: 0
  name: World Fuel Services Rate Limits
  slug: world-fuel-services-rate-limits
scopes:
- name: World Fuel Services Scopes
  scope_count: 14
  slug: world-fuel-services-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 19.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.81
  coverage:
    artifact_dirs: 19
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/world-fuel-services/world-fuel-services-2026-10-11T194753.png
security:
- kind: authentication
  name: World Fuel Services Authentication
  slug: world-fuel-services-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: World Fuel Services Domain Security
  slug: world-fuel-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: world-fuel-services
tags:
- Fortune 100
- Energy
- Aviation Fuel
- Marine Fuel
- Fuel Distribution
- Energy Management
- Sustainability
- Logistics
- Fuel Cards
website: https://www.world-kinect.com
---
