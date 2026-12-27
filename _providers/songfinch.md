---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.songfinch.com/
- group: operate
  title: ''
  type: Support
  url: https://www.songfinch.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.songfinch.com/hc
- group: company
  title: ''
  type: Blog
  url: https://blog.songfinch.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.songfinch.com/store
- group: start
  title: ''
  type: SignUp
  url: https://www.songfinch.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.songfinch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.songfinch.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/songfinch
- group: company
  title: ''
  type: Careers
  url: https://www.songfinch.com/careers
- group: auth
  href: https://artifacts.apis.io/songfinch/well-known/songfinch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/songfinch-security.txt
- group: agent
  href: https://artifacts.apis.io/songfinch/well-known/songfinch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/songfinch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/songfinch/security/songfinch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/songfinch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/songfinch/security/songfinch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/songfinch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/songfinch/security/songfinch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songfinch-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/songfinch/plans/songfinch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/songfinch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/songfinch/rate-limits/songfinch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/songfinch-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/songfinch/llms/songfinch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/songfinch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/songfinch/terms/songfinch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/songfinch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/songfinch/privacy/songfinch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/songfinch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/songfinch/eligibility/songfinch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/songfinch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/songfinch/ai-preferences/songfinch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/songfinch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/songfinch/data-license/songfinch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/songfinch-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Songfinch is a direct-to-consumer custom-song marketplace with no developer program at all — no developer portal, docs host, or API reference resolves (developer/docs/dev/api-docs/partners.songfinch.com all fail DNS), and the one live API host, api.songfinch.com, is a private Rails storefront backend that answers 200 {"message":"Hello, world!"} at its root and {"status":404,"error":"Not Found"} on every OpenAPI, Swagger, GraphQL and docs path probed.
  evidence:
  - status: 200
    url: https://api.songfinch.com/
  - status: 404
    url: https://api.songfinch.com/openapi.json
  - status: 404
    url: https://api.songfinch.com/swagger.json
  - status: 404
    url: https://api.songfinch.com/graphql
  - status: 404
    url: https://api.songfinch.com/.well-known/agent-card.json
  - status: 200
    url: https://www.songfinch.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: Songfinch is a Chicago-based direct-to-consumer music gifting platform that pairs customers with a curated community of independent professional singer-songwriters to produce one-of-a-kind personalized songs. A buyer picks an artist by genre, mood and tempo, submits the story and details behind the occasion through a guided song builder, and the artist writes, records and delivers an original recording to a shareable song page, with add-on products spanning lyric prints, vinyl, CDs, sheet music, QR plaques, streaming release and rights upgrades. Songfinch operates a two-sided marketplace — a consumer storefront plus an artist application and artist admin — and has paid out tens of millions of dollars to independent artists. It publishes no public developer program, API documentation, or machine-readable contract; api.songfinch.com is a private first-party application backend for its own storefront.
image: https://content.songfinch.com/res/songfinch/image/statics/logo_sf_ag.png
layout: provider
modified: '2026-08-28'
name: Songfinch
nav: Providers
network: true
overview: 'Songfinch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Marketplace, E-Commerce, and Gifting.


  Songfinch''s developer surface includes support, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Songfinch Plans Pricing
  plan_count: 1
  slug: songfinch-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Songfinch Rate Limits
  slug: songfinch-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/songfinch/songfinch-2026-09-02T160215.png
security:
- kind: domain-security
  name: Songfinch Domain Security
  slug: songfinch-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Songfinch Vulnerability Disclosure
  slug: songfinch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: songfinch
tags:
- Company
- Music
- Marketplace
- E-Commerce
- Gifting
- Consumer
- Entertainment
- Creator Economy
- Personalization
website: https://www.songfinch.com/
---
