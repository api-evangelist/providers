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
    idempotency: documented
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
    pagination_ratio: partial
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
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 2
  name: CheckFlow Agentic Access
  operation_count: 216
  slug: checkflow-io-agentic-access
  summary_line: 216 operations · 124 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: A hosted, stateless remote MCP server over Streamable HTTP that carries the API v3 operations as tools for Claude, ChatGPT, Copilot, Cursor and other AI assistants. An assistant signs in with a person
  name: CheckFlow MCP Server
  slug: checkflow-mcp-server
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Auth API from CheckFlow, for auth.
  name: CheckFlow Auth API
  slug: checkflow-io-auth-api
- baseURL: https://app.checkflow.io
  baseurl_source: declared
  description: The Authentication API from CheckFlow, for authentication.
  name: CheckFlow Authentication API
  slug: checkflow-io-authentication-api
- baseURL: https://app.checkflow.io
  baseurl_source: declared
  description: The Checklist API from CheckFlow, for checklist.
  name: CheckFlow Checklist API
  slug: checkflow-io-checklist-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Checklists API from CheckFlow, for checklists.
  name: CheckFlow Checklists API
  slug: checkflow-io-checklists-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Devices API from CheckFlow, for devices.
  name: CheckFlow Devices API
  slug: checkflow-io-devices-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Drafts API from CheckFlow, for drafts.
  name: CheckFlow Drafts API
  slug: checkflow-io-drafts-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Members API from CheckFlow, for members.
  name: CheckFlow Members API
  slug: checkflow-io-members-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Notifications API from CheckFlow, for notifications.
  name: CheckFlow Notifications API
  slug: checkflow-io-notifications-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Schedules API from CheckFlow, for schedules.
  name: CheckFlow Schedules API
  slug: checkflow-io-schedules-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Schema API from CheckFlow, for schema.
  name: CheckFlow Schema API
  slug: checkflow-io-schema-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Sync API from CheckFlow, for sync.
  name: CheckFlow Sync API
  slug: checkflow-io-sync-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Tags API from CheckFlow, for tags.
  name: CheckFlow Tags API
  slug: checkflow-io-tags-api
- baseURL: https://app.checkflow.io
  baseurl_source: declared
  description: The Task API from CheckFlow, for task.
  name: CheckFlow Task API
  slug: checkflow-io-task-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Tasks API from CheckFlow, for tasks.
  name: CheckFlow Tasks API
  slug: checkflow-io-tasks-api
- baseURL: https://app.checkflow.io
  baseurl_source: declared
  description: The Team API from CheckFlow, for team.
  name: CheckFlow Team API
  slug: checkflow-io-team-api
- baseURL: https://app.checkflow.io
  baseurl_source: declared
  description: The Template API from CheckFlow, for template.
  name: CheckFlow Template API
  slug: checkflow-io-template-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Templates API from CheckFlow, for templates.
  name: CheckFlow Templates API
  slug: checkflow-io-templates-api
- baseURL: https://app.checkflow.io
  baseurl_source: declared
  description: The WebHook API from CheckFlow, for webhook.
  name: CheckFlow Web Hook API
  slug: checkflow-io-webhook-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Webhooks API from CheckFlow, for webhooks.
  name: CheckFlow Webhooks API
  slug: checkflow-io-webhooks-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Workspace API from CheckFlow, for workspace.
  name: CheckFlow Workspace API
  slug: checkflow-io-workspace-api
- baseURL: https://api.checkflow.io
  baseurl_source: declared
  description: The Datasets API from CheckFlow, for datasets.
  name: CheckFlow Datasets API
  slug: checkflow-io-datasets-api
artifact_total: 47
asyncapis:
- description: ''
  name: Checkflow Io Webhooks
  slug: checkflow-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/checkflow-io/asyncapi/checkflow-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/checkflow-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/checkflow-io/integrations/checkflow-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/checkflow-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/checkflow-io/agentic-access/checkflow-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkflow-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/checkflow-io/rate-limits/checkflow-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkflow-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkflow-io/plans/checkflow-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkflow-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/rules/checkflow-io-rules.yml
  title: ''
  type: Spectral
  url: rules/checkflow-io-rules.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/json-ld/checkflow-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkflow-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkflow-io/vocabulary/checkflow-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkflow-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/checkflow-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/data-model/checkflow-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkflow-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/checkflow-io/changelog/checkflow-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/checkflow-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/conventions/checkflow-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/checkflow-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/conventions/checkflow-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkflow-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/checkflow-io/security/checkflow-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/checkflow-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/checkflow-io/scopes/checkflow-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/checkflow-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/lifecycle/checkflow-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/checkflow-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/errors/checkflow-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkflow-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/errors/checkflow-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkflow-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkflow-io/conformance/checkflow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkflow-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/checkflow-io/llms/checkflow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkflow-io-llms.txt
- group: build
  href: https://artifacts.apis.io/checkflow-io/mcp/checkflow-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/checkflow-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/checkflow-io/mcp/checkflow-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkflow-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/checkflow-io/well-known/checkflow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkflow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkflow-io/hosts/checkflow-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/checkflow-io-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://checkflow.io/integrations/webhooks
