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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 74.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 2
  name: Furnace Agentic Access
  operation_count: 102
  slug: getfurnace-io-agentic-access
  summary_line: 102 operations · 65 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted remote MCP server over Streamable HTTP that lets AI clients such as Claude, ChatGPT, Cursor, VS Code and Claude Code manage a Furnace workspace: build and launch campaigns, add and enroll leads'
  name: Furnace MCP Server
  slug: furnace-mcp-server
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: List, create, and revoke account API keys. Create returns the secret once.
  name: Furnace API keys API
  slug: getfurnace-io-api-keys-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: List, add, and remove blocked email addresses or domain hosts. A domain entry matches the exact host only (`example.com` → `*@example.com`, not subdomains).
  name: Furnace Block list API
  slug: getfurnace-io-block-list-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Read and mutate campaigns that belong to the authenticated account.
  name: Furnace Campaigns API
  slug: getfurnace-io-campaigns-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Tell the Furnace team about a tool that failed or one you need.
  name: Furnace Feedback API
  slug: getfurnace-io-feedback-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Read, validate, and update campaign flow graphs.
  name: Furnace Flow API
  slug: getfurnace-io-flow-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: List and triage inbox threads, read messages, send replies and forwards, manage message jobs, out-of-office state, lead replacement, and thread tags.
  name: Furnace Inbox API
  slug: getfurnace-io-inbox-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Create and poll asynchronous bulk jobs (import, add/remove, pause/resume).
  name: Furnace Jobs API
  slug: getfurnace-io-jobs-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Inspect and extend required lead-field mappings derived from the campaign flow.
  name: Furnace Lead fields API
  slug: getfurnace-io-lead-fields-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: The Lead Lists API from Furnace, for lead lists.
  name: Furnace Lead Lists API
  slug: getfurnace-io-lead-lists-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Manage campaign leads, including single-row upserts and bulk imports.
  name: Furnace Leads API
  slug: getfurnace-io-leads-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Read your personas and mailboxes (with each mailbox's role and persona), manage mailbox tags, and keep secret password fields out of responses.
  name: Furnace Mailboxes API
  slug: getfurnace-io-mailboxes-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Service metadata endpoints.
  name: Furnace Meta API
  slug: getfurnace-io-meta-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Account-scoped people explorer and profile updates.
  name: Furnace People API
  slug: getfurnace-io-people-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Read daily and aggregate campaign performance statistics.
  name: Furnace Stats API
  slug: getfurnace-io-stats-api
- baseURL: https://api.getfurnace.io
  baseurl_source: declared
  description: Read and update account webhook URL, signing secret, and enabled events.
  name: Furnace Webhooks API
  slug: getfurnace-io-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Getfurnace Io Webhook Catalog
  slug: getfurnace-io-webhook-catalog
common:
- group: agent
  href: https://artifacts.apis.io/getfurnace-io/agentic-access/getfurnace-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getfurnace-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getfurnace-io/rate-limits/getfurnace-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getfurnace-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getfurnace-io/plans/getfurnace-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfurnace-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/rules/getfurnace-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getfurnace-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/json-ld/getfurnace-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getfurnace-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/getfurnace-io/vocabulary/getfurnace-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getfurnace-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getfurnace-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/asyncapi/getfurnace-io-webhook-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/getfurnace-io-webhook-catalog.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/data-model/getfurnace-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getfurnace-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getfurnace-io/changelog/getfurnace-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getfurnace-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/conventions/getfurnace-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getfurnace-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/conventions/getfurnace-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getfurnace-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getfurnace-io/scopes/getfurnace-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getfurnace-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/getfurnace-io/lifecycle/getfurnace-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/getfurnace-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/lifecycle/getfurnace-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getfurnace-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/errors/getfurnace-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getfurnace-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getfurnace-io/conformance/getfurnace-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getfurnace-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getfurnace-io/llms/getfurnace-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfurnace-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/getfurnace-io/llms/getfurnace-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfurnace-io-llms.txt
- group: build
  href: https://artifacts.apis.io/getfurnace-io/mcp/getfurnace-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getfurnace-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getfurnace-io/mcp/getfurnace-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getfurnace-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getfurnace-io/well-known/getfurnace-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getfurnace-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getfurnace-io/hosts/getfurnace-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getfurnace-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getfurnace-io/integrations/getfurnace-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getfurnace-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getfurnace-io/vendors/getfurnace-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getfurnace-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getfurnace-io/authentication/getfurnace-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getfurnace-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getfurnace-io/security/getfurnace-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfurnace-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getfurnace.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.getfurnace.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.getfurnace.io/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.getfurnace.io/docs/guides/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.getfurnace.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getfurnace.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.getfurnace.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.getfurnace.io/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getfurnace.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getfurnace.io/terms
- group: start
  title: ''
  type: Login
  url: https://app.getfurnace.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/furnace-gtm
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getfurnace.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.getfurnace.io/privacy
created: '2026-12-25'
description: 'Furnace is a cold email platform for B2B teams where the customer writes the emails and Furnace runs the sending: it buys and sets up sending domains, provisions and warms mailboxes, monitors deliverability, replaces burned mailboxes and builds verified lead lists. Developers work with it through the Furnace Client API, an account-scoped REST API for campaigns, flows, leads, people, lead lists, mailboxes, inbox threads, block list, stats, webhooks and API keys, and through a hosted remote MCP server that lets Claude, ChatGPT, Cursor and other AI clients operate a Furnace workspace over OAuth. The site is also served at getfurnace.tech.'
image: https://getfurnace.tech/opengraph-image?9f24e52022c4a1aa
json_schemas:
- name: CampaignCreate
  property_count: 13
  slug: getfurnace-io-campaign-create
- name: CampaignUpdate
  property_count: 16
  slug: getfurnace-io-campaign-update
- name: FlowUpdate
  property_count: 2
  slug: getfurnace-io-flow-update
- name: ImportJobCreate
  property_count: 16
  slug: getfurnace-io-import-job-create
- name: LeadCreate
  property_count: 13
  slug: getfurnace-io-lead-create
- name: ReplyRequest
  property_count: 9
  slug: getfurnace-io-reply-request
jsonld:
- class_count: 120
  name: Getfurnace Io Context
  property_count: 280
  slug: getfurnace-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getfurnace.io over streamable HTTP requiring OAuth; 18 tools listed.
  name: Furnace MCP Server
  slug: furnace-mcp-server
modified: '2026-12-25'
name: Furnace
nav: Providers
network: true
overview: 'Furnace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API keys API, Block list API, Campaigns API, and 13 more. Tagged areas include Company, Cold Email, Email Deliverability, Sales Engagement, and Outbound Sales.


  The Furnace catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Furnace''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Furnace Plans Pricing
  plan_count: 4
  slug: getfurnace-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Furnace Rate Limits
  slug: getfurnace-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Furnace API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 14
  slug: getfurnace-io-rules
scopes:
- name: Furnace Scopes
  scope_count: 1
  slug: getfurnace-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 59.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.93
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Furnace Authentication
  slug: getfurnace-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Furnace Domain Security
  slug: getfurnace-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: handle-replies
  slug: getfurnace-io-handle-replies
  url: https://artifacts.apis.io/getfurnace-io/skills/getfurnace-io-handle-replies.md
- name: import-leads
  slug: getfurnace-io-import-leads
  url: https://artifacts.apis.io/getfurnace-io/skills/getfurnace-io-import-leads.md
- name: launch-campaign
  slug: getfurnace-io-launch-campaign
  url: https://artifacts.apis.io/getfurnace-io/skills/getfurnace-io-launch-campaign.md
slug: getfurnace-io
tags:
- Company
- Cold Email
- Email Deliverability
- Sales Engagement
- Outbound Sales
- Lead Generation
- MCP
- Webhook
website: https://www.getfurnace.io/
---
