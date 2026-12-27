---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    agentic_access: derived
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: BetGenius Agentic Access
  operation_count: 13
  slug: betgenius-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 3
apis:
- baseURL: https://dataservices.betgenius.com/BookingSystem
  baseurl_source: declared
  description: The BookingV1 API from BetGenius — 3 operation(s) for bookingv1.
  name: BetGenius Booking V1 API
  slug: betgenius-bookingv1-api
- baseURL: https://dataservices.betgenius.com/BookingSystem
  baseurl_source: declared
  description: The BookingV2 API from BetGenius — 3 operation(s) for bookingv2.
  name: BetGenius Booking V2 API
  slug: betgenius-bookingv2-api
- baseURL: https://api.geniussports.com/Video-v3/PRODPRM
  baseurl_source: contract
  description: The fixtures API
  name: BetGenius Fixtures API
  slug: betgenius-fixtures-api
- baseURL: https://api.geniussports.com/Video-v3/PRODPRM
  baseurl_source: contract
  description: The regions API
  name: BetGenius Regions API
  slug: betgenius-regions-api
artifact_total: 16
asyncapis:
- description: ''
  name: Betgenius Event Surface
  slug: betgenius-event-surface
common:
- group: other
  href: https://artifacts.apis.io/betgenius/capabilities/betgenius-capability-edges.yml
  title: BetGenius Business Capability Map
  type: CapabilityMap
  url: capabilities/betgenius-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/betgenius/overlays/betgenius-booking-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/betgenius-booking-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/betgenius/skills/betgenius-book-fixtures.md
  title: ''
  type: AgentSkill
  url: skills/betgenius-book-fixtures.md
- group: other
  href: https://artifacts.apis.io/betgenius/overlays/betgenius-booking-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/betgenius-booking-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/betgenius/overlays/betgenius-video-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/betgenius-video-v3-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/betgenius/skills/betgenius-stream-live-fixture.md
  title: ''
  type: AgentSkill
  url: skills/betgenius-stream-live-fixture.md
- group: agent
  href: https://artifacts.apis.io/betgenius/agentic-access/betgenius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/betgenius-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/betgenius/authentication/betgenius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betgenius-authentication.yml
- group: auth
  href: https://artifacts.apis.io/betgenius/security/betgenius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betgenius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geniussports.com/bet/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.geniussports.com
- group: other
  title: ''
  type: Sportsbooks
  url: https://www.geniussports.com/sportsbooks/
- group: other
  title: ''
  type: DataOddsAPIs
  url: https://www.geniussports.com/bet/odds-feeds-api/
- group: other
  title: ''
  type: GeniusTradingServices
  url: https://www.geniussports.com/bet/genius-trading-services/
- group: other
  title: ''
  type: BetVision
  url: https://www.geniussports.com/bet/bet-vision/
- group: other
  title: ''
  type: FANHub
  url: https://www.geniussports.com/engage/fanhub/
- group: other
  title: ''
  type: MediaBuying
  url: https://www.geniussports.com/engage/fanhub/media-buying/
- group: other
  title: ''
  type: DeveloperCentre
  url: https://developer.geniussports.com/
- group: docs
  title: ''
  type: IntegrationDocs
  url: https://geniussports.atlassian.net/wiki/spaces/BID
- group: docs
  title: ''
  type: BetstreamIntegrationGuide
  url: https://dap-docs.betstream.betgenius.com/
- group: docs
  title: ''
  type: BookingSystemSwagger
  url: https://dataservices.betgenius.com/BookingSystem/swagger/ui/index
- group: company
  title: ''
  type: Investors
  url: https://investors.geniussports.com
- group: company
  title: ''
  type: News
  url: https://news.geniussports.com
- group: operate
  title: ''
  type: ContactSales
  url: https://www.geniussports.com/contact-sales/sportsbook-contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/genius-sports/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/GeniusSports
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.geniussports.com/
- group: docs
  title: ''
  type: Documentation
  url: https://geniussports.atlassian.net/wiki/spaces/BID
- group: docs
  title: ''
  type: APIReference
  url: https://dataservices.betgenius.com/BookingSystem/swagger/ui/index
- group: start
  title: ''
  type: GettingStarted
  url: https://dap-docs.betstream.betgenius.com/
- group: operate
  title: ''
  type: Support
  url: https://geniussports.atlassian.net/wiki/spaces/BID/pages/6097764412/Support+User+Guides+and+Info
- group: company
  title: ''
  type: Blog
  url: https://www.geniussports.com/content-hub/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genius-sports
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geniussports.com/policies/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.geniussports.com
- group: design
  href: https://artifacts.apis.io/betgenius/lifecycle/betgenius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/betgenius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/betgenius/conventions/betgenius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/betgenius-conventions.yml