- group: auth
  href: https://artifacts.apis.io/checkflow-io/authentication/checkflow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkflow-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/checkflow-io/security/checkflow-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/checkflow-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/checkflow-io/security/checkflow-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/checkflow-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/checkflow-io/security/checkflow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkflow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkflow.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://checkflow.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.checkflow.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.checkflow.io/swagger/ui
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.checkflow.io/docs/general/getting-started
- group: operate
  title: ''
  type: Support
  url: https://checkflow.io/help
- group: company
  title: ''
  type: Blog
  url: https://checkflow.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/checkflowio
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.checkflow.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://checkflow.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.checkflow.io/Signup
- group: start
  title: ''
  type: Login
  url: https://app.checkflow.io/Account/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkflow.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkflow.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.checkflow.io/changelog
- group: operate
  title: ''
  type: Contact
  url: https://checkflow.io/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/checkflowio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCoXWm3M5rRStT942ZYrmWrA/videos
- group: build
  title: ''
  type: Integrations
  url: https://checkflow.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://checkflow.io/terms#subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://checkflow.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://checkflow.io/privacy
created: '2026-12-24'
description: CheckFlow is process management and checklist software for teams from CheckFlow Ltd, a UK company founded in 2019 and hosted on Microsoft Azure. Teams build a process once as a template, with tasks, fields, assignments, due dates, conditional logic and approvals, then run it as checklists that assign the work, enforce the order and keep an audit trail, mainly for IT, HR, MSP and compliance onboarding, offboarding, audit and recurring operational processes. Developers integrate through REST API v3 (US and EU regional hosts, API-key auth, cursor pagination, Idempotency-Key on every write and one error envelope), signed webhooks with delivery history and replay, a hosted remote MCP server for AI assistants that signs in with OAuth or an API key, and the legacy v1/v2 API that still serves existing integrations such as the Zapier app.
image: https://checkflow.io/android-chrome-512x512.png
json_schemas:
- name: checklistDetailDto
  property_count: 23
  slug: checkflow-io-checklist-detail-dto
- name: checklistInfoDto
  property_count: 17
  slug: checkflow-io-checklist-info-dto
- name: CreateCommentModel
  property_count: 3
  slug: checkflow-io-create-comment-model
- name: DeleteManyModel
  property_count: 3
  slug: checkflow-io-delete-many-model
- name: formFieldDto
  property_count: 26
  slug: checkflow-io-form-field-dto
- name: standaloneTaskDto
  property_count: 20
  slug: checkflow-io-standalone-task-dto
- name: TaskContentSummary
  property_count: 6
  slug: checkflow-io-task-content-summary
- name: taskDetailDto
  property_count: 25
  slug: checkflow-io-task-detail-dto
- name: taskDto
  property_count: 23
  slug: checkflow-io-task-dto
jsonld:
- class_count: 120
  name: Checkflow Io Context
  property_count: 311
  slug: checkflow-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.checkflow.io over streamable HTTP requiring OAuth; 148 tools listed.
  name: CheckFlow MCP Server
  slug: io-checkflow-mcp
modified: '2026-12-24'
name: CheckFlow
nav: Providers
network: true
overview: 'CheckFlow publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Auth API, Authentication API, Checklist API, and 19 more. Tagged areas include Checklists, Process Management, Workflows, Standard Operating Procedures, and Onboarding.


  The CheckFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CheckFlow''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 44 more developer resources.'
plans:
- name: CheckFlow Plans Pricing
  plan_count: 2
  slug: checkflow-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: CheckFlow Rate Limits
  slug: checkflow-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: CheckFlow API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 10
  slug: checkflow-io-rules
scopes:
- name: CheckFlow Scopes
  scope_count: 1
  slug: checkflow-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.28
      facet: regulatory
      mean: 15.1
      score: 57.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.23
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CheckFlow Authentication
  slug: checkflow-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: CheckFlow Domain Security
  slug: checkflow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CheckFlow Vulnerability Disclosure
  slug: checkflow-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: CheckFlow Trust Center
  slug: checkflow-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: author-a-template
  slug: checkflow-io-author-a-template
  url: https://artifacts.apis.io/checkflow-io/skills/checkflow-io-author-a-template.md
- name: run-a-checklist
  slug: checkflow-io-run-a-checklist
  url: https://artifacts.apis.io/checkflow-io/skills/checkflow-io-run-a-checklist.md
- name: subscribe-to-webhooks
  slug: checkflow-io-subscribe-to-webhooks
  url: https://artifacts.apis.io/checkflow-io/skills/checkflow-io-subscribe-to-webhooks.md
- name: sync-a-data-set
  slug: checkflow-io-sync-a-data-set
  url: https://artifacts.apis.io/checkflow-io/skills/checkflow-io-sync-a-data-set.md
slug: checkflow-io
tags:
- Checklists
- Process Management
- Workflows
- Standard Operating Procedures
- Onboarding
- Compliance
- Task Management
- MCP
- Webhook
website: https://checkflow.io/
---
