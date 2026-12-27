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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.sportsapi365.com
  baseurl_source: declared
  description: Sports Api365 direct API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Sports Api365 direct API
  slug: direct-api
- baseURL: https://api.sportsapi365.com
  baseurl_source: declared
  description: Sports Api365 rapid API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Sports Api365 rapid API
  slug: rapid-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/sportsapi365-com/rules/sportsapi365-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sportsapi365-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sportsapi365-com/json-ld/sportsapi365-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportsapi365-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportsapi365-com/vocabulary/sportsapi365-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportsapi365-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sportsapi365-com/data-model/sportsapi365-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportsapi365-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sportsapi365-com/changelog/sportsapi365-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sportsapi365-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/sportsapi365-com/conventions/sportsapi365-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sportsapi365-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sportsapi365-com/authentication/sportsapi365-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportsapi365-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sportsapi365-com/conformance/sportsapi365-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportsapi365-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/sportsapi365-com/hosts/sportsapi365-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportsapi365-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportsapi365-com/vendors/sportsapi365-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportsapi365-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://sportsapi365.com/dashboard/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportsapi365.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sportsapi365.com/pricing
- group: start
  title: ''
  type: Login
  url: https://sportsapi365.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://sportsapi365.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://sportsapi365.com/docs/direct/tennis/guides/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sportsapi365
- group: auth
  href: https://artifacts.apis.io/sportsapi365-com/security/sportsapi365-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportsapi365-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sportsapi365.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sportsapi365.com/docs/direct/tennis
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://sportsapi365.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Sports Api365 provides real-time sports data APIs covering tennis, football, basketball, cricket and more. Developers can access live scores, fixtures, standings, player statistics, team information, odds and predictions, as well as historical data. The service is designed for easy integration into websites, mobile apps, and platforms, offering fast, reliable and comprehensive sports information across multiple disciplines.
json_schemas:
- name: GetV1TennisRankingResponse
  property_count: 1
  slug: sportsapi365-com-get-v1-tennis-ranking-response
- name: GetV1TennisRoundResponse
  property_count: 1
  slug: sportsapi365-com-get-v1-tennis-round-response
- name: GetV1TennisSearchResponse
  property_count: 1
  slug: sportsapi365-com-get-v1-tennis-search-response
- name: GetV1TennisTourtypeFixturesDateonlyResponse
  property_count: 6
  slug: sportsapi365-com-get-v1-tennis-tourtype-fixtures-dateonly-response
- name: GetWsTokenResponse
  property_count: 1
  slug: sportsapi365-com-get-ws-token-response
jsonld:
- class_count: 5
  name: Sportsapi365 Com Context
  property_count: 7
  slug: sportsapi365-com-context
layout: provider
modified: '2026-12-16'
name: Sports Api365
nav: Providers
network: true
overview: 'Sports Api365 is listed with 2 APIs on the [APIs.io](https://apis.io/) network: direct API and rapid API. Tagged areas include Company, Sports, Data, and Real-Time.


  The Sports Api365 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sports Api365''s developer surface includes changelog, authentication, support, pricing, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Sports Api365 API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: sportsapi365-com-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 29.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 37.2
    discoverability: 53.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sports Api365 Authentication
  slug: sportsapi365-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sports Api365 Domain Security
  slug: sportsapi365-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sportsapi365-com
tags:
- Company
- Sports
- Data
- Real-Time
website: https://sportsapi365.com/
---
