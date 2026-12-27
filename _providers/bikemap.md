---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bikemap.net/feed/
- group: auth
  href: https://artifacts.apis.io/bikemap/security/bikemap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bikemap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bikemap.net
- group: operate
  title: ''
  type: Support
  url: https://help.bikemap.net/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.bikemap.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bikemap.net/en/premium/
- group: start
  title: ''
  type: Login
  url: https://www.bikemap.net/en/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.bikemap.net/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.bikemap.net/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bikemap
- group: commercial
  href: https://artifacts.apis.io/bikemap/terms/bikemap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bikemap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bikemap/privacy/bikemap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bikemap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bikemap/eligibility/bikemap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bikemap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bikemap/ai-preferences/bikemap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bikemap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bikemap/data-license/bikemap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bikemap-data-license.yml
created: '2026-07-17'
description: Bikemap is a Vienna-based cycling platform (backed by Speedinvest) offering a route planner, turn-by-turn bike navigation, and one of the world's largest communities of user-generated cycling routes across road, mountain, gravel, and e-bike riding. Riders plan routes in a web and mobile route editor, discover millions of community routes, record and share rides, download offline maps, and sync with Garmin, Wahoo, Apple Watch, and Wear OS devices. Bikemap operates a consumer product surface (web, iOS, Android) and does not publish a documented public developer API; this profile captures its identity, published web properties, and probed domain-security posture.
image: https://www.bikemap.net/website-assets/icons/apple-touch-icon-180x180.png
layout: provider
modified: '2026-10-06'
name: Bikemap
nav: Providers
network: true
overview: 'Bikemap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cycling, Navigation, Maps, and Route Planning.


  Bikemap''s developer surface includes support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bikemap/bikemap-2026-07-25T202935.png
security:
- kind: domain-security
  name: Bikemap Domain Security
  slug: bikemap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bikemap
tags:
- Company
- Cycling
- Navigation
- Maps
- Route Planning
- Mobility
- Outdoor
- Consumer App
website: https://www.bikemap.net
---
