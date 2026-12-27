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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    pagination_ratio: na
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A focused workspace for engineers offering 35 browser‑based tools that run locally with no server round‑trip.
  name: TerminalFeed Developer Hub
  slug: terminalfeed-developer-hub
- baseURL: https://terminalfeed.io
  baseurl_source: declared
  description: TerminalFeed API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TerminalFeed API
  slug: terminalfeed-io-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/terminalfeed-io/rate-limits/terminalfeed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terminalfeed-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/terminalfeed-io/rules/terminalfeed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/terminalfeed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/terminalfeed-io/json-ld/terminalfeed-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/terminalfeed-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/terminalfeed-io/vocabulary/terminalfeed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/terminalfeed-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/terminalfeed-io/data-model/terminalfeed-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terminalfeed-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/terminalfeed-io/changelog/terminalfeed-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terminalfeed-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/terminalfeed-io/authentication/terminalfeed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terminalfeed-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/terminalfeed-io/conformance/terminalfeed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terminalfeed-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/terminalfeed-io/llms/terminalfeed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terminalfeed-io-llms.txt
- group: other
  href: https://artifacts.apis.io/terminalfeed-io/hosts/terminalfeed-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/terminalfeed-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/terminalfeed-io/vendors/terminalfeed-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/terminalfeed-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://terminalfeed.io/glossary/webhook
- group: operate
  title: ''
  type: StatusPage
  url: https://terminalfeed.io/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://terminalfeed.io/changelog
- group: auth
  href: https://artifacts.apis.io/terminalfeed-io/security/terminalfeed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terminalfeed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terminalfeed.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://terminalfeed.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terminalfeed.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terminalfeed.io/terms
- group: company
  title: ''
  type: Blog
  url: https://terminalfeed.io/blog
created: '2026-11-26'
description: TerminalFeed provides a free, real-time dashboard that aggregates cryptocurrency prices, stock market data, news, and various live data streams into a single terminal‑styled web interface. Built for developers, traders, and AI agents, it offers sub‑second updates via WebSockets, no login, no paywalls, and no tracking, delivering a Bloomberg‑like experience without the cost.
image: https://terminalfeed.io/og-image.png
json_schemas:
- name: PostUsersRequest
  property_count: 2
  slug: terminalfeed-io-post-users-request
- name: PostV1UsersRequest
  property_count: 2
  slug: terminalfeed-io-post-v1-users-request
jsonld:
- class_count: 2
  name: Terminalfeed Io Context
  property_count: 3
  slug: terminalfeed-io-context
layout: provider
modified: '2026-11-26'
name: TerminalFeed
nav: Providers
network: true
overview: 'TerminalFeed is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Cryptocurrency, Data, and Dashboards.


  The TerminalFeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TerminalFeed''s developer surface includes changelog, authentication, getting-started guide, engineering blog, and 16 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 1
  name: TerminalFeed Rate Limits
  slug: terminalfeed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: TerminalFeed API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: terminalfeed-io-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 21.6
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 54.8
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TerminalFeed Authentication
  slug: terminalfeed-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TerminalFeed Domain Security
  slug: terminalfeed-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: terminalfeed-io
tags:
- Company
- Finance
- Cryptocurrency
- Data
- Dashboards
website: https://terminalfeed.io/
---
