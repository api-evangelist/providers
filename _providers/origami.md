---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 149
  human_in_the_loop: 9
  name: Origami Agentic Access
  operation_count: 265
  slug: origami-agentic-access
  summary_line: 265 operations · 149 acting · 9 human-in-the-loop
api_count: 5
apis:
- description: Origami's hosted Model Context Protocol server over Streamable HTTP. Claude and ChatGPT connect by signing in to Origami; Claude Code, Cursor, Codex, Grok Bot and other MCP clients connect with an og_
  name: Origami MCP Server
  slug: mcp-server
- description: 'HTTP API for watching and steering Origami Autopilot: status, the latest night''s run, plays and why each exists, queued starts and pauses, approvals, to-dos, daily budget, knowledge and never-contact '
  name: Origami Autopilot API
  slug: autopilot-api
- baseURL: https://origami.chat/api/v3
  baseurl_source: declared
  description: 'Org account state: plan, capabilities, credit balance.'
  name: Origami Account API
  slug: origami-account-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: Create, list, and archive AI workers (a.k.a. agents).
  name: Origami Agents API
  slug: origami-agents-api
- baseURL: https://origami.chat/api/v1
  baseurl_source: declared
  description: Poll async batch progress and retrieve results.
  name: Origami Batches API
  slug: origami-batches-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: 'First-class outreach campaigns: list, get, read people + stats, create + edit (agentic), launch/pause/resume, delete.'
  name: Origami Campaigns API
  slug: origami-campaigns-api
- baseURL: https://origami.chat/api/v3
  baseurl_source: declared
  description: 'People and companies across every campaign: stages, stage history, notes, merges'
  name: Origami Contacts API
  slug: origami-contacts-api
- baseURL: https://origami.chat/api/v3
  baseurl_source: declared
  description: The content API from Origami, for content.
  name: Origami Content API
  slug: origami-content-api
- baseURL: https://origami.chat/api/v1
  baseurl_source: declared
  description: Check your organization's credit balance.
  name: Origami Credits API
  slug: origami-credits-api
- baseURL: https://origami.chat/api/v3
  baseurl_source: declared
  description: Shared async Job resource
  name: Origami Jobs API
  slug: origami-jobs-api
- baseURL: https://origami.chat/api/v3
  baseurl_source: declared
  description: Lists, columns, rows, searches, enrichment
  name: Origami Leads API
  slug: origami-leads-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: 'Projects (child orgs) under the parent org: list, get, create, update, delete. Managed from the parent; the `x-origami-project` header is ignored on these paths.'
  name: Origami Projects API
  slug: origami-projects-api
- baseURL: https://origami.chat/api/v1
  baseurl_source: declared
  description: Insert rows and trigger enrichment.
  name: Origami Rows API
  slug: origami-rows-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: Send prompts to an agent, poll status, and cancel.
  name: Origami Runs API
  slug: origami-runs-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: 'Recurring agents (cron): CRUD, enable/disable, trigger, run history.'
  name: Origami Scheduled agents API
  slug: origami-scheduled-agents-api
- baseURL: https://origami.chat/api/v3
  baseurl_source: declared
  description: 'Campaigns: the linear send recipe'
  name: Origami Send API
  slug: origami-send-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: 'The org''s connected sending-account roster (email + LinkedIn): stable ids, channel, provider source, DFY provenance.'
  name: Origami Senders API
  slug: origami-senders-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: Read per-recipient sequences (with steps inline), stop and delete them. Content edits go through the agentic campaign edit.
  name: Origami Sequences API
  slug: origami-sequences-api
- baseURL: https://origami.chat/api/v1
  baseurl_source: declared
  description: List tables and read row data.
  name: Origami Tables API
  slug: origami-tables-api
- baseURL: https://origami.chat/api/v2
  baseurl_source: declared
  description: Workspaces, tables, columns, rows, cells, enrichment runs, and documents.
  name: Origami Workspace API
  slug: origami-workspace-api
artifact_total: 48
asyncapis:
- description: ''
  name: Origami Webhooks
  slug: origami-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/origami/agentic-access/origami-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/origami-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/origami/rate-limits/origami-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/origami-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/origami/plans/origami-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/origami-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/origami/rules/origami-rules.yml
  title: ''
  type: Spectral
  url: rules/origami-rules.yml
- group: design
  href: https://artifacts.apis.io/origami/json-ld/origami-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/origami-context.jsonld
- group: design
  href: https://artifacts.apis.io/origami/vocabulary/origami-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/origami-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/origami/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/origami/asyncapi/origami-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/origami-webhooks.yml
- group: design
  href: https://artifacts.apis.io/origami/data-model/origami-data-model.yml
  title: ''
  type: DataModel
  url: data-model/origami-data-model.yml
- group: operate
  href: https://artifacts.apis.io/origami/changelog/origami-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/origami-changelog.yml
- group: design
  href: https://artifacts.apis.io/origami/conventions/origami-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/origami-conventions.yml
- group: design
  href: https://artifacts.apis.io/origami/conventions/origami-conventions.yml
  title: ''
  type: Conventions
  url: conventions/origami-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.origami.chat/index.md
- group: design
  href: https://artifacts.apis.io/origami/lifecycle/origami-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/origami-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/origami/errors/origami-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/origami-problem-types.yml
