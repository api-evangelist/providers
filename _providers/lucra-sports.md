---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Lucra Sports — 1 operation(s) for health.
  name: Lucra Sports Health API
  phrasing_intents:
  - id: HealthController_check
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: lucra-sports-health-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: The Locations API from Lucra Sports — 1 operation(s) for locations.
  name: Lucra Sports Locations API
  phrasing_intents:
  - id: LocationsController_create_v1
    intent: Create a location
    question: How do I add a new location to my account?
  - id: LocationsController_findAll_v1
    intent: List locations
    question: Which of my locations are in a given state or city?
  phrasing_ops: 2
  slug: lucra-sports-locations-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: The Recreational Games API from Lucra Sports — 5 operation(s) for recreational games.
  name: Lucra Sports Recreational Games API
  phrasing_intents:
  - id: RecreationalGamesController_getRecreationalGame
    intent: Get a recreational game
    question: How do I see the details of a recreational game?
  - id: RecreationalGamesController_cancelRecreationalGame
    intent: Cancel a recreational game and refund participants
    question: Can I cancel a recreational game and get everyone their entry fee back?
  - id: RecreationalGamesController_ingestScores
    intent: Submit scores for recreational games
    question: How do I submit scores for a recreational game?
  - id: RecreationalGamesController_completeRecreationalGame
    intent: Declare the outcome of a recreational game
    question: How do I mark a recreational game as tied or declare a winner?
  - id: RecreationalGamesController_getRecreationalGameUsers
    intent: List participants in a recreational game
    question: Who are the participants in a recreational game?
  phrasing_ops: 5
  slug: lucra-sports-recreational-games-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: The States API from Lucra Sports — 1 operation(s) for states.
  name: Lucra Sports States API
  phrasing_intents:
  - id: StatesController_findAll_v1
    intent: List states with allowed play types
    question: Which play types are allowed in each state?
  phrasing_ops: 1
  slug: lucra-sports-states-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: The TenantTagGroups API from Lucra Sports — 4 operation(s) for tenanttaggroups.
  name: Lucra Sports Tenant Tag Groups API
  phrasing_intents:
  - id: TenantTagsApiController_createTagGroup
    intent: Create a tenant tag group
    question: How do I add a new filter group like Skill Level?
  - id: TenantTagsApiController_getTagGroups
    intent: List tenant tag groups and their tags
    question: What tag groups and tags are configured for my tenant?
  - id: TenantTagsApiController_updateTagGroup
    intent: Rename a tag group or change its selection type
    question: Can I rename an existing tag group?
  - id: TenantTagsApiController_deleteTagGroup
    intent: Delete a tag group and its tags
    question: How do I remove a tag group and all its tags?
  - id: TenantTagsApiController_addTag
    intent: Add a tag to a tag group
    question: How do I add a new tag like Pro to a group?
  - id: TenantTagsApiController_removeTag
    intent: Remove a tag from a tag group
    question: How do I take a tag out of a group?
  phrasing_ops: 6
  slug: lucra-sports-tenanttaggroups-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: 'Modular tournament management endpoints. Unlike the legacy API which returns everything in a single call, the v2 API separates concerns into dedicated resources: | Resource | Path | Purpose | |-------'
  name: Lucra Sports Tournaments API
  phrasing_intents:
  - id: TournamentsApiController_createTournament
    intent: Create a pool tournament
    question: How do I create a cash tournament with a fixed buy-in?
  - id: TournamentsApiController_getTournaments
    intent: List tournaments
    question: Which tournaments are running for a particular game?
  - id: TournamentsApiController_updateMatchingTournament
    intent: Update a tournament by metadata
    question: Can I change the buy-in on a tournament without knowing its ID?
  - id: TournamentsApiController_completeMatchingTournament
    intent: Complete a tournament by metadata
    question: Can I finalize a tournament using only its matchup metadata?
  - id: TournamentsApiController_updateTournament
    intent: Update a tournament's properties
    question: Can I change the start date of a tournament after it's created?
  - id: TournamentsApiController_getTournament
    intent: Get a tournament's details
    question: What are the current participant count and entry fee of a tournament?
  - id: TournamentsApiController_cancelTournament
    intent: Cancel a tournament and refund participants
    question: How do I cancel a tournament and get everyone's entry fees back?
  - id: TournamentsApiController_completeTournament
    intent: Complete a tournament and distribute payouts
    question: How do I finalize a tournament and pay out the winners?
  phrasing_ops: 14
  slug: lucra-sports-tournaments-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: 'Drop-in replacement endpoints for the original tournament API operations. Request/response shapes are identical. --- ## Tournament Types ### CASH_FIXED The total prize pool is defined upfront and has '
  name: Lucra Sports Tournaments (Legacy) API
  phrasing_intents:
  - id: TournamentsLegacyController_createTournament
    intent: Create a pool tournament
    question: How do I create a new pool tournament with a buy-in and prize structure?
  - id: TournamentsLegacyController_ingestScores
    intent: Submit a player's score to a tournament
    question: How do I record a player's score in a pool tournament?
  - id: TournamentsLegacyController_getActiveTournaments
    intent: List active pool tournaments
    question: Which pool tournaments are currently active?
  - id: TournamentsLegacyController_getTournament
    intent: Get a pool tournament's details
    question: What are the participants and standings in a pool tournament?
  - id: TournamentsLegacyController_updateTournament
    intent: Update a pool tournament's properties
    question: Can I change a pool tournament's title or description before it starts?
  - id: TournamentsLegacyController_updateUserScores
    intent: Update participant scores during a tournament
    question: How do I submit a player's score during a pool tournament?
  - id: TournamentsLegacyController_cancel
    intent: Cancel a pool tournament and refund players
    question: How do I cancel a pool tournament and get refunds for participants?
  - id: TournamentsLegacyController_complete
    intent: Complete a pool tournament and distribute payouts
    question: How do I finalize a pool tournament and pay out the winners?
  phrasing_ops: 8
  slug: lucra-sports-tournaments-legacy-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: The User Score API from Lucra Sports — 1 operation(s) for user score.
  name: Lucra Sports User Score API
  phrasing_intents:
  - id: ScoreIngestionController_ingestScores
    intent: Submit user scores for a game
    question: How do I submit scores for a recreational game?
  phrasing_ops: 1
  slug: lucra-sports-user-score-api
