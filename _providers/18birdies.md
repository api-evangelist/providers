---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: auth
  href: https://artifacts.apis.io/18birdies/security/18birdies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/18birdies-domain-security.yml
- group: company
  title: 18Birdies
  type: Website
  url: https://18birdies.com/
- group: operate
  title: 18Birdies Knowledge Base
  type: Support
  url: https://help.18birdies.com/
- group: company
  title: 18Birdies Clubhouse
  type: Blog
  url: https://18birdies.com/clubhouse/
- group: commercial
  title: 18Birdies Premium
  type: Pricing
  url: https://18birdies.com/premium/
- group: start
  title: Get the App
  type: SignUp
  url: https://18birdies.com/install/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://18birdies.com/legal/terms/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://18birdies.com/legal/privacy-policy/
- group: build
  title: 18Birdies on GitHub
  type: GitHubOrganization
  url: https://github.com/18Birdies
- group: commercial
  href: https://artifacts.apis.io/18birdies/plans/18birdies-plans-pricing.yml
  title: Subscription plans
  type: Plans
  url: plans/18birdies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/18birdies/rate-limits/18birdies-rate-limits.yml
  title: Rate limits
  type: RateLimits
  url: rate-limits/18birdies-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/18birdies/packages/18birdies-packages.yml
  title: Client packages
  type: Packages
  url: packages/18birdies-packages.yml
- group: auth
  href: https://artifacts.apis.io/18birdies/security/18birdies-domain-security.yml
  title: Domain security posture
  type: DomainSecurity
  url: security/18birdies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/18birdies/llms/18birdies-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/18birdies-llms.txt
- group: commercial
  href: https://artifacts.apis.io/18birdies/terms/18birdies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/18birdies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/18birdies/privacy/18birdies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/18birdies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/18birdies/eligibility/18birdies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/18birdies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/18birdies/ai-preferences/18birdies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/18birdies-ai-preferences.yml
coverage:
  checked: '2026-09-05'
  detail: 18Birdies ships only an end-user golf app — its site has no /developers, /developer, /api or /docs page (all 404), its Help Scout knowledge base has no API or integration category, and the mobile backend at api.18birdies.com answers 403 at the root and 404 on every OpenAPI, Swagger, GraphQL and .well-known discovery path.
  evidence:
  - status: 404
    url: https://18birdies.com/developers
  - status: 404
    url: https://18birdies.com/llms.txt
  - status: 404
    url: https://api.18birdies.com/openapi.json
  - status: 404
    url: https://api.18birdies.com/graphql
  - status: 403
    url: https://api.18birdies.com/
  - status: 404
    url: https://18birdies.com/.well-known/api-catalog
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: 18Birdies is a golf technology company behind the 18Birdies mobile app — a golf GPS rangefinder, digital scorecard, shot- and stat-tracking platform and social network for golfers, founded in 2014. The app combines Google Maps-derived course imagery and elevation with hole-by-hole GPS distances, 3D green maps, wind and slope adjustment, club recommendations, strokes-gained analytics, an AI Swing Analyzer, handicap tracking, side games and tournament/league management across a worldwide golf course database. It operates a freemium consumer subscription (a free tier plus Premium) with companion Apple Watch and Wear OS experiences. 18Birdies runs a production backend at api.18birdies.com that serves its own mobile clients, but as of this profiling pass it publishes no public developer program, no API reference, and no machine-readable contract.
image: https://18birdies.com/public-images/apple-touch-icon.png
layout: provider
modified: '2026-09-05'
name: 18Birdies
nav: Providers
network: true
overview: '18Birdies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, Sports, Mobile App, Location, and Geolocation.


  18Birdies'' developer surface includes support, engineering blog, pricing, signup flow, and 14 more developer resources.'
plans:
- name: 18Birdies Plans Pricing
  plan_count: 4
  slug: 18birdies-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: 18Birdies Rate Limits
  slug: 18birdies-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 20.9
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
screenshot: https://apis.io/screenshots/18birdies/18birdies-2026-10-11T092009.png
security:
- kind: domain-security
  name: 18Birdies Domain Security
  slug: 18birdies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 18birdies
tags:
- Golf
- Sports
- Mobile App
- Location
- Geolocation
- Mapping
- Consumer
- Fitness
- Social
- Analytics
- Tournaments
- Subscription
website: https://18birdies.com/
---
