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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: REPSLog Agentic Access
  operation_count: 15
  slug: reps-log-com-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Breakdown API from REPSLog — 1 operation(s) for breakdown.
  name: REPSLog Breakdown API
  slug: reps-log-com-breakdown-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Categories API from REPSLog — 1 operation(s) for categories.
  name: REPSLog Categories API
  slug: reps-log-com-categories-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Dashboard API from REPSLog — 1 operation(s) for dashboard.
  name: REPSLog Dashboard API
  slug: reps-log-com-dashboard-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Goal Progress API from REPSLog — 1 operation(s) for goal progress.
  name: REPSLog Goal Progress API
  slug: reps-log-com-goal-progress-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Hours Summary API from REPSLog — 1 operation(s) for hours summary.
  name: REPSLog Hours Summary API
  slug: reps-log-com-hours-summary-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Me API from REPSLog — 1 operation(s) for me.
  name: REPSLog Me API
  slug: reps-log-com-me-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Participants API from REPSLog — 1 operation(s) for participants.
  name: REPSLog Participants API
  slug: reps-log-com-participants-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Properties API from REPSLog — 1 operation(s) for properties.
  name: REPSLog Properties API
  slug: reps-log-com-properties-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Stats API from REPSLog — 1 operation(s) for stats.
  name: REPSLog Stats API
  slug: reps-log-com-stats-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The Time Logs API from REPSLog — 3 operation(s) for time logs.
  name: REPSLog Time Logs API
  slug: reps-log-com-time-logs-api
- baseURL: https://api.reps-log.com/v1
  baseurl_source: declared
  description: The User Settings API from REPSLog — 1 operation(s) for user settings.
  name: REPSLog User Settings API
  slug: reps-log-com-user-settings-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/reps-log-com/agentic-access/reps-log-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reps-log-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/reps-log-com/rules/reps-log-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reps-log-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/reps-log-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reps-log-com/conventions/reps-log-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reps-log-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/reps-log-com/conventions/reps-log-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reps-log-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reps-log-com/authentication/reps-log-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reps-log-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/reps-log-com/errors/reps-log-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reps-log-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reps-log-com/conformance/reps-log-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reps-log-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reps-log-com/llms/reps-log-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reps-log-com-llms.txt
- group: other
  href: https://artifacts.apis.io/reps-log-com/a2a/reps-log-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reps-log-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/reps-log-com/well-known/reps-log-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reps-log-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/reps-log-com/well-known/reps-log-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reps-log-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reps-log-com/hosts/reps-log-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reps-log-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reps-log-com/vendors/reps-log-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reps-log-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reads.reps-log.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reads.reps-log.com/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://app.reps-log.com/signIn
- group: start
  title: ''
  type: GettingStarted
  url: https://support.reps-log.com/hc/en-us/articles/52428040796435-Developer-quickstart-API-reference
- group: auth
  href: https://artifacts.apis.io/reps-log-com/security/reps-log-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reps-log-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reps-log.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.reps-log.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.reps-log.com/v1/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.reps-log.com/v1/openapi.json
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.reps-log.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.reps-log.com
created: '2026-11-23'
description: REPSLog provides a real‑estate professional status (REPS) and short‑term rental (STR) time‑tracking platform. It helps real‑estate agents and investors log material‑participation hours, claim tax‑saving status, and integrate with AI assistants via a REST API and MCP connector. The service includes dashboards, calculators, and automated reporting to simplify compliance and maximize deductions.
image: https://framerusercontent.com/assets/d0aoIkDndmRowFPSGuZUS6Z3og.jpg
layout: provider
modified: '2026-11-23'
name: REPSLog
nav: Providers
network: true
overview: 'REPSLog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Breakdown API, Categories API, Dashboard API, and 8 more. Tagged areas include Company, Real Estate, Tax Compliance, and Time Tracking.


  The REPSLog catalog on APIs.io includes 1 Spectral governance ruleset.


  REPSLog''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 20 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: REPSLog API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: reps-log-com-rules
score:
  band: developing
  composite: 41.5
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
    base: 40.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
security:
- kind: authentication
  name: REPSLog Authentication
  slug: reps-log-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: REPSLog Domain Security
  slug: reps-log-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: reps-log-com-create-time-log
  slug: reps-log-com-create-time-log
  url: https://artifacts.apis.io/reps-log-com/skills/reps-log-com-create-time-log.md
slug: reps-log-com
tags:
- Company
- Real Estate
- Tax Compliance
- Time Tracking
website: https://reps-log.com/
---