- group: design
  href: https://artifacts.apis.io/origami/conformance/origami-conformance.yml
  title: ''
  type: Conformance
  url: conformance/origami-conformance.yml
- group: agent
  href: https://artifacts.apis.io/origami/llms/origami-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/origami-llms.txt
- group: other
  href: https://artifacts.apis.io/origami/a2a/origami-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/origami-a2a.yml
- group: build
  href: https://artifacts.apis.io/origami/mcp/origami-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/origami-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/origami/well-known/origami-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/origami-well-known.yml
- group: other
  href: https://artifacts.apis.io/origami/hosts/origami-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/origami-hosts.yml
- group: build
  href: https://artifacts.apis.io/origami/integrations/origami-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/origami-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/origami/vendors/origami-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/origami-vendors.yml
- group: auth
  href: https://artifacts.apis.io/origami/authentication/origami-authentication.yml
  title: ''
  type: Authentication
  url: authentication/origami-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://origami.chat/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.origami.chat/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.origami.chat/v3/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.origami.chat/v3/quickstart
- group: company
  title: ''
  type: Blog
  url: https://origami.chat/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://origami.chat/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://origami.chat/pricing
- group: start
  title: ''
  type: SignUp
  url: https://origami.chat/sign-up
- group: start
  title: ''
  type: Login
  url: https://origami.chat/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://origami.chat/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://origami.chat/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.origami.chat/
- group: operate
  title: ''
  type: Support
  url: https://origami.chat/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Origami-Agents
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.origami.chat/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://origami.chat/llms.txt
- group: auth
  href: https://artifacts.apis.io/origami/security/origami-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origami-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://origami.chat/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://origami.chat/dpa
created: '2026-12-23'
description: 'Origami (Origami Agents, San Francisco, Y Combinator-backed, founded 2024) is an AI prospecting and outbound platform: customers describe an ideal customer in plain English and Origami''s AI agents search live web sources, enrich and verify contacts, write outreach and run LinkedIn and email sequences. Developers drive it through the v3 REST API at origami.chat/api/v3 (Leads, Send, Contacts, Content, Account and asynchronous Jobs), signed Standard Webhooks, the Autopilot API, published agent skills, and a hosted Streamable HTTP MCP server at origami.chat/mcp that exposes the API operations as tools; the older v2 Agent API and v1 Data API remain available.'
image: https://origami.chat/og-image.png
json_schemas:
- name: BatchCreated
  property_count: 2
  slug: origami-batch-created
- name: Batch
  property_count: 12
  slug: origami-batch
- name: Campaign
  property_count: 14
  slug: origami-campaign
- name: CampaignTransition
  property_count: 7
  slug: origami-campaign-transition
- name: CreateAgentRequest
  property_count: 7
  slug: origami-create-agent-request
- name: Credits
  property_count: 2
  slug: origami-credits
- name: InsertRowsRequest
  property_count: 3
  slug: origami-insert-rows-request
- name: Job
  property_count: 19
  slug: origami-job
- name: RowsResponse
  property_count: 5
  slug: origami-rows-response
- name: Run
  property_count: 19
  slug: origami-run
- name: ScheduledAgent
  property_count: 18
  slug: origami-scheduled-agent
- name: Table
  property_count: 12
  slug: origami-table
jsonld:
- class_count: 61
  name: Origami Context
  property_count: 200
  slug: origami-context
layout: provider
mcp_servers:
- description: Remote MCP server at origami.chat over HTTP requiring OAuth; 225 tools listed.
  name: Origami MCP
  slug: origami
modified: '2026-12-23'
name: Origami
nav: Providers
network: true
overview: 'Origami publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Agents API, Batches API, and 17 more. Tagged areas include Company, Sales Intelligence, Lead Generation, Outbound Sales, and Data Enrichment.


  The Origami catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Origami''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Origami Plans Pricing
  plan_count: 4
  slug: origami-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: Origami Rate Limits
  slug: origami-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Origami API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 11
  slug: origami-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.69
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 79.9
    developer_ergonomics: 53.5
    discoverability: 80.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Origami Authentication
  slug: origami-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Origami Domain Security
  slug: origami-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 7
skills:
- name: origami-account
  slug: origami-account
  url: https://artifacts.apis.io/origami/skills/origami-account.md
- name: origami
  slug: origami-api-v3
  url: https://artifacts.apis.io/origami/skills/origami-api-v3.md
- name: origami-autopilot
  slug: origami-autopilot
  url: https://artifacts.apis.io/origami/skills/origami-autopilot.md
- name: origami-contacts
  slug: origami-contacts
  url: https://artifacts.apis.io/origami/skills/origami-contacts.md
- name: origami-leads
  slug: origami-leads
  url: https://artifacts.apis.io/origami/skills/origami-leads.md
- name: origami-send
  slug: origami-send
  url: https://artifacts.apis.io/origami/skills/origami-send.md
- name: origami-setup
  slug: origami-setup
  url: https://artifacts.apis.io/origami/skills/origami-setup.md
slug: origami
tags:
- Company
- Sales Intelligence
- Lead Generation
- Outbound Sales
- Data Enrichment
- AI Agents
- Sales Engagement
- MCP
- Webhook
website: https://origami.chat/
---
