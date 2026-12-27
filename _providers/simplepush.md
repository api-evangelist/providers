---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.simplepu.sh
  baseurl_source: declared
  description: 'The Simplepush HTTP API sends push notifications and interactive tasks to phones, appends subtasks, cancels pending tasks, and returns answers, replies and submissions. Sends are authenticated with a '
  name: Simplepush API
  slug: simplepush-api
- description: Hosted Model Context Protocol connector for AI agents at mcp.simplepu.sh, signed in with OAuth (scopes send, read and files:read), plus a self-run stdio package @simplepush/mcp for end-to-end encrypte
  name: Simplepush MCP Server
  slug: simplepush-mcp
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/simplepush/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/simplepush/rate-limits/simplepush-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplepush-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplepush/plans/simplepush-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplepush-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplepush/rules/simplepush-rules.yml
  title: ''
  type: Spectral
  url: rules/simplepush-rules.yml
- group: design
  href: https://artifacts.apis.io/simplepush/json-ld/simplepush-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplepush-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplepush/vocabulary/simplepush-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplepush-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simplepush/data-model/simplepush-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplepush-data-model.yml
- group: build
  href: https://artifacts.apis.io/simplepush/cli/simplepush-cli.yml
  title: ''
  type: CLI
  url: cli/simplepush-cli.yml
- group: operate
  href: https://artifacts.apis.io/simplepush/changelog/simplepush-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simplepush-changelog.yml
- group: design
  href: https://artifacts.apis.io/simplepush/conventions/simplepush-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/simplepush-conventions.yml
- group: design
  href: https://artifacts.apis.io/simplepush/conventions/simplepush-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simplepush-conventions.yml
- group: auth
  href: https://artifacts.apis.io/simplepush/authentication/simplepush-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplepush-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simplepush/scopes/simplepush-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simplepush-scopes.yml
- group: design
  href: https://artifacts.apis.io/simplepush/lifecycle/simplepush-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simplepush-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simplepush/errors/simplepush-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/simplepush-error-codes.yml
- group: design
  href: https://artifacts.apis.io/simplepush/conformance/simplepush-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplepush-conformance.yml
- group: build
  href: https://artifacts.apis.io/simplepush/mcp/simplepush-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/simplepush-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/simplepush/mcp/simplepush-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplepush-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simplepush/well-known/simplepush-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplepush-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplepush/hosts/simplepush-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplepush-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplepush/integrations/simplepush-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simplepush-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simplepush/vendors/simplepush-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simplepush-vendors.yml
- group: build
  href: https://artifacts.apis.io/simplepush/packages/simplepush-packages.yml
  title: ''
  type: SDKs
  url: packages/simplepush-packages.yml
- group: build
  href: https://artifacts.apis.io/simplepush/packages/simplepush-packages.yml
  title: ''
  type: Packages
  url: packages/simplepush-packages.yml
- group: auth
  href: https://artifacts.apis.io/simplepush/security/simplepush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplepush-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplepu.sh/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.simplepu.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.simplepu.sh/guide/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.simplepu.sh/guide/curl
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.simplepu.sh/guide/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://simplepu.sh/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://simplepu.sh/changelog
- group: company
  title: ''
  type: Blog
  url: https://simplepu.sh/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simplepu.sh/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplepush
- group: start
  title: ''
  type: SignUp
  url: https://app.simplepu.sh/register
- group: start
  title: ''
  type: Login
  url: https://app.simplepu.sh/login
- group: operate
  title: ''
  type: Support
  url: https://simplepu.sh/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplepu.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplepu.sh/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://simplepu.sh/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://simplepu.sh/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://simplepu.sh/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.simplepu.sh/mcp
  - status: 200
    url: https://simplepu.sh/
  reason: partner-login
  state: gated
created: '2026-12-21'
description: Simplepush is a Berlin-based field work management service that connects phones with scripts, AI agents and workflows in both directions. Developers send push notifications and interactive tasks (text, choice, slider, photo, voice, file and location inputs) to their own devices, shared topics or organization members over a plain HTTP API at api.simplepu.sh, collect the answers and field submissions back through an event stream, and use first-party Python and TypeScript SDKs, the sp command-line tool, and a hosted OAuth-protected MCP server for AI agents. Formerly simplepush.io, which now redirects to simplepu.sh.
image: https://simplepu.sh/favicon-32x32.png
json_schemas:
- name: PostV1NotificationsJsonRequest
  property_count: 10
  slug: simplepush-post-v1-notifications-json-request
- name: PostV1NotificationsJsonResponse
  property_count: 3
  slug: simplepush-post-v1-notifications-json-response
- name: PostV1SubtasksSubCancelRequest
  property_count: 3
  slug: simplepush-post-v1-subtasks-sub-cancel-request
- name: PostV1TasksJsonRequest
  property_count: 2
  slug: simplepush-post-v1-tasks-json-request
- name: PostV1TasksResponse
  property_count: 2
  slug: simplepush-post-v1-tasks-response
- name: PostV1TasksTskCancelRequest
  property_count: 3
  slug: simplepush-post-v1-tasks-tsk-cancel-request
jsonld:
- class_count: 10
  name: Simplepush Context
  property_count: 21
  slug: simplepush-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.simplepu.sh requiring OAuth; 14 tools listed.
  name: Simplepush MCP Server
  slug: simplepush-mcp-server
modified: '2026-12-24'
name: Simplepush
nav: Providers
network: true
overview: 'Simplepush is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Push Notifications, Mobile, Field Service Management, and Task.


  The Simplepush catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Simplepush''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 36 more developer resources.'
plans:
- name: Simplepush Plans Pricing
  plan_count: 3
  slug: simplepush-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Simplepush Rate Limits
  slug: simplepush-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Simplepush API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: simplepush-rules
scopes:
- name: Simplepush Scopes
  scope_count: 4
  slug: simplepush-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 50.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 73.8
    discoverability: 68.3
    operational_transparency: 52.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Simplepush Authentication
  slug: simplepush-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Simplepush Domain Security
  slug: simplepush-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: simplepush-request-approval
  slug: simplepush-request-approval
  url: https://artifacts.apis.io/simplepush/skills/simplepush-request-approval.md
- name: simplepush-send-alert
  slug: simplepush-send-alert
  url: https://artifacts.apis.io/simplepush/skills/simplepush-send-alert.md
slug: simplepush
tags:
- Company
- Push Notifications
- Mobile
- Field Service Management
- Task
- Workflow Automation
- MCP
- Messaging
website: https://simplepu.sh/
---
