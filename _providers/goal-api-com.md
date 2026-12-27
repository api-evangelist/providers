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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GOAL API Agentic Access
  operation_count: 71
  slug: goal-api-com-agentic-access
  summary_line: 71 operations
api_count: 1
apis:
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Coaches and their teams
  name: GOAL API Coaches API
  slug: goal-api-com-coaches-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Countries and their competitions
  name: GOAL API Countries API
  slug: goal-api-com-countries-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Matches, events, lineups, statistics and odds
  name: GOAL API Fixtures API
  slug: goal-api-com-fixtures-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Previous meetings between two teams
  name: GOAL API Head to head API
  slug: goal-api-com-head-to-head-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Competitions, their teams, tables and fixtures
  name: GOAL API Leagues API
  slug: goal-api-com-leagues-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Football news articles, newest first
  name: GOAL API News API
  slug: goal-api-com-news-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Bookmaker odds. Requires a paid plan.
  name: GOAL API Odds API
  slug: goal-api-com-odds-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Player profiles and season statistics
  name: GOAL API Players API
  slug: goal-api-com-players-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Match outcome probabilities. Requires a paid plan.
  name: GOAL API Predictions API
  slug: goal-api-com-predictions-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Completed matches
  name: GOAL API Results API
  slug: goal-api-com-results-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: League tables, including home, away and form splits
  name: GOAL API Standings API
  slug: goal-api-com-standings-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Clubs, squads, fixtures and form
  name: GOAL API Teams API
  slug: goal-api-com-teams-api
- baseURL: https://api.goal-api.com/v1
  baseurl_source: declared
  description: Match highlights
  name: GOAL API Videos API
  slug: goal-api-com-videos-api
artifact_total: 27
asyncapis:
- description: ''
  name: Goal Api Com Webhooks
  slug: goal-api-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/goal-api-com/agentic-access/goal-api-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goal-api-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/goal-api-com/rules/goal-api-com-rules.yml
  title: ''
  type: Spectral
  url: rules/goal-api-com-rules.yml
- group: design
  href: https://artifacts.apis.io/goal-api-com/json-ld/goal-api-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goal-api-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/goal-api-com/vocabulary/goal-api-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goal-api-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/goal-api-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goal-api-com/asyncapi/goal-api-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goal-api-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/goal-api-com/data-model/goal-api-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goal-api-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/goal-api-com/errors/goal-api-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goal-api-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goal-api-com/conformance/goal-api-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goal-api-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/goal-api-com/llms/goal-api-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goal-api-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/goal-api-com/well-known/goal-api-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goal-api-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goal-api-com/hosts/goal-api-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goal-api-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goal-api-com/vendors/goal-api-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/goal-api-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://goal-api.com/blog/tag/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goal-api.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goal-api.com/
- group: auth
  title: ''
  type: Security
  url: https://goal-api.com/security
- group: build
  title: ''
  type: SDKs
  url: https://goal-api.com/blog/tag/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goal-api.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://goal-api.com/pricing
- group: start
  title: ''
  type: Login
  url: https://goal-api.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goal-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://goal-api.com/blog/tag/developers
- group: company
  title: ''
  type: Blog
  url: https://goal-api.com/blog
- group: auth
  href: https://artifacts.apis.io/goal-api-com/authentication/goal-api-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goal-api-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goal-api-com/security/goal-api-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goal-api-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goal-api-com/security/goal-api-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goal-api-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goal-api.com
- group: docs
  title: ''
  type: Documentation
  url: https://goal-api.com/documentation
created: '2026-12-21'
description: GOAL API provides real-time football data including live scores, fixtures, lineups, standings, statistics and odds across more than 1,000 leagues. It offers REST endpoints and WebSocket streaming, with a free tier and paid plans for higher usage. The service is operated by Devuslab LLC and aims to serve developers building sports applications.
image: https://goal-api.com/opengraph-image?7f74fbc2cd7bc1a9
json_schemas:
- name: Fixture
  property_count: 38
  slug: goal-api-com-fixture
- name: NewsArticle
  property_count: 15
  slug: goal-api-com-news-article
- name: Odd
  property_count: 15
  slug: goal-api-com-odd
- name: Prediction
  property_count: 14
  slug: goal-api-com-prediction
- name: ResultsStats
  property_count: 22
  slug: goal-api-com-results-stats
- name: Standing
  property_count: 31
  slug: goal-api-com-standing
jsonld:
- class_count: 31
  name: Goal Api Com Context
  property_count: 219
  slug: goal-api-com-context
layout: provider
modified: '2026-12-21'
name: GOAL API
nav: Providers
network: true
overview: 'GOAL API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Coaches API, Countries API, Fixtures API, and 10 more. Tagged areas include Company, Sports, Data, and Football.


  The GOAL API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GOAL API''s developer surface includes pricing, engineering blog, authentication, documentation, and 25 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: GOAL API API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 7
  slug: goal-api-com-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 48.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 35.7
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
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GOAL API Authentication
  slug: goal-api-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GOAL API Domain Security
  slug: goal-api-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GOAL API Vulnerability Disclosure
  slug: goal-api-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: get-leagues
  slug: goal-api-com-get-leagues
  url: https://artifacts.apis.io/goal-api-com/skills/goal-api-com-get-leagues.md
slug: goal-api-com
tags:
- Company
- Sports
- Data
- Football
website: https://goal-api.com
---
