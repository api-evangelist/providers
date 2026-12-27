---
access_model:
  confidence: high
  gated: none
  gated_source:
  - provider-correction
  label: Paid (14-day free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - https://oddsrelay.io/pricing
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OddsRelay Agentic Access
  operation_count: 14
  slug: oddsrelay-agentic-access
  summary_line: 14 operations
api_count: 3
apis:
- baseURL: https://api.oddsrelay.io
  baseurl_source: declared
  description: Matched boards, raw, one event.
  name: OddsRelay Odds API
  phrasing_intents:
  - id: getMatchedBoard
    intent: Get a matched board of prices
    question: How do I get bookmaker and exchange prices matched together for a sport?
  - id: getRawBoard
    intent: Get every venue's prices per event
    question: How do I get raw prices from every bookmaker and exchange for an event?
  - id: getRawEvent
    intent: Get one event's raw prices
    question: How do I get raw prices for a single event from the raw board?
  phrasing_ops: 3
  slug: oddsrelay-odds-api
- baseURL: https://api.oddsrelay.io
  baseurl_source: declared
  conformant_ops: 2
  description: Coverage, status, health, liveness and this document.
  name: OddsRelay Service API
  phrasing_intents:
  - id: getCoverage
    intent: Check which sports and venues are covered
    question: Which sports and venues does OddsRelay cover in a region?
  - id: getStatus
    intent: Check product status per region
    question: Is the odds service up and serving boards in a region?
  - id: getHealth
    intent: Check board freshness and event counts
    question: How fresh are the odds boards?
  - id: getOpenApi
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the service?
  - id: getLiveness
    intent: Check the service is up
    question: Is the service up and responding?
  phrasing_ops: 5
  slug: oddsrelay-service-api
- baseURL: https://api.oddsrelay.io
  baseurl_source: declared
  description: Usage and prices. Free.
  name: OddsRelay Account API
  phrasing_intents:
  - id: getUsage
    intent: Check my plan, balance and flood cap
    question: What plan is my key on and how much of my flood cap is left?
  - id: getPricing
    intent: Get the price table for every call
    question: How much does each byte of data cost across the API?
  phrasing_ops: 2
  slug: oddsrelay-account-api
- baseURL: https://api.oddsrelay.io
  baseurl_source: declared
  description: Sports, events, venues, regions. Free.
  name: OddsRelay Discovery API
  phrasing_intents:
  - id: listSports
    intent: List sports and competitions
    question: Which sports and competitions are on the matched boards?
  - id: listEvents
    intent: List events in a sport
    question: What events are on the matched boards for a sport?
  - id: listBookmakers
    intent: List bookmakers and exchanges
    question: Which bookmakers and exchanges does the API serve?
  - id: listRegions
    intent: List regions covered by my key
    question: Which regions does my key cover?
  phrasing_ops: 4
  slug: oddsrelay-discovery-api
- baseURL: https://api.oddsrelay.io
  baseurl_source: declared
  description: 'Historical odds, bookmakers and exchanges (`bookmakersOnly=true`: bookmakers alone): the board as of any instant since 2026-10-17 (nothing before 2026-10-15 is ever served), event histories, closing l'
  name: OddsRelay Historical API
  slug: oddsrelay-historical-api
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/oddsrelay/finops/oddsrelay-finops.yml
  title: ''
  type: FinOps
  url: finops/oddsrelay-finops.yml
- group: other
  href: https://artifacts.apis.io/oddsrelay/overlays/oddsrelay-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oddsrelay-account-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/oddsrelay/integrations/oddsrelay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oddsrelay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oddsrelay/capabilities/oddsrelay-capability-edges.yml
  title: OddsRelay Business Capability Map
  type: CapabilityMap
  url: capabilities/oddsrelay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oddsrelay/agentic-access/oddsrelay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oddsrelay-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oddsrelay/rate-limits/oddsrelay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oddsrelay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oddsrelay/plans/oddsrelay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oddsrelay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/rules/oddsrelay-rules.yml
  title: ''
  type: Spectral
  url: rules/oddsrelay-rules.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/json-ld/oddsrelay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oddsrelay-context.jsonld
- group: design
  href: https://artifacts.apis.io/oddsrelay/vocabulary/oddsrelay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oddsrelay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oddsrelay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/data-model/oddsrelay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oddsrelay-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oddsrelay/changelog/oddsrelay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oddsrelay-changelog.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/conventions/oddsrelay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oddsrelay-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oddsrelay/security/oddsrelay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oddsrelay-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/lifecycle/oddsrelay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oddsrelay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/errors/oddsrelay-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/oddsrelay-error-codes.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/errors/oddsrelay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oddsrelay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oddsrelay/conformance/oddsrelay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oddsrelay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oddsrelay/llms/oddsrelay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddsrelay-llms.txt
- group: auth
  href: https://artifacts.apis.io/oddsrelay/well-known/oddsrelay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oddsrelay-security.txt
- group: agent
  href: https://artifacts.apis.io/oddsrelay/well-known/oddsrelay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oddsrelay-well-known.yml
- group: other
  href: https://artifacts.apis.io/oddsrelay/hosts/oddsrelay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oddsrelay-hosts.yml
- group: other
  href: https://artifacts.apis.io/oddsrelay/vendors/oddsrelay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oddsrelay-vendors.yml
- group: build
  href: https://artifacts.apis.io/oddsrelay/packages/oddsrelay-packages.yml
  title: ''
  type: SDKs
  url: packages/oddsrelay-packages.yml
- group: build
  href: https://artifacts.apis.io/oddsrelay/packages/oddsrelay-packages.yml
  title: ''
  type: Packages
  url: packages/oddsrelay-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://oddsrelay.io/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.oddsrelay.io
- group: auth
  href: https://artifacts.apis.io/oddsrelay/authentication/oddsrelay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddsrelay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oddsrelay/security/oddsrelay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oddsrelay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oddsrelay/security/oddsrelay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddsrelay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oddsrelay.io
- group: docs
  title: ''
  type: Documentation
  url: https://oddsrelay.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://oddsrelay.io/docs/reference
- group: company
  title: ''
  type: Blog
  url: https://oddsrelay.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://oddsrelay.io/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://oddsrelay.io/docs/guides/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.oddsrelay.io/login
- group: build
  title: ''
  type: Postman
  url: https://oddsrelay.io/docs/oddsrelay.postman_collection.json
- group: commercial
  title: ''
  type: Pricing
  url: https://oddsrelay.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oddsrelay.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.oddsrelay.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oddsrelay.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oddsrelay
- group: commercial
  href: https://artifacts.apis.io/oddsrelay/terms/oddsrelay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oddsrelay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oddsrelay/privacy/oddsrelay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oddsrelay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oddsrelay/eligibility/oddsrelay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oddsrelay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oddsrelay/ai-preferences/oddsrelay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oddsrelay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oddsrelay/data-license/oddsrelay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oddsrelay-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oddsrelay/oddsrelay-mcp
created: '2026-10-09'
description: 'OddsRelay is an odds data API for developers and businesses: 250+ bookmakers live in the UK & Ireland and 20 more regions, plus the Betfair Exchange, Smarkets and Matchbook exchanges (BETDAQ, which closed on 2026-10-21, is no longer covered). Raw odds, history, in-play and event state are served in every region, and the matched products (exchange lay prices matched to bookmaker backs) in the UK & Ireland; one API key reads every region. Events can be read as live state and as a change feed, and a historical odds group serves the board at any instant, per-event price changes, closing lines and bulk day files. Access starts with a 14-day free trial (no card), then Starter or Pro for personal use, or an Enterprise contract for running a business. OddsRelay is a data supplier, not a betting operator.'
finops:
- has_sources: true
  method: derived
  name: OddsRelay Finops
  primary_unit: subscription
  service_category: ''
  slug: oddsrelay-finops
  template: false
image: https://oddsrelay.io/og.png
json_schemas:
- name: CoverageKeyed
  property_count: 3
  slug: oddsrelay-coverage-keyed
- name: CoverageSummary
  property_count: 4
  slug: oddsrelay-coverage-summary
- name: MatchedEvent
  property_count: 9
  slug: oddsrelay-matched-event
- name: RawEvent
  property_count: 8
  slug: oddsrelay-raw-event
- name: Regions
  property_count: 3
  slug: oddsrelay-regions
- name: Usage
  property_count: 9
  slug: oddsrelay-usage
jsonld:
- class_count: 22
  name: Oddsrelay Context
  property_count: 62
  slug: oddsrelay-context
layout: provider
modified: '2026-12-05'
name: OddsRelay
nav: Providers
network: true
overview: 'OddsRelay publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Odds API, Service API, Account API, and 2 more. Tagged areas include Company, Sports Betting, Odds, Sports Data, and Matched Betting.


  The OddsRelay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OddsRelay''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, getting-started guide, pricing, and 43 more developer resources.'
plans:
- name: OddsRelay Plans Pricing
  plan_count: 4
  slug: oddsrelay-plans-pricing
- name: OddsRelay Price Estimates
  plan_count: 0
  slug: oddsrelay-price-estimates
random_paper: 7
rate_limits:
- limit_count: 3
  name: OddsRelay Rate Limits
  slug: oddsrelay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OddsRelay API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 4
  slug: oddsrelay-rules
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 68.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.01
  coverage:
    artifact_dirs: 42
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 59.9
    discoverability: 89.3
    operational_transparency: 71.4
  previous_composite: 71.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 40.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/oddsrelay/oddsrelay-2026-10-11T111808.png
security:
- kind: authentication
  name: OddsRelay Authentication
  slug: oddsrelay-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OddsRelay Domain Security
  slug: oddsrelay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OddsRelay Vulnerability Disclosure
  slug: oddsrelay-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: oddsrelay-matched-odds
  slug: oddsrelay-matched-odds
  url: https://artifacts.apis.io/oddsrelay/skills/oddsrelay-matched-odds.md
- name: oddsrelay-raw-odds
  slug: oddsrelay-raw-odds
  url: https://artifacts.apis.io/oddsrelay/skills/oddsrelay-raw-odds.md
slug: oddsrelay
tags:
- Company
- Sports Betting
- Odds
- Sports Data
- Matched Betting
- Data Feed
website: https://oddsrelay.io
---
