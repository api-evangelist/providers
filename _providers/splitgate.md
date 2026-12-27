---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Splitgate Agentic Access
  operation_count: 5
  slug: splitgate-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.1047games.com
  baseurl_source: declared
  description: The Matches API from Splitgate — 1 operation(s) for matches.
  name: Splitgate Matches API
  slug: splitgate-matches-api
- baseURL: https://api.1047games.com
  baseurl_source: declared
  description: The Players API from Splitgate — 4 operation(s) for players.
  name: Splitgate Players API
  slug: splitgate-players-api
artifact_total: 11
collections:
- collection_type: open
  name: 1047 Games Third-Party Matches API
  slug: open-splitgate-matches-api
- collection_type: open
  name: 1047 Games Third-Party Players API
  slug: open-splitgate-players-api
common:
- group: operate
  href: https://artifacts.apis.io/splitgate/rate-limits/splitgate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splitgate-rate-limits.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/1047Games/sdk-api/issues
- group: agent
  href: https://artifacts.apis.io/splitgate/skills/splitgate-match-history.md
  title: ''
  type: AgentSkill
  url: skills/splitgate-match-history.md
- group: other
  href: https://artifacts.apis.io/splitgate/overlays/splitgate-third-party-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/splitgate-third-party-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.splitgate.com/
- group: company
  title: ''
  type: CompanyWebsite
  url: https://1047games.com/
- group: docs
  title: ''
  type: APIReference
  url: https://1047games.github.io/sdk-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1047Games
- group: operate
  title: ''
  type: Support
  url: https://support.splitgate.com/hc
- group: company
  title: ''
  type: Blog
  url: https://www.splitgate.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splitgate.com/tos-eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splitgate.com/privacy-policy
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.splitgate.com/code-of-conduct
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/splitgate
- group: build
  href: https://artifacts.apis.io/splitgate/packages/splitgate-packages.yml
  title: ''
  type: Packages
  url: packages/splitgate-packages.yml
- group: agent
  href: https://artifacts.apis.io/splitgate/well-known/splitgate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splitgate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/splitgate/security/splitgate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splitgate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/splitgate/llms/splitgate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splitgate-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/splitgate
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCdUA8I1gJ606kBa9MfTZIyw
- group: other
  title: ''
  type: Twitch
  url: https://www.twitch.tv/splitgate
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/splitgate/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Splitgate/
- group: other
  title: ''
  type: Forge
  url: https://forgeglobal.com/splitgate_stock/
- group: commercial
  href: https://artifacts.apis.io/splitgate/terms/splitgate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/splitgate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/splitgate/privacy/splitgate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/splitgate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/splitgate/eligibility/splitgate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/splitgate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/splitgate/ai-preferences/splitgate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/splitgate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/splitgate/data-license/splitgate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/splitgate-data-license.yml
created: '2026-08-05'
description: 'Splitgate is the free-to-play sci-fi arena first-person shooter franchise built by 1047 Games, the Stanford-founded studio behind the portal-plus-FPS formula that shipped as Splitgate (2019), Splitgate 2 (June 2025) and, after a full rebuild, SPLITGATE: Arena Reloaded (December 2025). Beyond the game itself, 1047 Games publishes a small public Third-Party API — an OpenAPI 3.0.1 contract served from the studio''s own GitHub organization with a Swagger UI reference — exposing player search, career and per-mode statistics, competitive ranks, match history and full match details so community stat trackers, esports tooling and leaderboard sites can build against real game data.'
image: https://lp-cms-prod.images.maverick-rooster.prod.1047games.com/tiny_Rooster_Social_Discord_Banner_960x540_2a5d61e42b.png
layout: provider
modified: '2026-08-05'
name: Splitgate
nav: Providers
network: true
overview: 'Splitgate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Matches API and Players API. Tagged areas include Company, Gaming, Video Games, Esports, and Player Statistics.


  The Splitgate catalog on APIs.io includes 1 Spectral governance ruleset.


  Splitgate''s developer surface includes API reference, support, engineering blog, YouTube channel, and 25 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 0
  name: Splitgate Rate Limits
  slug: splitgate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Splitgate API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: splitgate-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 37.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.68
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/splitgate/splitgate-2026-09-02T160519.png
security:
- kind: authentication
  name: Splitgate Authentication
  slug: splitgate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Splitgate Domain Security
  slug: splitgate-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Walk a Splitgate player's match history into full match detail
  slug: splitgate-match-history
  url: https://artifacts.apis.io/splitgate/skills/splitgate-match-history.md
- name: Look up a Splitgate player's stats and ranks
  slug: splitgate-player-lookup
  url: https://artifacts.apis.io/splitgate/skills/splitgate-player-lookup.md
slug: splitgate
tags:
- Company
- Gaming
- Video Games
- Esports
- Player Statistics
- Leaderboards
- Match Data
- Entertainment
website: https://www.splitgate.com/
---
