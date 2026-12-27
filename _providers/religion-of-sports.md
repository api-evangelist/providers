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
- group: auth
  href: https://artifacts.apis.io/religion-of-sports/security/religion-of-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/religion-of-sports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.religionofsports.com/
- group: company
  title: ''
  type: About
  url: https://www.religionofsports.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.religionofsports.com/news
- group: operate
  title: ''
  type: Contact
  url: https://www.religionofsports.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.religionofsports.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.religionofsports.com/california-privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/religion-of-sports
- group: agent
  href: https://artifacts.apis.io/religion-of-sports/llms/religion-of-sports-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/religion-of-sports-llms.txt
- group: commercial
  href: https://artifacts.apis.io/religion-of-sports/terms/religion-of-sports-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/religion-of-sports-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/religion-of-sports/privacy/religion-of-sports-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/religion-of-sports-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/religion-of-sports/eligibility/religion-of-sports-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/religion-of-sports-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/religion-of-sports/ai-preferences/religion-of-sports-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/religion-of-sports-ai-preferences.yml
coverage:
  checked: '2026-08-26'
  detail: Religion of Sports is a documentary film and sports-media production studio whose entire public surface is a six-page Webflow marketing and press site — there is no developer portal, no product to integrate with, and api.religionofsports.com does not resolve in DNS.
  evidence:
  - status: 404
    url: https://www.religionofsports.com/openapi.json
  - status: 404
    url: https://www.religionofsports.com/.well-known/agent-card.json
  - status: 404
    url: https://www.religionofsports.com/.well-known/api-catalog
  - status: 404
    url: https://www.religionofsports.com/llms.txt
  - status: 0
    url: https://api.religionofsports.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Religion of Sports is an Emmy Award-winning sports media and entertainment production studio founded in 2017 by Tom Brady, Michael Strahan and Gotham Chopra, headquartered in Santa Monica, California and operating as The Religion of Sports Media, Inc. The company produces premium non-fiction film, documentary series and branded content that examine why sports matter, distributed through Netflix, HBO, Paramount+, ESPN, Apple TV+, Showtime, Fox Sports and NBC Sports, with titles including Simone Biles Rising, In the Arena: Serena Williams, Made for March, 5-Star and Alex vs. ARod. It raised a $50M Series B led by Shamrock Capital in June 2022 to build a non-fiction studio arm and expand into new formats and non-sports categories. Its public surface is a marketing and press site; the company operates no developer program, publishes no API documentation, and exposes no machine-readable contract.'
image: https://cdn.prod.website-files.com/66b0c0227ef11307efb1cf8c/66bcfa9e74b41c90f32de3c2_Religion%20of%20Sports%20webclip.jpg
layout: provider
modified: '2026-08-26'
name: Religion of Sports
nav: Providers
network: true
overview: 'Religion of Sports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Entertainment, Sports, and Video.


  Religion of Sports'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/religion-of-sports/religion-of-sports-2026-09-02T153318.png
security:
- kind: domain-security
  name: Religion of Sports Domain Security
  slug: religion-of-sports-domain-security
  summary_line: TLSv1.3 · HSTS
slug: religion-of-sports
tags:
- Company
- Media
- Entertainment
- Sports
- Video
- Documentary
- Content Production
- Streaming
website: https://www.religionofsports.com/
---
