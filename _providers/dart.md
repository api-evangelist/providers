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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Dart Agentic Access
  operation_count: 40
  slug: dart-agentic-access
  summary_line: 40 operations · 22 acting
api_count: 1
apis:
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Agent API from Dart, for agent.
  name: Dart Agent API
  slug: dart-agent-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Attachment API from Dart, for attachment.
  name: Dart Attachment API
  slug: dart-attachment-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Auth API from Dart, for auth.
  name: Dart Auth API
  slug: dart-auth-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Comment API from Dart, for comment.
  name: Dart Comment API
  slug: dart-comment-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Config API from Dart, for config.
  name: Dart Config API
  slug: dart-config-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Dartboard API from Dart, for dartboard.
  name: Dart Dartboard API
  slug: dart-dartboard-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Doc API from Dart, for doc.
  name: Dart Doc API
  slug: dart-doc-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Folder API from Dart, for folder.
  name: Dart Folder API
  slug: dart-folder-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Help center article API from Dart, for help center article.
  name: Dart Help center article API
  slug: dart-help-center-article-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Skill API from Dart, for skill.
  name: Dart Skill API
  slug: dart-skill-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Task API from Dart, for task.
  name: Dart Task API
  slug: dart-task-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The View API from Dart, for view.
  name: Dart View API
  slug: dart-view-api
- baseURL: https://app.dartai.com/api/v0/public
  baseurl_source: declared
  description: The Webhook API from Dart, for webhook.
  name: Dart Webhook API
  slug: dart-webhook-api
artifact_total: 35
asyncapis:
- description: ''
  name: Dart Webhooks
  slug: dart-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/dart/agentic-access/dart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dart-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dart/plans/dart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dart-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dart/rules/dart-rules.yml
  title: ''
  type: Spectral
  url: rules/dart-rules.yml
- group: design
  href: https://artifacts.apis.io/dart/json-ld/dart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dart-context.jsonld
- group: design
  href: https://artifacts.apis.io/dart/vocabulary/dart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dart-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dart/asyncapi/dart-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dart-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dart/data-model/dart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dart-data-model.yml
- group: build
  href: https://artifacts.apis.io/dart/cli/dart-cli.yml
  title: ''
  type: CLI
  url: cli/dart-cli.yml
- group: operate
  href: https://artifacts.apis.io/dart/changelog/dart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dart-changelog.yml
- group: design
  href: https://artifacts.apis.io/dart/conventions/dart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dart-conventions.yml
- group: design
  href: https://artifacts.apis.io/dart/lifecycle/dart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dart-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dart/errors/dart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dart/conformance/dart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dart-conformance.yml
- group: other
  href: https://artifacts.apis.io/dart/overlays/dart-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dart-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dart/llms/dart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dart-llms.txt
- group: agent
  href: https://artifacts.apis.io/dart/llms/dart-help-center-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dart-help-center-llms.txt
- group: build
  href: https://artifacts.apis.io/dart/mcp/dart-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dart-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dart/mcp/dart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dart-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dart/well-known/dart-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dart-help-security.txt
- group: agent
  href: https://artifacts.apis.io/dart/well-known/dart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dart-well-known.yml
- group: other
  href: https://artifacts.apis.io/dart/hosts/dart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dart-hosts.yml
- group: build
  href: https://artifacts.apis.io/dart/integrations/dart-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dart-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dart/vendors/dart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dart-vendors.yml
- group: build
  href: https://artifacts.apis.io/dart/packages/dart-packages.yml
  title: ''
  type: SDKs
  url: packages/dart-packages.yml
- group: build
  href: https://artifacts.apis.io/dart/packages/dart-packages.yml
  title: ''
  type: Packages
  url: packages/dart-packages.yml
- group: auth
  href: https://artifacts.apis.io/dart/scopes/dart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dart-scopes.yml