- group: design
  href: https://artifacts.apis.io/betgenius/errors/betgenius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/betgenius-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/betgenius/rate-limits/betgenius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betgenius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betgenius/plans/betgenius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betgenius-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/betgenius/scopes/betgenius-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/betgenius-scopes.yml
- group: start
  href: https://artifacts.apis.io/betgenius/sandbox/betgenius-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/betgenius-sandbox.yml
- group: design
  href: https://artifacts.apis.io/betgenius/conformance/betgenius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/betgenius-conformance.yml
- group: design
  href: https://artifacts.apis.io/betgenius/data-model/betgenius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/betgenius-data-model.yml
- group: design
  href: https://artifacts.apis.io/betgenius/components/betgenius-components.yml
  title: ''
  type: Components
  url: components/betgenius-components.yml
- group: build
  href: https://artifacts.apis.io/betgenius/packages/betgenius-packages.yml
  title: ''
  type: Packages
  url: packages/betgenius-packages.yml
- group: design
  href: https://artifacts.apis.io/betgenius/asyncapi/betgenius-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/betgenius-event-surface.yml
- group: agent
  href: https://artifacts.apis.io/betgenius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/betgenius/llms/betgenius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betgenius-llms.txt
- group: other
  href: https://artifacts.apis.io/betgenius/privacy/betgenius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betgenius-privacy-policy.yml
created: '2026-05-25'
description: BetGenius is the sportsbook-operator brand of Genius Sports, a London- and New York-listed sports data, technology, and commercial-services group. Founded in 2000 and operating as a Genius Sports business unit since the 2015 corporate consolidation, BetGenius provides licensed sportsbooks with an end-to-end B2B platform spanning official data and odds feeds, fully managed trading and risk management (Genius Trading Services), low-latency live video and interactive in-play streaming (BetVision and Genius Live Player), BetBuilder same-game-parlay pricing, ScoreCentre widgets, acquisition and retention marketing (FANHub, media buying, dynamic creative optimisation), and back-office sportsbook platform services (used by operators such as OPAP, 888, Betway, and Hard Rock Bet). Genius Sports sources official data from 400+ league partners — including the NFL, English Premier League, Serie A, EuroLeague, and PGA Tour — and serves 300+ licensed sportsbooks across regulated markets worldwide.
  BetGenius itself does not expose a self-service developer portal; its APIs (Booking API, Fixtures API v2, Matching API v2, Warehouse REST/Streaming/Publish APIs, LiveStats In-Arena and Licensing APIs, BetVision and Live Player integration SDKs) are documented at developer.geniussports.com and delivered to contracted operators via UAT and production environments using API-key authentication.
finops:
- has_sources: true
  method: derived
  name: BetGenius Finops
  primary_unit: ''
  service_category: ''
  slug: betgenius-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betgenius.png
layout: provider
modified: '2026-08-13'
name: BetGenius
nav: Providers
network: true
overview: 'BetGenius publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Booking V1 API, Booking V2 API, Fixtures API, and 1 more. Tagged areas include Sportsbook, Sports Betting, Sports Data, Odds Feeds, and Trading Services.


  The BetGenius catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BetGenius'' developer surface includes authentication, product news, documentation, API reference, getting-started guide, support, engineering blog, and 43 more developer resources.'
plans:
- name: BetGenius Plans Pricing
  plan_count: 0
  slug: betgenius-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: BetGenius Rate Limits
  slug: betgenius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: BetGenius API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: betgenius-rules
scopes:
- name: BetGenius Scopes
  scope_count: 10
  slug: betgenius-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.8
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 51.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/betgenius/betgenius-2026-06-20T173202.png
security:
- kind: authentication
  name: BetGenius Authentication
  slug: betgenius-authentication
  summary_line: http/apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: BetGenius Domain Security
  slug: betgenius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Drive the BetVision in-play watchlist and betslip
  slug: betgenius-betvision-watchlist
  url: https://artifacts.apis.io/betgenius/skills/betgenius-betvision-watchlist.md
- name: Book and un-book BetGenius fixtures
  slug: betgenius-book-fixtures
  url: https://artifacts.apis.io/betgenius/skills/betgenius-book-fixtures.md
- name: Stream a live BetGenius fixture to a bettor
  slug: betgenius-stream-live-fixture
  url: https://artifacts.apis.io/betgenius/skills/betgenius-stream-live-fixture.md
slug: betgenius
tags:
- Sportsbook
- Sports Betting
- Sports Data
- Odds Feeds
- Trading Services
- Risk Management
- Live Streaming
- In-Play Betting
- Bet Builder
- Player Engagement
- Marketing Technology
- Gambling
website: https://www.geniussports.com/bet/
---