- baseURL: https://forge.lucrasports.com
  baseurl_source: declared
  description: 'Manage webhook configurations to receive real-time event notifications via HTTP POST requests. --- ## Available Event Types | Event | Description | |-------|-------------| | `UserSignedUp` | New user '
  name: Lucra Sports Webhooks API
  phrasing_intents:
  - id: WebhooksController_createWebhook
    intent: Create a webhook configuration
    question: How do I start receiving webhooks for events like C2C withdrawals?
  - id: WebhooksController_listWebhooks
    intent: List webhook configurations
    question: Which webhook configurations are set up for my tenant?
  - id: WebhooksController_updateWebhook
    intent: Update a webhook configuration
    question: Can I change the URL a webhook posts to?
  - id: WebhooksController_deleteWebhook
    intent: Delete a webhook configuration
    question: How do I permanently remove a webhook configuration?
  phrasing_ops: 4
  slug: lucra-sports-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Lucra Sports Webhooks
  slug: lucra-sports-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lucra-sports/capabilities/lucra-sports-capability-edges.yml
  title: Lucra Sports Business Capability Map
  type: CapabilityMap
  url: capabilities/lucra-sports-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lucra-sports/overlays/lucra-sports-forge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lucra-sports-forge-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.playlucra.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lucrasports.com/lucra-sdk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lucrasports.com/lucra-sdk/readme
- group: docs
  title: ''
  type: APIReference
  url: https://forge.lucrasports.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lucrasports.com/lucra-sdk/games-you-play-gyp/gyp-sdks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lucra-Sports
- group: operate
  title: ''
  type: Support
  url: https://www.playlucra.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.playlucra.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.playlucra.com/newsroom
- group: start
  title: ''
  type: SignUp
  url: https://www.playlucra.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.playlucra.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.playlucra.com/legal/privacy-policy
- group: other
  title: ''
  type: ResponsibleGaming
  url: https://www.playlucra.com/legal/responsible-gaming
- group: other
  title: ''
  type: CaseStudies
  url: https://www.playlucra.com/case-studies
- group: commercial
  href: https://artifacts.apis.io/lucra-sports/plans/lucra-sports-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucra-sports-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lucra-sports/rate-limits/lucra-sports-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lucra-sports-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/lucra-sports/packages/lucra-sports-packages.yml
  title: ''
  type: Packages
  url: packages/lucra-sports-packages.yml
- group: build
  href: https://artifacts.apis.io/lucra-sports/packages/lucra-sports-packages.yml
  title: ''
  type: SDKs
  url: packages/lucra-sports-packages.yml
- group: agent
  href: https://artifacts.apis.io/lucra-sports/llms/lucra-sports-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucra-sports-llms.txt
- group: agent
  href: https://artifacts.apis.io/lucra-sports/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lucra-sports/mcp/lucra-sports-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lucra-sports-mcp.yml
