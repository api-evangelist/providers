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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.linkedapi.io
  baseurl_source: declared
  description: 'Account endpoints that act on behalf of one connected LinkedIn account (selected by the identification-token header): execute workflows composed of actions, manage signals, poll signal events, the inb'
  name: Linked API
  slug: linked-api
- description: 'Synchronous endpoints, authenticated with the Linked API token only, that manage the Linked API account itself: subscription status and seats, connected LinkedIn accounts and connection sessions, per-'
  name: Linked API Admin API
  slug: admin-api
- description: Hosted remote MCP server (streamable HTTP) that exposes Linked API actions, signals, workflows and Admin API calls as MCP tools for Claude, ChatGPT, Cursor, VS Code and other MCP clients; also availab
  name: Linked API MCP Server
  slug: mcp-server
artifact_total: 20
asyncapis:
- description: ''
  name: Linkedapi Io Webhooks
  slug: linkedapi-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/linkedapi-io/rate-limits/linkedapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkedapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linkedapi-io/plans/linkedapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkedapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/rules/linkedapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/linkedapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/json-ld/linkedapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkedapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkedapi-io/vocabulary/linkedapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkedapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkedapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/asyncapi/linkedapi-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linkedapi-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/data-model/linkedapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkedapi-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/linkedapi-io/cli/linkedapi-io-cli.yml
  title: ''
  type: CLI
  url: cli/linkedapi-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/linkedapi-io/changelog/linkedapi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkedapi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/conventions/linkedapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkedapi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/linkedapi-io/authentication/linkedapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkedapi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/lifecycle/linkedapi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkedapi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/errors/linkedapi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkedapi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/linkedapi-io/conformance/linkedapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkedapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkedapi-io/llms/linkedapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkedapi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/linkedapi-io/mcp/linkedapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/linkedapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/linkedapi-io/mcp/linkedapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkedapi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/linkedapi-io/hosts/linkedapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkedapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/linkedapi-io/integrations/linkedapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkedapi-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/linkedapi-io/packages/linkedapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/linkedapi-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linkedapi.io
- group: build
  title: ''
  type: SDKs
  url: https://linkedapi.io/sdks/installation
- group: auth
  href: https://artifacts.apis.io/linkedapi-io/security/linkedapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkedapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkedapi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://linkedapi.io/docs/core-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://linkedapi.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://linkedapi.io/cli/getting-started
- group: company
  title: ''
  type: Blog
  url: https://linkedapi.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://linkedapi.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://linkedapi.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.linkedapi.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkedapi.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkedapi.io/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Linked-API
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://linkedapi.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://linkedapi.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://linkedapi.io/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://linkedapi.io/dpa
created: '2026-12-25'
description: Linked API is an automation API for LinkedIn operated by What the Flutter OÜ, an Estonian company. It runs each connected LinkedIn account in its own dedicated cloud browser and exposes workflows for messaging, networking, search, profile, company, post and job data extraction, Sales Navigator and Recruiter Lite actions, signals that report events such as new posts or accepted invitations, polling and webhook delivery, and an Admin API for subscription, seats, connected accounts and limits. It is available as a REST API, Node and Python SDKs, a CLI, a hosted MCP server, agent skills, and n8n and Make integrations.
image: https://linkedapi.io/opengraph-image?9446dc0193f0c12e
json_schemas:
- name: GetWorkflowsWorkflowidResponse
  property_count: 7
  slug: linkedapi-io-get-workflows-workflowid-response
- name: PostAdminAccountsGetallResponse
  property_count: 2
  slug: linkedapi-io-post-admin-accounts-getall-response
- name: PostAdminLimitsDeleteRequest
  property_count: 4
  slug: linkedapi-io-post-admin-limits-delete-request
- name: PostAdminLimitsSetRequest
  property_count: 6
  slug: linkedapi-io-post-admin-limits-set-request
- name: PostAdminSubscriptionGetseatsResponse
  property_count: 6
  slug: linkedapi-io-post-admin-subscription-getseats-response
- name: PostAdminWebhookSetResponse
  property_count: 2
  slug: linkedapi-io-post-admin-webhook-set-response
jsonld:
- class_count: 53
  name: Linkedapi Io Context
  property_count: 39
  slug: linkedapi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.linkedapi.io requiring an API key; 121 tools listed.
  name: Linked API MCP Server
  slug: linkedapi-mcp
modified: '2026-12-25'
name: Linked API
nav: Providers
network: true
overview: 'Linked API is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Linked API, and 2 more. Tagged areas include Company, LinkedIn, Automation, Sales Engagement, and Lead Generation.


  The Linked API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Linked API''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Linked API Plans Pricing
  plan_count: 3
  slug: linkedapi-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Linked API Rate Limits
  slug: linkedapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Linked API API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: linkedapi-io-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 52.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.45
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 59.5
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
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Linked API Authentication
  slug: linkedapi-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Linked API Domain Security
  slug: linkedapi-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: linkedapi-io-manage-webhooks
  slug: linkedapi-io-manage-webhooks
  url: https://artifacts.apis.io/linkedapi-io/skills/linkedapi-io-manage-webhooks.md
- name: linkedapi-io-monitor-signals
  slug: linkedapi-io-monitor-signals
  url: https://artifacts.apis.io/linkedapi-io/skills/linkedapi-io-monitor-signals.md
- name: linkedapi-io-run-workflow
  slug: linkedapi-io-run-workflow
  url: https://artifacts.apis.io/linkedapi-io/skills/linkedapi-io-run-workflow.md
slug: linkedapi-io
tags:
- Company
- LinkedIn
- Automation
- Sales Engagement
- Lead Generation
- Recruiting
- Data Extraction
- MCP
- AI Agents
- Social Media
website: https://linkedapi.io/
---
