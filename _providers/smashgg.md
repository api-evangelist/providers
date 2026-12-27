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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Single GraphQL endpoint exposing start.gg (smash.gg) tournaments, events, entrants, sets, standings, players, and users, with mutations for reporting results and managing brackets.
  name: start.gg GraphQL API
  slug: startgg-graphql-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.start.gg
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.start.gg
- group: docs
  title: ''
  type: Documentation
  url: https://developer.start.gg/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developer.start.gg/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.start.gg/docs/intro
- group: auth
  href: https://artifacts.apis.io/smashgg/authentication/smashgg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smashgg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smashgg/scopes/smashgg-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smashgg-scopes.yml
- group: design
  href: https://artifacts.apis.io/smashgg/conventions/smashgg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smashgg-conventions.yml
- group: operate
  href: https://artifacts.apis.io/smashgg/rate-limits/smashgg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smashgg-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/smashgg/errors/smashgg-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/smashgg-error-codes.yml
- group: design
  href: https://artifacts.apis.io/smashgg/lifecycle/smashgg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smashgg-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/smashgg/security/smashgg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smashgg-domain-security.yml
- group: design
  href: https://artifacts.apis.io/smashgg/components/smashgg-components.yml
  title: ''
  type: Components
  url: components/smashgg-components.yml
- group: build
  href: https://artifacts.apis.io/smashgg/packages/smashgg-packages.yml
  title: ''
  type: Packages
  url: packages/smashgg-packages.yml
- group: design
  href: https://artifacts.apis.io/smashgg/data-model/smashgg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smashgg-data-model.yml
- group: design
  href: https://artifacts.apis.io/smashgg/conformance/smashgg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smashgg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smashgg/mcp/smashgg-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smashgg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smashgg/llms/smashgg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smashgg-llms.txt
- group: agent
  href: https://artifacts.apis.io/smashgg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://help.start.gg
- group: company
  title: ''
  type: Blog
  url: https://blog.start.gg/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smashgg
- group: start
  title: ''
  type: Login
  url: https://www.start.gg/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.start.gg/about/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.start.gg/about/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.start.gg/ggu/home
- group: docs
  title: ''
  type: Documentation
  url: https://developer.smash.gg/
- group: commercial
  href: https://artifacts.apis.io/smashgg/terms/smashgg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smashgg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smashgg/privacy/smashgg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smashgg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smashgg/eligibility/smashgg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smashgg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smashgg/ai-preferences/smashgg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smashgg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smashgg/data-license/smashgg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smashgg-data-license.yml
created: '2026-07-17'
description: Smashgg (now start.gg, following its acquisition by Microsoft) is a competitive-gaming and esports platform for running tournaments, brackets, and leagues across fighting games and other titles. Its public developer API is a single GraphQL endpoint (https://api.start.gg/gql/alpha) exposing tournaments, events, entrants, sets, phases, standings, players, and users, plus mutations for reporting set results and managing seeding and brackets. Authentication is via personal access tokens (Bearer, 1-year expiry) or OAuth 2.0 authorization-code tokens scoped to a user. The original smash.gg domain now redirects to start.gg.
image: https://www.start.gg/favicon.ico
layout: provider
modified: '2026-07-21'
name: Smashgg
nav: Providers
network: true
overview: 'Smashgg is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Esports, Gaming, and Tournaments.


  Smashgg''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, and 26 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 2
  name: Smashgg Rate Limits
  slug: smashgg-rate-limits
scopes:
- name: Smashgg Scopes
  scope_count: 4
  slug: smashgg-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.5
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 33.5
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smashgg/smashgg-2026-09-02T155940.png
security:
- kind: authentication
  name: Smashgg Authentication
  slug: smashgg-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Smashgg Domain Security
  slug: smashgg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Query start.gg tournament and event data
  slug: smashgg-query-tournament-data
  url: https://artifacts.apis.io/smashgg/skills/smashgg-query-tournament-data.md
- name: Report a set result on start.gg
  slug: smashgg-report-set-results
  url: https://artifacts.apis.io/smashgg/skills/smashgg-report-set-results.md
slug: smashgg
tags:
- Company
- Consumer
- Esports
- Gaming
- Tournaments
- GraphQL
- Event
- Developer API
website: https://www.start.gg
---
