---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: realtimesportsapi-com Agentic Access
  operation_count: 100
  slug: realtimesportsapi-com-agentic-access
  summary_line: 100 operations · 12 acting
api_count: 1
apis:
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Athletes, search, game logs and availability history
  name: realtimesportsapi-com Athletes API
  slug: realtimesportsapi-com-athletes-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: 'Games: lists, live games, single game, box score, win probability, game rosters'
  name: realtimesportsapi-com Events API
  slug: realtimesportsapi-com-events-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Injury reports and normalized player availability
  name: realtimesportsapi-com Injuries & Availability API
  slug: realtimesportsapi-com-injuries-availability-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: League news and the news archive
  name: realtimesportsapi-com News API
  slug: realtimesportsapi-com-news-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Current betting lines and line history (single source book)
  name: realtimesportsapi-com Odds API
  slug: realtimesportsapi-com-odds-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Play-by-play and penalties
  name: realtimesportsapi-com Plays API
  slug: realtimesportsapi-com-plays-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Seasons, season types, groups, weeks, schedules and tournaments
  name: realtimesportsapi-com Seasons API
  slug: realtimesportsapi-com-seasons-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Sports and leagues
  name: realtimesportsapi-com Sports API
  slug: realtimesportsapi-com-sports-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Teams, rosters and depth charts
  name: realtimesportsapi-com Teams API
  slug: realtimesportsapi-com-teams-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Roster transactions
  name: realtimesportsapi-com Transactions API
  slug: realtimesportsapi-com-transactions-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Manage webhook subscriptions (paid plans). These management calls do not count toward your quota; deliveries do.
  name: realtimesportsapi-com Webhooks API
  slug: realtimesportsapi-com-webhooks-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Get a short-lived token for the WebSocket push stream
  name: realtimesportsapi-com WebSocket API
  slug: realtimesportsapi-com-websocket-api
artifact_total: 40
asyncapis:
- description: ''
  name: Realtimesportsapi Com Webhooks
  slug: realtimesportsapi-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/realtimesportsapi-com/agentic-access/realtimesportsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realtimesportsapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/realtimesportsapi-com/plans/realtimesportsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realtimesportsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/rules/realtimesportsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/realtimesportsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/json-ld/realtimesportsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realtimesportsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/vocabulary/realtimesportsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realtimesportsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/realtimesportsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/asyncapi/realtimesportsapi-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/realtimesportsapi-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/data-model/realtimesportsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realtimesportsapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/realtimesportsapi-com/changelog/realtimesportsapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/realtimesportsapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/errors/realtimesportsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realtimesportsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/conformance/realtimesportsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realtimesportsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realtimesportsapi-com/llms/realtimesportsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realtimesportsapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/hosts/realtimesportsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realtimesportsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/vendors/realtimesportsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realtimesportsapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/realtimesportsapi-com/packages/realtimesportsapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/realtimesportsapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/realtimesportsapi-com/packages/realtimesportsapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/realtimesportsapi-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.realtimesportsapi.com/apis/endpoints/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://www.realtimesportsapi.com/status
- group: company
  title: ''
  type: Newsroom
  url: https://www.realtimesportsapi.com/apis/endpoints/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.realtimesportsapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/realtimesportsapi-com/authentication/realtimesportsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realtimesportsapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/realtimesportsapi-com/security/realtimesportsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realtimesportsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.realtimesportsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.realtimesportsapi.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.realtimesportsapi.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.realtimesportsapi.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.realtimesportsapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.realtimesportsapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realtimesportsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realtimesportsapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/realtimesportsapi-com/terms/realtimesportsapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realtimesportsapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/privacy/realtimesportsapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realtimesportsapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/eligibility/realtimesportsapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realtimesportsapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/realtimesportsapi-com/ai-preferences/realtimesportsapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/realtimesportsapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/realtimesportsapi-com/data-license/realtimesportsapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/realtimesportsapi-com-data-license.yml
created: '2026-10-31'
description: Realtime Sports API provides live sports data across major leagues including NBA, NFL, MLB, NHL, and soccer. It offers REST endpoints, WebSocket streams, and webhooks delivering scores, play‑by‑play, odds, and betting intel in near‑real‑time. Developers can access a free tier with 1,000 calls per month, no credit card required, and upgrade to paid plans for higher limits and advanced features. The service targets betting apps, fantasy platforms, and live scoreboards, emphasizing reliability, low latency, and comprehensive coverage of 29 leagues.
finops:
- has_sources: true
  method: derived
  name: realtimesportsapi-com Finops
  primary_unit: seat
  service_category: ''
  slug: realtimesportsapi-com-finops
  template: false
image: https://www.realtimesportsapi.com/og-image.png
json_schemas:
- name: Athlete
  property_count: 12
  slug: realtimesportsapi-com-athlete
- name: AvailabilityState
  property_count: 18
  slug: realtimesportsapi-com-availability-state
- name: Event
  property_count: 15
  slug: realtimesportsapi-com-event
- name: GameRoster
  property_count: 2
  slug: realtimesportsapi-com-game-roster
- name: LeagueDetail
  property_count: 8
  slug: realtimesportsapi-com-league-detail
- name: League
  property_count: 7
  slug: realtimesportsapi-com-league
- name: NewsArticle
  property_count: 12
  slug: realtimesportsapi-com-news-article
- name: OddsHistoryEntry
  property_count: 3
  slug: realtimesportsapi-com-odds-history-entry
- name: Odds
  property_count: 5
  slug: realtimesportsapi-com-odds
- name: Play
  property_count: 21
  slug: realtimesportsapi-com-play
- name: RateLimit
  property_count: 3
  slug: realtimesportsapi-com-rate-limit
- name: Sport
  property_count: 4
  slug: realtimesportsapi-com-sport
- name: Team
  property_count: 18
  slug: realtimesportsapi-com-team
- name: Transactions
  property_count: 6
  slug: realtimesportsapi-com-transactions
- name: WebhookDelivery
  property_count: 9
  slug: realtimesportsapi-com-webhook-delivery
- name: WebhookEventType
  property_count: 0
  slug: realtimesportsapi-com-webhook-event-type
- name: WebhookInput
  property_count: 5
  slug: realtimesportsapi-com-webhook-input
- name: Webhook
  property_count: 11
  slug: realtimesportsapi-com-webhook
jsonld:
- class_count: 42
  name: Realtimesportsapi Com Context
  property_count: 170
  slug: realtimesportsapi-com-context
layout: provider
modified: '2026-10-31'
name: realtimesportsapi-com
nav: Providers
network: true
overview: 'realtimesportsapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Athletes API, Events API, Injuries & Availability API, and 9 more. Tagged areas include Company, Sports, Real-Time, and Betting.


  The realtimesportsapi-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  realtimesportsapi-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: realtimesportsapi-com Plans Pricing
  plan_count: 5
  slug: realtimesportsapi-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: realtimesportsapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: realtimesportsapi-com-rules
scopes:
- name: realtimesportsapi-com Scopes
  scope_count: 0
  slug: realtimesportsapi-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 51.8
    discoverability: 66.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/realtimesportsapi-com/realtimesportsapi-com-2026-11-03T142022.png
security:
- kind: authentication
  name: realtimesportsapi-com Authentication
  slug: realtimesportsapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: realtimesportsapi-com Domain Security
  slug: realtimesportsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: realtimesportsapi-com-create-and-test-webhook
  slug: realtimesportsapi-com-create-and-test-webhook
slug: realtimesportsapi-com
tags:
- Company
- Sports
- Real-Time
- Betting
website: https://www.realtimesportsapi.com/
---
