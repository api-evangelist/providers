---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Chess.com Agentic Access
  operation_count: 29
  slug: chess-com-agentic-access
  summary_line: 29 operations
api_count: 1
apis:
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Club profiles, members, and team matches
  name: Chess.com Clubs API
  slug: chess-com-clubs-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Country profiles, players, and clubs
  name: Chess.com Countries API
  slug: chess-com-countries-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Daily, live, and archived games (JSON and PGN)
  name: Chess.com Games API
  slug: chess-com-games-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  conformant_ops: 0
  description: Live leaderboards across time controls and variants
  name: Chess.com Leaderboards API
  slug: chess-com-leaderboards-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Daily and live team match details
  name: Chess.com Matches API
  slug: chess-com-matches-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Profiles, stats, online state, archives, clubs, matches, tournaments
  name: Chess.com Players API
  slug: chess-com-players-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  conformant_ops: 2
  description: Daily and random puzzles
  name: Chess.com Puzzles API
  slug: chess-com-puzzles-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  conformant_ops: 1
  description: Chess.com streamers
  name: Chess.com Streamers API
  slug: chess-com-streamers-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Lists of titled players by FIDE title
  name: Chess.com Titled Players API
  slug: chess-com-titled-players-api
- baseURL: https://api.chess.com/pub/
  baseurl_source: declared
  description: Tournament details, rounds, and groups
  name: Chess.com Tournaments API
  slug: chess-com-tournaments-api
artifact_total: 37
collections:
- collection_type: open
  name: Chess.com Published Data Clubs API
  slug: open-chess-com-clubs-api
- collection_type: open
  name: Chess.com Published Data Clubs Countries API
  slug: open-chess-com-countries-api
- collection_type: open
  name: Chess.com Published Data Clubs Games API
  slug: open-chess-com-games-api
- collection_type: open
  name: Chess.com Published Data Clubs Leaderboards API
  slug: open-chess-com-leaderboards-api
- collection_type: open
  name: Chess.com Published Data Clubs Matches API
  slug: open-chess-com-matches-api
- collection_type: open
  name: Chess.com Published Data Clubs Players API
  slug: open-chess-com-players-api
- collection_type: open
  name: Chess.com Published Data API
  slug: open-chess-com-published-data-api
- collection_type: open
  name: Chess.com Published Data Clubs Puzzles API
  slug: open-chess-com-puzzles-api
- collection_type: open
  name: Chess.com Published Data Clubs Streamers API
  slug: open-chess-com-streamers-api
- collection_type: open
  name: Chess.com Published Data Clubs Titled Players API
  slug: open-chess-com-titled-players-api
- collection_type: open
  name: Chess.com Published Data Clubs Tournaments API
  slug: open-chess-com-tournaments-api
common:
- group: design
  href: https://artifacts.apis.io/chess-com/rules/chess-com-rules.yml
  title: ''
  type: Spectral
  url: rules/chess-com-rules.yml
- group: design
  href: https://artifacts.apis.io/chess-com/rules/chess-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chess-com-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chess-com/data-model/chess-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chess-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/chess-com/security/chess-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chess-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/chess-com/errors/chess-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chess-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chess-com/conformance/chess-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chess-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chess-com/llms/chess-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chess-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/chess-com/well-known/chess-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chess-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/chess-com/well-known/chess-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chess-com-security.txt
- group: auth
  href: https://artifacts.apis.io/chess-com/well-known/chess-com-chess-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chess-com-chess-security.txt
- group: agent
  href: https://artifacts.apis.io/chess-com/well-known/chess-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chess-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chess-com/hosts/chess-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chess-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/chess-com/integrations/chess-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chess-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chess-com/vendors/chess-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chess-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/chess-com/packages/chess-com-packages.yml
  title: ''
  type: Packages
  url: packages/chess-com-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.chess.com/register?returnUrl=https://www.chess.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.chess.com/member/news
- group: other
  href: https://artifacts.apis.io/chess-com/capabilities/chess-com-capability-edges.yml
  title: Chess.com Business Capability Map
  type: CapabilityMap
  url: capabilities/chess-com-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.chess.com/
- group: agent
  href: https://artifacts.apis.io/chess-com/agentic-access/chess-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chess-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chess-com/security/chess-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chess-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chess-com/security/chess-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chess-com-domain-security.yml
- group: start
  title: Chess.com Home
  type: Portal
  url: https://www.chess.com
- group: docs
  title: Published Data API
  type: Documentation
  url: https://www.chess.com/news/view/published-data-api
- group: docs
  title: Help Center — PubAPI
  type: Documentation
  url: https://support.chess.com/en/articles/9650547-published-data-api
- group: commercial
  title: Premium Membership
  type: Pricing
  url: https://www.chess.com/membership
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.chess.com/legal/privacy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.chess.com/legal
- group: company
  title: About Chess.com
  type: AboutUs
  url: https://www.chess.com/about
