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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/lilith-games/security/lilith-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lilith-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lilith.com/
- group: company
  title: ''
  type: About
  url: https://www.lilith.com/us
- group: company
  title: ''
  type: Blog
  url: https://www.lilith.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lilithgames
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lilith.com/termofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lilith.com/privacy
- group: agent
  href: https://artifacts.apis.io/lilith-games/llms/lilith-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lilith-games-llms.txt
- group: agent
  href: https://artifacts.apis.io/lilith-games/well-known/lilith-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lilith-games-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/lilith-games/terms/lilith-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lilith-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lilith-games/privacy/lilith-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lilith-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lilith-games/eligibility/lilith-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lilith-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lilith-games/ai-preferences/lilith-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lilith-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lilith-games/data-license/lilith-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lilith-games-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lilithgames/a2wave
created: '2026-07-17'
description: 'Lilith Games (上海莉莉丝网络科技有限公司) is a Shanghai-headquartered video game developer and publisher founded in 2013, known for globally distributed mobile and PC titles including Rise of Kingdoms (万国觉醒), AFK Arena (剑与远征), AFK Journey (剑与远征：启程), Farlight 84 (远光84), Warpath (战火勋章), Art of Conquest (剑与家园) and a portfolio of indie games. The company operates as a consumer game publisher rather than an API platform: it publishes no public developer portal, API documentation, or partner API program. Its public engineering surface is the LilithGames GitHub organization, which open-sources backend and build infrastructure (Go networking and reverse-proxy tooling, build caching, Perforce virtual file system work) rather than client SDKs for a Lilith API. Surfaced as a portfolio company of IDG Capital.'
image: https://lilithimage.lilithcdn.com/allgames-official-web/lilith/pc/cn/favicon.ico
layout: provider
modified: '2026-07-19'
name: Lilith Games
nav: Providers
network: true
overview: 'Lilith Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Video Games, Game Development, and Game Publishing.


  Lilith Games'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.27
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 8.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lilith-games/lilith-games-2026-07-25T225155.png
security:
- kind: domain-security
  name: Lilith Games Domain Security
  slug: lilith-games-domain-security
  summary_line: TLSv1.3
slug: lilith-games
tags:
- Company
- Consumer
- Video Games
- Game Development
- Game Publishing
- Mobile Games
- Entertainment
- China
website: https://www.lilith.com/
---
