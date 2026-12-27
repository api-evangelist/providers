---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Kloqk Agentic Access
  operation_count: 28
  slug: kloqk-com-agentic-access
  summary_line: 28 operations · 5 acting
api_count: 1
apis:
- baseURL: https://kloqk.com/api/v1
  baseurl_source: declared
  description: REST API for reading and changing time off requests, balances and policies, timesheets, punches, pay periods, employees, locations, departments, shifts and shift swaps, holidays, documents, jobs, appl
  name: Kloqk API
  slug: kloqk-api
- description: Remote Model Context Protocol server that lets an AI assistant answer questions from hours, time off, roster, schedule, holidays, documents and hiring, and make changes the user agrees to. Sign in wit
  name: Kloqk AI Connector (MCP)
  slug: kloqk-ai-connector
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/kloqk-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kloqk-com/agentic-access/kloqk-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kloqk-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kloqk-com/rate-limits/kloqk-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kloqk-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kloqk-com/plans/kloqk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kloqk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/rules/kloqk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kloqk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/json-ld/kloqk-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kloqk-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kloqk-com/vocabulary/kloqk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kloqk-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/data-model/kloqk-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kloqk-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/conventions/kloqk-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kloqk-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/conventions/kloqk-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kloqk-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kloqk-com/scopes/kloqk-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kloqk-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/errors/kloqk-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kloqk-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kloqk-com/conformance/kloqk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kloqk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kloqk-com/llms/kloqk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kloqk-com-llms.txt
- group: build
  href: https://artifacts.apis.io/kloqk-com/mcp/kloqk-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kloqk-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kloqk-com/well-known/kloqk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kloqk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kloqk-com/hosts/kloqk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kloqk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kloqk-com/vendors/kloqk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kloqk-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://kloqk.com/resources/articles/construction-time-clock-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kloqk
- group: auth
  href: https://artifacts.apis.io/kloqk-com/authentication/kloqk-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kloqk-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kloqk-com/security/kloqk-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kloqk-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kloqk-com/security/kloqk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kloqk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kloqk.com
- group: docs
  title: ''
  type: Documentation
  url: https://kloqk.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kloqk.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://kloqk.com/developers/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://kloqk.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://kloqk.com/help
- group: start
  title: ''
  type: SignUp
  url: https://kloqk.com/signup
- group: start
  title: ''
  type: Login
  url: https://kloqk.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kloqk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kloqk.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://kloqk.com/security
created: '2026-12-17'
description: 'Kloqk is an employee time clock for US small businesses: kiosk and mobile GPS punch-in, timesheets, overtime, payroll exports, scheduling, time off and PTO, documents and hiring, free for up to 10 people. On the Pro and Premium plans it offers the Kloqk API, a REST API described in OpenAPI 3.1 that reads and changes time off, timesheets, punches, pay periods, employees, schedules and holidays with a bearer API key, and an AI connector (a remote MCP server) for assistants such as Claude and ChatGPT.'
image: https://kloqk.com/social/kloqk-link-preview.jpg
jsonld:
- class_count: 2
  name: Kloqk Com Context
  property_count: 4
  slug: kloqk-com-context
layout: provider
modified: '2026-12-17'
name: Kloqk
nav: Providers
network: true
overview: 'Kloqk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Time Tracking, Time Clock, Timesheets, and Scheduling.


  The Kloqk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kloqk''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, support, signup flow, and 27 more developer resources.'
plans:
- name: Kloqk Plans Pricing
  plan_count: 3
  slug: kloqk-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Kloqk Rate Limits
  slug: kloqk-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Kloqk API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 5
  slug: kloqk-com-rules
scopes:
- name: Kloqk Scopes
  scope_count: 3
  slug: kloqk-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 18.8
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kloqk Authentication
  slug: kloqk-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kloqk Domain Security
  slug: kloqk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kloqk Trust Center
  slug: kloqk-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: kloqk-sync-time-off
  slug: kloqk-com-sync-time-off
  url: https://artifacts.apis.io/kloqk-com/skills/kloqk-com-sync-time-off.md
slug: kloqk-com
tags:
- Company
- Time Tracking
- Time Clock
- Timesheets
- Scheduling
- Time Off
- Payroll
- Human Resources
- Workforce Management
- MCP
website: https://kloqk.com
---