- group: company
  title: News
  type: Blog
  url: https://www.chess.com/news
- group: company
  title: Articles
  type: Blog
  url: https://www.chess.com/article
- group: operate
  title: Forums
  type: Forums
  url: https://www.chess.com/forum
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/chess-com
- group: company
  title: Twitter / X
  type: Twitter
  url: https://twitter.com/chesscom
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/chess
- group: other
  title: Twitch
  type: Twitch
  url: https://www.twitch.tv/chess
- group: build
  title: Chess.com GitHub
  type: GitHubOrganization
  url: https://github.com/chess
- group: operate
  title: Coaches
  type: Support
  url: https://www.chess.com/coaches
- group: docs
  title: Streamers
  type: Documentation
  url: https://www.chess.com/streamers
- group: docs
  title: Leaderboards
  type: Documentation
  url: https://www.chess.com/leaderboard
- group: build
  title: chess-web-api (Node.js wrapper)
  type: SDKs
  url: https://github.com/andyruwruw/chess-web-api
- group: build
  title: chess-web-api on npm
  type: SDKs
  url: https://www.npmjs.com/package/chess-web-api
- group: build
  title: chess.com (Python wrapper)
  type: SDKs
  url: https://github.com/sarartur/chess.com
- group: build
  title: chess-com-api (async Python)
  type: SDKs
  url: https://github.com/Stupidoodle/chess-com-api
- group: build
  title: chess-com-pubapi-java-wrapper (Java)
  type: SDKs
  url: https://github.com/sornerol/chess-com-pubapi-java-wrapper
- group: build
  title: chess-pub-api-client (Ruby)
  type: SDKs
  url: https://github.com/chrismaltais/chess-pub-api-client
- group: commercial
  href: https://artifacts.apis.io/chess-com/plans/chess-com-plans-pricing.yml
  title: Chess.com Plans
  type: Plans
  url: plans/chess-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chess-com/rate-limits/chess-com-rate-limits.yml
  title: Chess.com Rate Limits
  type: RateLimits
  url: rate-limits/chess-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chess-com/finops/chess-com-finops.yml
  title: Chess.com FinOps
  type: FinOps
  url: finops/chess-com-finops.yml
- group: design
  href: https://artifacts.apis.io/chess-com/vocabulary/chess-com-vocabulary.yml
  title: Chess.com Vocabulary
  type: Vocabulary
  url: vocabulary/chess-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/chess-com/terms/chess-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chess-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chess-com/privacy/chess-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chess-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chess-com/eligibility/chess-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chess-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chess-com/ai-preferences/chess-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chess-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chess-com/data-license/chess-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chess-com-data-license.yml
created: '2026-05-25'
description: Chess.com is an online chess platform. Its public data API exposes player profiles and game archives, clubs, team matches, tournaments, leaderboards, titled players and country data.
examples:
- key_count: 2
  name: Chess.com Get Daily Puzzle Example
  slug: chess-com-get-daily-puzzle-example
- key_count: 2
  name: Chess.com Get Monthly Archive Example
  slug: chess-com-get-monthly-archive-example
- key_count: 2
  name: Chess.com Get Player Profile Example
  slug: chess-com-get-player-profile-example
finops:
- has_sources: true
  method: generated
  name: Chess.com Finops
  primary_unit: ''
  service_category: ''
  slug: chess-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chess-com.png
json_schemas:
- name: Chess.com Club
  property_count: 14
  slug: chess-com-club
- name: Chess.com Game
  property_count: 16
  slug: chess-com-game
- name: Chess.com Player
  property_count: 17
  slug: chess-com-player
json_structures:
- name: Chess.com Player Structure
  property_count: 0
  slug: chess-com-player-structure
jsonld:
- class_count: 0
  name: Chess Com Context
  property_count: 7
  slug: chess-com-context
layout: provider
modified: '2026-09-15'
name: Chess.com
nav: Providers
network: true
overview: 'Chess.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Clubs API, Countries API, Games API, and 7 more. Tagged areas include Chess, Gaming, Online Games, Sports, and Community.


  The Chess.com catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Chess.com''s developer surface includes signup flow, developer portal, documentation, pricing, engineering blog, YouTube channel, support, and 48 more developer resources.'
plans:
- name: Chess.com Plans Pricing
  plan_count: 4
  slug: chess-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Chess.com Rate Limits
  slug: chess-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Chess.com — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: chess-com-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Chess.com API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 3
  slug: chess-com-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 51.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.23
  coverage:
    artifact_dirs: 39
    catalog_earned: 67.0
    catalog_earned_first_party: 12.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chess-com/chess-com-2026-06-20T174300.png
security:
- kind: domain-security
  name: Chess.com Domain Security
  slug: chess-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chess.com Vulnerability Disclosure
  slug: chess-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chess-com
tags:
- Chess
- Gaming
- Online Games
- Sports
- Community
- Education
website: https://www.chess.com/
---