- group: auth
  href: https://artifacts.apis.io/dart/authentication/dart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dart-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dartai.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.dartai.com/api/v0/public/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.dartai.com/en/articles/9558290-api-libraries-and-cli
- group: operate
  title: ''
  type: Support
  url: https://help.dartai.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.dartai.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.dartai.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dartai.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/its-dart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dartai.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.dartai.com/security
- group: start
  title: ''
  type: Login
  url: https://app.dartai.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.dartai.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.dartai.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.dartai.com/contact-sales
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dart-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@dart-ai
- group: other
  title: ''
  type: X
  url: https://x.com/its_dart
- group: auth
  href: https://artifacts.apis.io/dart/security/dart-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dart-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dart/security/dart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dart/security/dart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dart-domain-security.yml
created: '2026-12-15'
description: Dart (dartai.com) is a Y Combinator-backed AI-native project management and work platform, billed as 'the workplace for the agent era', where teams create, manage and orchestrate AI agents alongside people with tasks, docs, sprints, roadmaps and AI planning. Dart publishes a public REST API with an OpenAPI description, API client libraries and a CLI, webhooks, an MCP server and integrations with ChatGPT, Claude, GitHub, Discord and Zapier.
image: https://www.dartai.com/_dart/assets/default-open-graph-3bee0662.png
json_schemas:
- name: PaginatedAgentList
  property_count: 5
  slug: dart-paginated-agent-list
- name: PaginatedCommentList
  property_count: 5
  slug: dart-paginated-comment-list
- name: PaginatedConciseDocList
  property_count: 5
  slug: dart-paginated-concise-doc-list
- name: PaginatedConciseTaskList
  property_count: 5
  slug: dart-paginated-concise-task-list
- name: PaginatedWebhookList
  property_count: 5
  slug: dart-paginated-webhook-list
- name: UserSpaceConfiguration
  property_count: 12
  slug: dart-user-space-configuration
jsonld:
- class_count: 75
  name: Dart Context
  property_count: 84
  slug: dart-context
layout: provider
mcp_servers:
- description: Dart operates an official hosted (remote) MCP server at https://mcp.dartai.com/mcp, documented in its help center ("Dart's MCP server is hosted online") and named in app.dartai.com/llms.txt as the ded
  name: Dart MCP Server
  slug: dart-mcp-server
modified: '2026-12-15'
name: Dart
nav: Providers
network: true
overview: 'Dart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent API, Attachment API, Auth API, and 10 more. Tagged areas include Company, Project Management, Artificial Intelligence, AI Agents, and Task Management.


  The Dart catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dart''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, engineering blog, and 41 more developer resources.'
plans:
- name: Dart Plans Pricing
  plan_count: 3
  slug: dart-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Dart Rate Limits
  slug: dart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Dart API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 10
  slug: dart-rules
scopes:
- name: Dart Scopes
  scope_count: 2
  slug: dart-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.25
  coverage:
    artifact_dirs: 31
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.4
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 81.9
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dart Authentication
  slug: dart-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Dart Domain Security
  slug: dart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dart Vulnerability Disclosure
  slug: dart-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Dart Trust Center
  slug: dart-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: dart-manage-docs
  slug: dart-manage-docs
  url: https://artifacts.apis.io/dart/skills/dart-manage-docs.md
- name: dart-manage-tasks
  slug: dart-manage-tasks
  url: https://artifacts.apis.io/dart/skills/dart-manage-tasks.md
- name: dart-register-agent-work
  slug: dart-register-agent-work
  url: https://artifacts.apis.io/dart/skills/dart-register-agent-work.md
- name: dart-subscribe-webhooks
  slug: dart-subscribe-webhooks
  url: https://artifacts.apis.io/dart/skills/dart-subscribe-webhooks.md
slug: dart
tags:
- Company
- Project Management
- Artificial Intelligence
- AI Agents
- Task Management
- Productivity
- Collaboration
website: https://www.dartai.com
---
