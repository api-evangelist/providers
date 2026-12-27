---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/euler-motors/plans/euler-motors-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/euler-motors-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/euler-motors/rate-limits/euler-motors-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/euler-motors-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/euler-motors/security/euler-motors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euler-motors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eulermotors.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.eulermotors.com/en/blogs/
- group: company
  title: ''
  type: News
  url: https://www.eulermotors.com/en/news/
- group: operate
  title: ''
  type: Support
  url: https://www.eulermotors.com/en/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eulermotors.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eulermotors.com/en/policy/
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.eulermotors.com/en/refund/
- group: company
  title: ''
  type: About
  url: https://www.eulermotors.com/en/about-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eulermotors/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/EulerMotors
- group: agent
  href: https://artifacts.apis.io/euler-motors/llms/euler-motors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/euler-motors-llms.txt
- group: commercial
  href: https://artifacts.apis.io/euler-motors/terms/euler-motors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/euler-motors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/euler-motors/privacy/euler-motors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/euler-motors-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Euler Motors ships connected-vehicle software only as end-user products — the Shepherd Lite mobile app and the login-gated Shepherd Enterprise fleet console — and publishes no developer portal, API reference, OpenAPI/GraphQL/AsyncAPI specification, SDK or webhook catalog on any of its hosts; the Shepherd console's own backend is a private AWS API Gateway deployment that answers anonymous requests with 403 Forbidden.
  evidence:
  - status: 200
    url: https://www.eulermotors.com/en/vehicle-intelligence/
  - status: 404
    url: https://shepherd.eulermotors.com/openapi.json
  - status: 403
    url: https://www.eulermotors.com/.well-known/security.txt
  - status: 200
    url: https://www.eulermotors.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Euler Motors is an Indian electric commercial vehicle manufacturer headquartered in New Delhi, building battery-electric cargo and light commercial vehicles for last-mile logistics — the HiLoad and Turbo electric three-wheelers and the Storm EV four-wheeler light commercial vehicle range. Alongside the vehicles the company operates Euler Shepherd, a connected-vehicle telematics platform delivered as two end-user products: Shepherd Lite (a mobile app for real-time vehicle location, battery state of charge, range, charging status and alerts) and Shepherd Enterprise (a browser-based fleet console with trip, utilization and operations reporting). Euler Motors publishes no public developer program: there is no developer portal, API reference, OpenAPI/AsyncAPI specification, SDK, webhook catalog or partner integration documentation on any host it controls. The Shepherd web console is a single-page application whose backend answers anonymous requests with 403, so the telematics data
  surface is reachable only to vehicle owners inside the product. The company does publish an llms.txt at its web root, directing AI crawlers to its product, service-network and blog pages.'
image: https://www.eulermotors.com/euler_white_logo.png
layout: provider
modified: '2026-08-12'
name: Euler Motors
nav: Providers
network: true
overview: 'Euler Motors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Commercial Vehicles, and Logistics.


  Euler Motors'' developer surface includes engineering blog, product news, support, YouTube channel, and 12 more developer resources.'
plans:
- name: Euler Motors Plans Pricing
  plan_count: 0
  slug: euler-motors-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Euler Motors Rate Limits
  slug: euler-motors-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/euler-motors/euler-motors-2026-09-02T145423.png
security:
- kind: domain-security
  name: Euler Motors Domain Security
  slug: euler-motors-domain-security
  summary_line: TLSv1.3 · DMARC
slug: euler-motors
tags:
- Company
- Automotive
- Electric Vehicles
- Commercial Vehicles
- Logistics
- Telematics
- Fleet Management
- Transportation
- Manufacturing
- India
website: https://www.eulermotors.com/en/
---
