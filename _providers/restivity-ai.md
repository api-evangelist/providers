---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Restivity Agentic Access
  operation_count: 74
  slug: restivity-ai-agentic-access
  summary_line: 74 operations · 54 acting
api_count: 1
apis:
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The comments API from Restivity — 3 operation(s) for comments.
  name: Restivity Comments API
  slug: restivity-ai-comments-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The focus API from Restivity — 2 operation(s) for focus.
  name: Restivity Focus API
  slug: restivity-ai-focus-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The pomodoro API from Restivity — 3 operation(s) for pomodoro.
  name: Restivity Pomodoro API
  slug: restivity-ai-pomodoro-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The profile API from Restivity — 1 operation(s) for profile.
  name: Restivity Profile API
  slug: restivity-ai-profile-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The projects API from Restivity — 10 operation(s) for projects.
  name: Restivity Projects API
  slug: restivity-ai-projects-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The public API from Restivity — 2 operation(s) for public.
  name: Restivity Public API
  slug: restivity-ai-public-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The tags API from Restivity — 3 operation(s) for tags.
  name: Restivity Tags API
  slug: restivity-ai-tags-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The tasks API from Restivity — 8 operation(s) for tasks.
  name: Restivity Tasks API
  slug: restivity-ai-tasks-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The teams API from Restivity — 9 operation(s) for teams.
  name: Restivity Teams API
  slug: restivity-ai-teams-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The work-sessions API from Restivity — 6 operation(s) for work-sessions.
  name: Restivity Work Sessions API
  slug: restivity-ai-work-sessions-api
- baseURL: https://restivity.ai/api/v1
  baseurl_source: declared
  description: The workspaces API from Restivity — 4 operation(s) for workspaces.
  name: Restivity Workspaces API
  slug: restivity-ai-workspaces-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/restivity-ai/capabilities/restivity-ai-capability-edges.yml
  title: Restivity Business Capability Map
  type: CapabilityMap
  url: capabilities/restivity-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/restivity-ai/agentic-access/restivity-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restivity-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/restivity-ai/rules/restivity-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/restivity-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/restivity-ai/json-ld/restivity-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/restivity-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/restivity-ai/vocabulary/restivity-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/restivity-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/restivity-ai/data-model/restivity-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/restivity-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/restivity-ai/errors/restivity-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/restivity-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/restivity-ai/conformance/restivity-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restivity-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/restivity-ai/llms/restivity-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restivity-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/restivity-ai/mcp/restivity-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/restivity-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/restivity-ai/well-known/restivity-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/restivity-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/restivity-ai/well-known/restivity-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/restivity-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/restivity-ai/hosts/restivity-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/restivity-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/restivity-ai/vendors/restivity-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/restivity-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://restivity.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://restivity.ai/register
- group: auth
  title: ''
  type: Security
  url: https://restivity.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://restivity.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://restivity.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://restivity.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://restivity.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://restivity.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/restivity-ai/scopes/restivity-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/restivity-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/restivity-ai/authentication/restivity-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restivity-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/restivity-ai/security/restivity-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/restivity-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/restivity-ai/security/restivity-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restivity-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restivity.ai/
created: '2026-11-23'
description: Restivity is a productivity platform for freelancers, agencies, and teams that combines task management, Pomodoro focus timer, time tracking, and invoicing into a single AI‑enhanced workspace. Built in Rome by founder Abanoub Zaky and operated by LEOTECH, the service offers AI agents that can create and update tasks via popular models like Claude and ChatGPT. It supports multi‑view task organization, calendar sync, and a 14‑day free trial, positioning itself as a GDPR‑first solution for managing billable work without spreadsheets.
image: https://restivity.ai/opengraph-image
json_schemas:
- name: CreateTaskInput
  property_count: 20
  slug: restivity-ai-create-task-input
- name: Profile
  property_count: 36
  slug: restivity-ai-profile
- name: Task
  property_count: 37
  slug: restivity-ai-task
- name: UpdateTaskInput
  property_count: 20
  slug: restivity-ai-update-task-input
- name: WorkSessionMovePreview
  property_count: 12
  slug: restivity-ai-work-session-move-preview
- name: WorkSessionMoveResult
  property_count: 11
  slug: restivity-ai-work-session-move-result
jsonld:
- class_count: 84
  name: Restivity Ai Context
  property_count: 253
  slug: restivity-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at restivity.ai requiring OAuth.
  name: Restivity MCP Server
  slug: restivity-ai-mcp-yml
modified: '2026-11-23'
name: Restivity
nav: Providers
network: true
overview: 'Restivity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Comments API, Focus API, Pomodoro API, and 8 more. Tagged areas include Productivity, Artificial Intelligence, Task Management, Time Tracking, and Invoicing.


  The Restivity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Restivity''s developer surface includes signup flow, pricing, changelog, engineering blog, API reference, authentication, and 21 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Restivity API Rules
  rule_count: 67
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 13
  slug: restivity-ai-rules
scopes:
- name: Restivity Scopes
  scope_count: 18
  slug: restivity-ai-scopes
  summary_line: 18 scopes · authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 45.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Restivity Authentication
  slug: restivity-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Restivity Domain Security
  slug: restivity-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Restivity Vulnerability Disclosure
  slug: restivity-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: restivity-ai
tags:
- Productivity
- Artificial Intelligence
- Task Management
- Time Tracking
- Invoicing
website: https://restivity.ai/
---
