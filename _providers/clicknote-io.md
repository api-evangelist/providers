---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 60.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ClickNote Agentic Access
  operation_count: 16
  slug: clicknote-io-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- description: 'Hosted Model Context Protocol endpoint on every plan: an AI agent signs in with OAuth or uses a workspace API key, and gets the tools of its level (Notes only, Notes and projects, The whole workspace)'
  name: ClickNote MCP Server
  slug: clicknote-mcp-server
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Events API from ClickNote, for events.
  name: ClickNote Events API
  slug: clicknote-io-events-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Notes API from ClickNote, for notes.
  name: ClickNote Notes API
  slug: clicknote-io-notes-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Openapi.json API from ClickNote, for openapi.json.
  name: ClickNote Openapi.json API
  slug: clicknote-io-openapi-json-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Projects API from ClickNote, for projects.
  name: ClickNote Projects API
  slug: clicknote-io-projects-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Replies API from ClickNote, for replies.
  name: ClickNote Replies API
  slug: clicknote-io-replies-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Rounds API from ClickNote, for rounds.
  name: ClickNote Rounds API
  slug: clicknote-io-rounds-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from ClickNote, for webhooks.
  name: ClickNote Webhooks API
  slug: clicknote-io-webhooks-api
- baseURL: https://app.clicknote.io/api/v1
  baseurl_source: declared
  description: The Workspace API from ClickNote, for workspace.
  name: ClickNote Workspace API
  slug: clicknote-io-workspace-api
artifact_total: 28
asyncapis:
- description: ''
  name: Clicknote Io Webhooks
  slug: clicknote-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/clicknote-io/agentic-access/clicknote-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clicknote-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clicknote-io/rate-limits/clicknote-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clicknote-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clicknote-io/plans/clicknote-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clicknote-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/rules/clicknote-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clicknote-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/json-ld/clicknote-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clicknote-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clicknote-io/vocabulary/clicknote-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clicknote-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clicknote-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/asyncapi/clicknote-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clicknote-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/data-model/clicknote-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clicknote-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/conventions/clicknote-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clicknote-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/conventions/clicknote-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clicknote-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/clicknote-io/sandbox/clicknote-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clicknote-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/clicknote-io/scopes/clicknote-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clicknote-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/lifecycle/clicknote-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clicknote-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/errors/clicknote-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clicknote-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clicknote-io/conformance/clicknote-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clicknote-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clicknote-io/llms/clicknote-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clicknote-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clicknote-io/mcp/clicknote-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clicknote-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clicknote-io/mcp/clicknote-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clicknote-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clicknote-io/well-known/clicknote-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clicknote-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clicknote-io/hosts/clicknote-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clicknote-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clicknote-io/integrations/clicknote-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clicknote-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clicknote-io/vendors/clicknote-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clicknote-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clicknote-io/authentication/clicknote-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clicknote-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clicknote-io/security/clicknote-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicknote-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clicknote.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clicknote.io/docs/install
- group: docs
  title: ''
  type: APIReference
  url: https://clicknote.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://clicknote.io/docs/install
- group: docs
  title: ''
  type: Guides
  url: https://clicknote.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://clicknote.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.clicknote.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.clicknote.io/signup
- group: operate
  title: ''
  type: Support
  url: https://clicknote.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clicknote.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clicknote.io/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clicknote.io
- group: other
  title: ''
  type: DataResidency
  url: https://clicknote.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://clicknote.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://clicknote.io/legal/privacy
created: '2026-12-24'
description: ClickNote is a visual website feedback tool for web agencies, run by Peak Digital Ltd (England and Wales). A reviewer opens a review link on a live or staging site, clicks any element and leaves a note with no account or browser extension; each note keeps the page, the element's CSS selector and HTML, the device and a screenshot. Teams work the notes in a dashboard, automation tools use the REST API and signed webhooks, and AI agents read and act on notes over a hosted MCP endpoint.
image: https://clicknote.io/og/home.png?v=7c6ccb97
json_schemas:
- name: Me
  property_count: 3
  slug: clicknote-io-me
- name: NewHookInput
  property_count: 5
  slug: clicknote-io-new-hook-input
- name: NewHook
  property_count: 8
  slug: clicknote-io-new-hook
- name: Note
  property_count: 28
  slug: clicknote-io-note
- name: Project
  property_count: 9
  slug: clicknote-io-project
- name: ReplySent
  property_count: 8
  slug: clicknote-io-reply-sent
jsonld:
- class_count: 30
  name: Clicknote Io Context
  property_count: 77
  slug: clicknote-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.clicknote.io requiring OAuth; 46 tools listed.
  name: ClickNote MCP Server
  slug: clicknote-mcp-server
modified: '2026-12-24'
name: ClickNote
nav: Providers
network: true
overview: 'ClickNote publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Events API, Notes API, Openapi.json API, and 6 more. Tagged areas include Company, Website Feedback, Visual Feedback, Bug Reporting, and Agencies.


  The ClickNote catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ClickNote''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: ClickNote Plans Pricing
  plan_count: 3
  slug: clicknote-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: ClickNote Rate Limits
  slug: clicknote-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ClickNote API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 8
  slug: clicknote-io-rules
scopes:
- name: ClickNote Scopes
  scope_count: 3
  slug: clicknote-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClickNote Authentication
  slug: clicknote-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ClickNote Domain Security
  slug: clicknote-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: clicknote-io-reply-to-client
  slug: clicknote-io-reply-to-client
  url: https://artifacts.apis.io/clicknote-io/skills/clicknote-io-reply-to-client.md
- name: clicknote-io-triage-feedback-notes
  slug: clicknote-io-triage-feedback-notes
  url: https://artifacts.apis.io/clicknote-io/skills/clicknote-io-triage-feedback-notes.md
- name: clicknote-io-webhook-subscriptions
  slug: clicknote-io-webhook-subscriptions
  url: https://artifacts.apis.io/clicknote-io/skills/clicknote-io-webhook-subscriptions.md
slug: clicknote-io
tags:
- Company
- Website Feedback
- Visual Feedback
- Bug Reporting
- Agencies
- Webhook
- MCP
- White Label
website: https://clicknote.io/
---
