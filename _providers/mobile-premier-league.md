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
  href: https://artifacts.apis.io/mobile-premier-league/security/mobile-premier-league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobile-premier-league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mplgames.com/
- group: operate
  title: ''
  type: Support
  url: https://www.mplgames.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.mplgames.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mplgames.com/blog/feed
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mplgames.com/about-us/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mplgames.com/about-us/privacy-policy
- group: design
  href: https://artifacts.apis.io/mobile-premier-league/lifecycle/mobile-premier-league-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mobile-premier-league-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/mobile-premier-league/llms/mobile-premier-league-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobile-premier-league-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mobile-premier-league/terms/mobile-premier-league-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mobile-premier-league-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mobile-premier-league/privacy/mobile-premier-league-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mobile-premier-league-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mobile-premier-league/eligibility/mobile-premier-league-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mobile-premier-league-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mobile-premier-league/ai-preferences/mobile-premier-league-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mobile-premier-league-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mobile-premier-league/data-license/mobile-premier-league-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mobile-premier-league-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: MPL's game-developer program is gone at the DNS layer — docs.developer.mpl.live returns NXDOMAIN and developer.mpl.live is a dangling CNAME to a deleted AWS load balancer (dualstack.prod-developer-dashboard-2060818981.ap-south-1.elb.amazonaws.com, itself NXDOMAIN) — and the surviving hosts publish nothing machine-readable, with api.mpl.live returning a JSON 404 to every spec, GraphQL and /.well-known/ path probed.
  evidence:
  - status: 0
    url: https://docs.developer.mpl.live/docs
  - status: 0
    url: https://developer.mpl.live/
  - status: 404
    url: https://api.mpl.live/openapi.json
  - status: 404
    url: https://www.mplgames.com/.well-known/api-catalog
  - status: 200
    url: https://www.mplgames.com/about-us
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: Mobile Premier League (MPL) is a mobile skill-gaming and esports platform founded in 2018 and headquartered in Bengaluru, India, operated by Galactus Funware Technology. It distributes a catalog of casual, card, board and fantasy-sports titles inside a single app and runs tournaments and contests around them, reporting more than 100 million registered users across Asia, Europe and North America. MPL historically ran a game-developer program — a Developer Dashboard and a publish-and-monetize SDK at developer.mpl.live, documented at docs.developer.mpl.live — that let third-party studios ship a single build to the MPL app under a revenue-share agreement. That program's hosts no longer resolve, and MPL publishes no public REST, GraphQL, MCP or event API today. Following India's Promotion and Regulation of Online Gaming Act, 2025, MPL discontinued real-money gaming in India; www.mplgames.com is the live consumer surface, principally serving the United States.
image: https://cms-origin.mpl.live/cms-latest-env/images/MPL_logo_13457e45ff_c5f37df2e8.webp
layout: provider
modified: '2026-08-25'
name: Mobile Premier League
nav: Providers
network: true
overview: 'Mobile Premier League is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Gaming, Esports, and Skill Gaming.


  Mobile Premier League''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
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
    developer_ergonomics: 7.0
    discoverability: 48.2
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
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mobile-premier-league/mobile-premier-league-2026-09-02T150557.png
security:
- kind: domain-security
  name: Mobile Premier League Domain Security
  slug: mobile-premier-league-domain-security
  summary_line: TLSv1.3
slug: mobile-premier-league
tags:
- Company
- Gaming
- Mobile Gaming
- Esports
- Skill Gaming
- Games
- Consumer
- Entertainment
- Tournaments
- India
website: https://www.mplgames.com/
---
