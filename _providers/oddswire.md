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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Oddswire Agentic Access
  operation_count: 13
  slug: oddswire-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Account API from Oddswire, for account.
  name: Oddswire Account API
  slug: oddswire-account-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Bookmakers API from Oddswire, for bookmakers.
  name: Oddswire Bookmakers API
  slug: oddswire-bookmakers-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Competitions API from Oddswire, for competitions.
  name: Oddswire Competitions API
  slug: oddswire-competitions-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Fair API from Oddswire, for fair.
  name: Oddswire Fair API
  slug: oddswire-fair-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Fixtures API from Oddswire, for fixtures.
  name: Oddswire Fixtures API
  slug: oddswire-fixtures-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Mappings API from Oddswire, for mappings.
  name: Oddswire Mappings API
  slug: oddswire-mappings-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Markets API from Oddswire, for markets.
  name: Oddswire Markets API
  slug: oddswire-markets-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Odds API from Oddswire, for odds.
  name: Oddswire Odds API
  slug: oddswire-odds-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Participants API from Oddswire, for participants.
  name: Oddswire Participants API
  slug: oddswire-participants-api
- baseURL: https://api.oddswire.io
  baseurl_source: declared
  description: The Sports API from Oddswire, for sports.
  name: Oddswire Sports API
  slug: oddswire-sports-api
artifact_total: 22
asyncapis:
- description: ''
  name: Oddswire Webhooks
  slug: oddswire-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/oddswire/agentic-access/oddswire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oddswire-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oddswire/rules/oddswire-rules.yml
  title: ''
  type: Spectral
  url: rules/oddswire-rules.yml
- group: design
  href: https://artifacts.apis.io/oddswire/json-ld/oddswire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oddswire-context.jsonld
- group: design
  href: https://artifacts.apis.io/oddswire/vocabulary/oddswire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oddswire-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oddswire/asyncapi/oddswire-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oddswire-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oddswire/data-model/oddswire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oddswire-data-model.yml
- group: build
  href: https://artifacts.apis.io/oddswire/cli/oddswire-cli.yml
  title: ''
  type: CLI
  url: cli/oddswire-cli.yml
- group: operate
  href: https://artifacts.apis.io/oddswire/changelog/oddswire-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oddswire-changelog.yml
- group: design
  href: https://artifacts.apis.io/oddswire/conventions/oddswire-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oddswire-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oddswire/authentication/oddswire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddswire-authentication.yml
- group: design
  href: https://artifacts.apis.io/oddswire/errors/oddswire-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oddswire-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oddswire/conformance/oddswire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oddswire-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oddswire/llms/oddswire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddswire-llms.txt
- group: other
  href: https://artifacts.apis.io/oddswire/a2a/oddswire-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oddswire-a2a.yml
- group: auth
  href: https://artifacts.apis.io/oddswire/well-known/oddswire-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oddswire-help-security.txt
- group: agent
  href: https://artifacts.apis.io/oddswire/well-known/oddswire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oddswire-well-known.yml
- group: other
  href: https://artifacts.apis.io/oddswire/hosts/oddswire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oddswire-hosts.yml
- group: other
  href: https://artifacts.apis.io/oddswire/vendors/oddswire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oddswire-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oddswire.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.oddswire.io/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://oddswire.io/status
- group: build
  title: ''
  type: SDKs
  url: https://oddswire.io/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oddswire.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://oddswire.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oddswire.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://oddswire.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oddswire.io/quickstart-curl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.oddswire.io`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oddswire.io
- group: auth
  href: https://artifacts.apis.io/oddswire/security/oddswire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddswire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oddswire.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oddswire.io/
created: '2026-12-14'
description: Oddswire provides a sports odds infrastructure that aggregates data from multiple bookmakers, delivering real‑time, transparent odds with source identity and explicit freshness. The platform offers an Odds API for developers to integrate consistent odds data into applications, and a Terminal workspace for detailed odds research and analysis.
image: https://oddswire.io/og/home?brand=wordmark
json_schemas:
- name: CompetitionsPage
  property_count: 3
  slug: oddswire-competitions-page
- name: CoveragePage
  property_count: 3
  slug: oddswire-coverage-page
- name: CurrentFixturesPage
  property_count: 3
  slug: oddswire-current-fixtures-page
- name: DatasetFixturesPage
  property_count: 3
  slug: oddswire-dataset-fixtures-page
- name: EntitlementsPage
  property_count: 3
  slug: oddswire-entitlements-page
- name: ParticipantsPage
  property_count: 3
  slug: oddswire-participants-page
jsonld:
- class_count: 77
  name: Oddswire Context
  property_count: 251
  slug: oddswire-context
layout: provider
modified: '2026-12-14'
name: Oddswire
nav: Providers
network: true
overview: 'Oddswire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Bookmakers API, Competitions API, and 7 more. Tagged areas include Company, Sports, Odds, Data, and Analytics.


  The Oddswire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Oddswire''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 25 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Oddswire API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 4
  slug: oddswire-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    base: 54.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 72.1
    discoverability: 83.9
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Oddswire Authentication
  slug: oddswire-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oddswire Domain Security
  slug: oddswire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oddswire
tags:
- Company
- Sports
- Odds
- Data
- Analytics
website: https://oddswire.io/
---
