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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Splashsports Agentic Access
  operation_count: 21
  slug: splashsports-agentic-access
  summary_line: 21 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: Your fee settings, maximum trade and cash balance. Signed requests.
  name: Splashsports Account API
  slug: splashsports-account-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: 'Your transaction history: fills and settlement payouts. Signed requests.'
  name: Splashsports Activity API
  slug: splashsports-activity-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: 'Validate, quote and submit a combo: several picks that pay $1 a contract if every pick wins, priced by a quote you poll for. The outcome is read by polling your orders. See [Combos](/predictions/combo'
  name: Splashsports Combos API
  slug: splashsports-combos-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: The home feed.
  name: Splashsports Discover API
  slug: splashsports-discover-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: One game's markets, shaped for the game page.
  name: Splashsports Events API
  slug: splashsports-events-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: Market group listings and single groups.
  name: Splashsports Markets API
  slug: splashsports-markets-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: Place orders, cancel resting orders (Coming soon) and read your orders. Signed requests.
  name: Splashsports Orders API
  slug: splashsports-orders-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: Read your positions. Signed requests.
  name: Splashsports Positions API
  slug: splashsports-positions-api
- baseURL: https://api.splashsports.com/predictions-service/api
  baseurl_source: declared
  description: Leagues, their availability and their tabs.
  name: Splashsports Sub Categories API
  slug: splashsports-sub-categories-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/splashsports/agentic-access/splashsports-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/splashsports-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/splashsports/rate-limits/splashsports-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/splashsports-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/splashsports/rules/splashsports-rules.yml
  title: ''
  type: Spectral
  url: rules/splashsports-rules.yml
- group: design
  href: https://artifacts.apis.io/splashsports/json-ld/splashsports-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/splashsports-context.jsonld
- group: design
  href: https://artifacts.apis.io/splashsports/vocabulary/splashsports-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/splashsports-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/splashsports/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/splashsports/data-model/splashsports-data-model.yml
  title: ''
  type: DataModel
  url: data-model/splashsports-data-model.yml
- group: auth
  href: https://artifacts.apis.io/splashsports/authentication/splashsports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splashsports-authentication.yml
- group: design
  href: https://artifacts.apis.io/splashsports/errors/splashsports-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/splashsports-problem-types.yml
- group: design
  href: https://artifacts.apis.io/splashsports/conformance/splashsports-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splashsports-conformance.yml
- group: agent
  href: https://artifacts.apis.io/splashsports/llms/splashsports-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splashsports-llms.txt
- group: other
  href: https://artifacts.apis.io/splashsports/a2a/splashsports-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/splashsports-a2a.yml
- group: agent
  href: https://artifacts.apis.io/splashsports/well-known/splashsports-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splashsports-well-known.yml
- group: other
  href: https://artifacts.apis.io/splashsports/hosts/splashsports-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/splashsports-hosts.yml
- group: other
  href: https://artifacts.apis.io/splashsports/vendors/splashsports-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/splashsports-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.splashsports.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.splashsports.com/privacy?ref_anon_id=anonymous-user-45739cd6-f234-454b-99b6-03133387efae
- group: company
  title: ''
  type: Newsroom
  url: https://splashsports.com/press
- group: start
  title: ''
  type: Login
  url: https://app.splashsports.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://splashsports.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.splashsports.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.splashsports.com/introduction
- group: auth
  href: https://artifacts.apis.io/splashsports/security/splashsports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splashsports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://splashsports.com
created: '2026-12-22'
description: Splashsports operates a fantasy sports platform offering survivor contests, tiered games, and pick‑em challenges across major sports leagues. Users can join contests, track leaderboards, and earn rewards, while commissioners can create and manage custom games. The service provides a web app and mobile apps for iOS and Android, integrates with Discord for community engagement, and publishes detailed knowledge articles, blog posts, and legal information. Splashsports emphasizes responsible gaming and compliance with legal standards across jurisdictions.
image: https://cms-assets.splashsports.com/og_new_survive_sundays_6c1f0e6b84.png
json_schemas:
- name: AccountResponse
  property_count: 14
  slug: splashsports-account-response
- name: CancelOrderResponse
  property_count: 6
  slug: splashsports-cancel-order-response
- name: CancelOrdersRequest
  property_count: 3
  slug: splashsports-cancel-orders-request
- name: ComboQuoteRequest
  property_count: 5
  slug: splashsports-combo-quote-request
- name: ComboQuoteResponse
  property_count: 13
  slug: splashsports-combo-quote-response
- name: PlaceOrderRequest
  property_count: 8
  slug: splashsports-place-order-request
jsonld:
- class_count: 103
  name: Splashsports Context
  property_count: 293
  slug: splashsports-context
layout: provider
modified: '2026-12-22'
name: Splashsports
nav: Providers
network: true
overview: 'Splashsports publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Activity API, Combos API, and 6 more. Tagged areas include Company, Fantasy Sports, Gaming, Contests, and Community.


  The Splashsports catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Splashsports'' developer surface includes authentication, engineering blog, documentation, API reference, and 20 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 3
  name: Splashsports Rate Limits
  slug: splashsports-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Splashsports API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 8
  slug: splashsports-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Splashsports Authentication
  slug: splashsports-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Splashsports Domain Security
  slug: splashsports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: splashsports-combo-order
  slug: splashsports-combo-order
  url: https://artifacts.apis.io/splashsports/skills/splashsports-combo-order.md
- name: splashsports-place-and-retrieve-order
  slug: splashsports-place-and-retrieve-order
  url: https://artifacts.apis.io/splashsports/skills/splashsports-place-and-retrieve-order.md
slug: splashsports
tags:
- Company
- Fantasy Sports
- Gaming
- Contests
- Community
website: https://splashsports.com
---