- group: build
  href: https://artifacts.apis.io/lucra-sports/mcp/lucra-sports-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lucra-sports-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/conventions/lucra-sports-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lucra-sports-conventions.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/conformance/lucra-sports-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucra-sports-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lucra-sports/conformance/lucra-sports-conformance.yml
  title: ''
  type: Compliance
  url: conformance/lucra-sports-conformance.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/lifecycle/lucra-sports-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lucra-sports-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lucra-sports/changelog/lucra-sports-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lucra-sports-changelog.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/components/lucra-sports-components.yml
  title: ''
  type: Components
  url: components/lucra-sports-components.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/data-model/lucra-sports-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lucra-sports-data-model.yml
- group: start
  href: https://artifacts.apis.io/lucra-sports/sandbox/lucra-sports-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lucra-sports-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/errors/lucra-sports-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lucra-sports-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lucra-sports/asyncapi/lucra-sports-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lucra-sports-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/lucra-sports/authentication/lucra-sports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucra-sports-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lucra-sports/security/lucra-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucra-sports-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lucra-sports/terms/lucra-sports-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lucra-sports-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lucra-sports/privacy/lucra-sports-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lucra-sports-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lucra-sports/eligibility/lucra-sports-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lucra-sports-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lucra-sports/ai-preferences/lucra-sports-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lucra-sports-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lucra-sports/data-license/lucra-sports-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lucra-sports-data-license.yml
created: '2026-08-25'
description: 'Lucra (Lucra Sports, Inc.) is a competitive-loyalty and gamification platform that embeds real-money, free-to-play and peer-to-peer contests into third-party consumer apps and websites through a white-label SDK. Partners integrate Games You Play (head-to-head recreational matchups), Sports You Watch (prediction contests), Tournaments, Mini Games and Achievements without building the regulated infrastructure themselves: Lucra acts as merchant of record and operates the KYC, geolocation, age verification, payments, fraud monitoring, prize settlement and responsible-gaming controls behind the experience. The developer surface is a tenant-scoped server-to-server REST API (the Forge gateway) plus iOS, Android, React Native and JavaScript client SDKs, a signed webhook event stream, and a sandbox environment.'
finops:
- has_sources: true
  method: derived
  name: Lucra Sports Finops
  primary_unit: ''
  service_category: ''
  slug: lucra-sports-finops
  template: true
image: https://framerusercontent.com/images/ig8OHgXmBzrkMRo5krWVBCgcrhI.png
layout: provider
modified: '2026-08-25'
name: Lucra Sports
nav: Providers
network: true
overview: 'Lucra Sports publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Health API, Locations API, Recreational Games API, and 6 more. Tagged areas include Gaming, Sports, Gamification, Loyalty, and Tournaments.


  The Lucra Sports catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lucra Sports'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 34 more developer resources.'
plans:
- name: Lucra Sports Plans Pricing
  plan_count: 0
  slug: lucra-sports-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Lucra Sports Rate Limits
  slug: lucra-sports-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Lucra Sports API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 6
    warn: 7
  slug: lucra-sports-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.24
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 55.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lucra-sports/lucra-sports-2026-09-02T150330.png
security:
- kind: authentication
  name: Lucra Sports Authentication
  slug: lucra-sports-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Lucra Sports Domain Security
  slug: lucra-sports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: lucra-android-errors
  slug: lucra-sports-lucra-android-errors
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-android-errors.md
- name: lucra-android-events
  slug: lucra-sports-lucra-android-events
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-android-events.md
- name: lucra-android-minigames
  slug: lucra-sports-lucra-android-minigames
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-android-minigames.md
- name: lucra-android-provisioning
  slug: lucra-sports-lucra-android-provisioning
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-android-provisioning.md
- name: lucra-android-start
  slug: lucra-sports-lucra-android-start
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-android-start.md
- name: lucra-react-native-expo
  slug: lucra-sports-lucra-react-native-expo
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-react-native-expo.md
- name: lucra-react-native-minigames
  slug: lucra-sports-lucra-react-native-minigames
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-react-native-minigames.md
- name: lucra-react-native-start
  slug: lucra-sports-lucra-react-native-start
  url: https://artifacts.apis.io/lucra-sports/skills/lucra-sports-lucra-react-native-start.md
slug: lucra-sports
tags:
- Gaming
- Sports
- Gamification
- Loyalty
- Tournaments
- Contests
- Payments
- Wagering
- Embedded Finance
- SDK
- Webhook
- Compliance
website: https://www.playlucra.com/
---
