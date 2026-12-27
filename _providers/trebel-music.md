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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/trebel-music/security/trebel-music-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trebel-music-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trebel-music/llms/trebel-music-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trebel-music-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trebel-music/plans/trebel-music-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trebel-music-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trebel-music/rate-limits/trebel-music-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trebel-music-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/trebel-music/security/trebel-music-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trebel-music-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home.trebel.io/
- group: operate
  title: ''
  type: Support
  url: https://home.trebel.io/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://home.trebel.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.trebel.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://home.trebel.io/bug-program
- group: company
  title: ''
  type: X (Twitter)
  url: https://twitter.com/trebelmusic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trebelmusic/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCPy1kySujznHGx2wHXwUWTg
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/trebelapp
- group: commercial
  href: https://artifacts.apis.io/trebel-music/terms/trebel-music-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trebel-music-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trebel-music/privacy/trebel-music-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trebel-music-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trebel-music/eligibility/trebel-music-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trebel-music-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trebel-music/ai-preferences/trebel-music-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trebel-music-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trebel-music/data-license/trebel-music-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trebel-music-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: TREBEL is a consumer music app with no developer program at all — its sitemap lists 45 pages and not one is a developer portal, API reference or spec, and api.trebel.io is a private nginx backend for the mobile apps that returns 404 on its root and on every OpenAPI/GraphQL/MCP/agent-card path probed.
  evidence:
  - status: 404
    url: https://api.trebel.io/openapi.json
  - status: 404
    url: https://api.trebel.io/
  - status: 200
    url: https://home.trebel.io/sitemap.xml
  - status: 404
    url: https://home.trebel.io/docs
  - status: 404
    url: https://api.trebel.io/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-30'
description: TREBEL Music (operated by M&M Media, Inc.) is an advertising-sponsored, legally licensed music download and streaming service that lets people download and listen to music offline at no cost. Founded in 2014 by Gary Mekikian, Corey Jones and Luis Soto Durazo and headquartered in Stamford, Connecticut with offices in Mexico City, Jakarta, Bogota, Los Angeles and Miami, TREBEL licenses catalog from Universal Music Group, Sony Music Entertainment, Warner Music Group and independent labels, and monetizes through digital advertising, branded experiences, virtual goods and a TREBEL Max tier rather than a conventional paid subscription. TREBEL is a consumer mobile product distributed through the Apple App Store, Google Play and Huawei AppGallery; it publishes no public developer program, API reference, SDK or machine-readable contract.
image: https://home.trebel.io/TREBEL_favicon.png
layout: provider
modified: '2026-08-30'
name: TREBEL Music
nav: Providers
network: true
overview: 'TREBEL Music is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Streaming, Media, and Entertainment.


  TREBEL Music''s developer surface includes support, YouTube channel, and 17 more developer resources.'
plans:
- name: TREBEL Music Plans Pricing
  plan_count: 0
  slug: trebel-music-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: TREBEL Music Rate Limits
  slug: trebel-music-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trebel-music/trebel-music-2026-09-02T164157.png
security:
- kind: domain-security
  name: TREBEL Music Domain Security
  slug: trebel-music-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TREBEL Music Vulnerability Disclosure
  slug: trebel-music-vulnerability-disclosure
  summary_line: Hackerone
slug: trebel-music
tags:
- Company
- Music
- Music Streaming
- Media
- Entertainment
- Mobile App
- Advertising
- Consumer
website: https://home.trebel.io/
---
