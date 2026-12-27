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
    mcp_registry_listing: listed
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 315
  human_in_the_loop: 13
  name: Grinfi Agentic Access
  operation_count: 534
  slug: grinfi-io-agentic-access
  summary_line: 534 operations · 315 acting · 13 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted remote MCP server (streamable HTTP) that lets Claude, ChatGPT, Codex and other MCP clients run Grinfi outreach as the signed-in user: contacts, companies, lists, automations, tasks, sender prof'
  name: Grinfi MCP
  slug: grinfi-mcp
- description: Hosted remote MCP server for managing Telegrin campaigns and leads across all eight monitored channels in plain language, protected by OAuth 2.1. Every call needs an OAuth sign-in; anonymous initializ
  name: Telegrin MCP
  slug: telegrin-mcp
- description: 'Hosted remote MCP server through which an AI agent orders a B2B lead list: it takes a brief, quotes a price per matching lead for approval and returns a verified list of people and companies. Sign-in '
  name: Lead Finder MCP
  slug: lead-finder-mcp
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Account discovery API from Grinfi, for account discovery.
  name: Grinfi Account discovery API
  slug: grinfi-io-account-discovery-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Track events and interactions on contacts and companies, such as messages sent, emails opened, and status changes.
  name: Grinfi Activities API
  slug: grinfi-io-activities-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Agents (v2) API from Grinfi, for agents (v2).
  name: Grinfi Agents (v2) API
  slug: grinfi-io-agents-v2-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: AI Agents classify incoming messages and contacts using a connected LLM. Agents have a prompt, an LLM configuration, and metrics about their classification accuracy.
  name: Grinfi AI Agents API
  slug: grinfi-io-ai-agents-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Reusable AI-driven message templates. Templates render personalized content for a given contact and sender profile, optionally calling an LLM to generate the body.
  name: Grinfi AI Templates API
  slug: grinfi-io-ai-templates-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Analytics API from Grinfi, for analytics.
  name: Grinfi Analytics API
  slug: grinfi-io-analytics-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: 'Create API keys to authenticate against the Grinfi API. Each key is a JWT token bound to your current team with a 3-year expiry. Pass the key in the `Authorization: Bearer <key>` header on every reque'
  name: Grinfi API Keys API
  slug: grinfi-io-api-keys-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The API tokens API from Grinfi, for api tokens.
  name: Grinfi API tokens API
  slug: grinfi-io-api-tokens-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Upload files (images, PDFs, documents) to your team's attachment storage. Uploaded attachments can be referenced by UUID when sending LinkedIn messages or emails via the `attachments` field in the req
  name: Grinfi Attachments API
  slug: grinfi-io-attachments-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage outreach automation sequences. Automations define multi-step workflows that send LinkedIn messages, emails, and perform other actions on a schedule. **Flow statuses:** `on` (active), `off` (pau
  name: Grinfi Automations API
  slug: grinfi-io-automations-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Billing API from Grinfi, for billing.
  name: Grinfi Billing API
  slug: grinfi-io-billing-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Block contacts and companies from being imported, enriched, or contacted. Blacklisted records are filtered out of automations, mass actions, and CSV imports.
  name: Grinfi Blacklist API
  slug: grinfi-io-blacklist-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Blocklist API from Grinfi, for blocklist.
  name: Grinfi Blocklist API
  slug: grinfi-io-blocklist-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Brains API from Grinfi, for brains.
  name: Grinfi Brains API
  slug: grinfi-io-brains-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Campaigns API from Grinfi, for campaigns.
  name: Grinfi Campaigns API
  slug: grinfi-io-campaigns-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Campaigns (v2) API from Grinfi, for campaigns (v2).
  name: Grinfi Campaigns (v2) API
  slug: grinfi-io-campaigns-v2-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Chat selection API from Grinfi, for chat selection.
  name: Grinfi Chat selection API
  slug: grinfi-io-chat-selection-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage company records in your CRM. Companies can be linked to contacts and enriched with additional data from LinkedIn.
  name: Grinfi Companies API
  slug: grinfi-io-companies-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Connector API from Grinfi, for connector.
  name: Grinfi Connector API
  slug: grinfi-io-connector-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: 'Manage your CRM contacts (leads). Search, create, update, and organize contacts across lists and pipeline stages. **Mass action types** for `PUT /leads/api/leads/mass-action`: `contact_add_tags`, `con'
  name: Grinfi Contacts API
  slug: grinfi-io-contacts-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The CRM API from Grinfi, for crm.
  name: Grinfi CRM API
  slug: grinfi-io-crm-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Extend contact and company records with custom data fields. Store any additional information relevant to your workflow. **Limits:** Maximum 100 custom fields per object type (`lead` or `company`). Fie
  name: Grinfi Custom Fields API
  slug: grinfi-io-custom-fields-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage LinkedIn import jobs. Data sources represent automated imports from LinkedIn searches, Sales Navigator, and other LinkedIn data.
  name: Grinfi Data Sources API
  slug: grinfi-io-data-sources-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Delivery targets API from Grinfi, for delivery targets.
  name: Grinfi Delivery targets API
  slug: grinfi-io-delivery-targets-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Demand probe API from Grinfi, for demand probe.
  name: Grinfi Demand probe API
  slug: grinfi-io-demand-probe-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Send and retrieve emails through your connected mailboxes. **Email types:** `inbox` (received), `outbox` (sent).
  name: Grinfi Emails API
  slug: grinfi-io-emails-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Facebook groups API from Grinfi, for facebook groups.
  name: Grinfi Facebook groups API
  slug: grinfi-io-facebook-groups-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Feed API from Grinfi, for feed.
  name: Grinfi Feed API
  slug: grinfi-io-feed-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Upload and import CSV files into your CRM, and export contacts or companies to CSV. File imports run asynchronously — upload first, then trigger import-leads or import-companies. Exports return a queu
  name: Grinfi File Operations API
  slug: grinfi-io-file-operations-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage versions of automation flows. Every flow has one or more versions; each version is an immutable snapshot of the node tree and contact sources. Activating a flow version replaces the running con
  name: Grinfi Flow Versions API
  slug: grinfi-io-flow-versions-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Follow-ups API from Grinfi, for follow-ups.
  name: Grinfi Follow Ups API
  slug: grinfi-io-follow-ups-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The History scan API from Grinfi, for history scan.
  name: Grinfi History scan API
  slug: grinfi-io-history-scan-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Lead probes API from Grinfi, for lead probes.
  name: Grinfi Lead probes API
  slug: grinfi-io-lead-probes-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Leads API from Grinfi, for leads.
  name: Grinfi Leads API
  slug: grinfi-io-leads-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage LinkedIn browser profiles used for automation. Browsers run in the cloud and execute LinkedIn actions on behalf of sender profiles.
  name: Grinfi LinkedIn Browsers API
  slug: grinfi-io-linkedin-browsers-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Send and retrieve LinkedIn messages through your connected sender profiles. **LinkedIn message types:** `connection_note`, `message`, `InMail`. **Message statuses:** `new`, `in_progress`, `done`, `fai
  name: Grinfi LinkedIn Messages API
  slug: grinfi-io-linkedin-messages-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Organize contacts into lists. Every contact must belong to a list. Use lists to segment your audience for outreach campaigns.
  name: Grinfi Lists API
  slug: grinfi-io-lists-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage email mailboxes (SMTP/IMAP, Gmail, Outlook) used for sending and receiving emails in outreach campaigns.
  name: Grinfi Mailboxes API
  slug: grinfi-io-mailboxes-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: The Messaging API from Grinfi, for messaging.
  name: Grinfi Messaging API
  slug: grinfi-io-messaging-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Add internal notes to contacts or companies for your team's reference.
  name: Grinfi Notes API
  slug: grinfi-io-notes-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Onboarding API from Grinfi, for onboarding.
  name: Grinfi Onboarding API
  slug: grinfi-io-onboarding-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: 'Define and manage pipeline stages to track where each contact stands in your sales or outreach process. **Stage categories:** `cold` (not yet contacted), `engaging` (outreach in progress), `positive` '
  name: Grinfi Pipeline API
  slug: grinfi-io-pipeline-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Reference API from Grinfi, for reference.
  name: Grinfi Reference API
  slug: grinfi-io-reference-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Sender profiles represent the LinkedIn and email accounts used to send outreach messages. Each profile links a LinkedIn browser and/or email mailbox.
  name: Grinfi Sender Profiles API
  slug: grinfi-io-sender-profiles-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Signals API from Grinfi, for signals.
  name: Grinfi Signals API
  slug: grinfi-io-signals-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Label contacts and companies with custom tags for easy filtering and segmentation.
  name: Grinfi Tags API
  slug: grinfi-io-tags-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Create and manage outreach tasks such as sending LinkedIn messages or emails. Tasks can be created manually or generated by automations. **Task types:** `linkedin_send_message`, `linkedin_send_connect
  name: Grinfi Tasks API
  slug: grinfi-io-tasks-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Manage workspaces (teams). Each team has its own contacts, automations, and sender profiles.
  name: Grinfi Teams API
  slug: grinfi-io-teams-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Tracked posts API from Grinfi, for tracked posts.
  name: Grinfi Tracked posts API
  slug: grinfi-io-tracked-posts-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: Get current authenticated user profile.
  name: Grinfi User API
  slug: grinfi-io-user-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Webhook endpoints API from Grinfi, for webhook endpoints.
  name: Grinfi Webhook endpoints API
  slug: grinfi-io-webhook-endpoints-api
- baseURL: https://leadgen.grinfi.io
  baseurl_source: declared
  description: 'Configure real-time HTTP callbacks for events in your account. Webhooks send a POST (or custom method) request to your target URL whenever a specified event occurs — such as a contact replying, being '
  name: Grinfi Webhooks API
  slug: grinfi-io-webhooks-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Workflows API from Grinfi, for workflows.
  name: Grinfi Workflows API
  slug: grinfi-io-workflows-api
- baseURL: https://tg.grinfi.io
  baseurl_source: declared
  description: The Workspace API from Grinfi, for workspace.
  name: Grinfi Workspace API
  slug: grinfi-io-workspace-api
artifact_total: 85
asyncapis:
- description: ''
  name: Grinfi Io Webhooks
  slug: grinfi-io-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.grinfi.io/
- group: operate
  href: https://artifacts.apis.io/grinfi-io/rate-limits/grinfi-io-telegrin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grinfi-io-telegrin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grinfi-io/plans/grinfi-io-telegrin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grinfi-io-telegrin-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/grinfi-io/plans/grinfi-io-lead-finder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grinfi-io-lead-finder-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/grinfi-io/llms/grinfi-io-telegrin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grinfi-io-telegrin-llms.txt
- group: agent
  href: https://artifacts.apis.io/grinfi-io/agentic-access/grinfi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grinfi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/grinfi-io/rate-limits/grinfi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grinfi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grinfi-io/plans/grinfi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grinfi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/rules/grinfi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/grinfi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/json-ld/grinfi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grinfi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/grinfi-io/vocabulary/grinfi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grinfi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grinfi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/asyncapi/grinfi-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/grinfi-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/data-model/grinfi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grinfi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/conventions/grinfi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/grinfi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/conventions/grinfi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grinfi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/grinfi-io/scopes/grinfi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grinfi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/errors/grinfi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grinfi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grinfi-io/conformance/grinfi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grinfi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grinfi-io/llms/grinfi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grinfi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/grinfi-io/mcp/grinfi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/grinfi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/grinfi-io/mcp/grinfi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grinfi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/grinfi-io/well-known/grinfi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grinfi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/grinfi-io/hosts/grinfi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/grinfi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/grinfi-io/integrations/grinfi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/grinfi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/grinfi-io/vendors/grinfi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/grinfi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/grinfi-io/packages/grinfi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/grinfi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/grinfi-io/packages/grinfi-io-packages.yml
  title: ''
  type: Packages
  url: packages/grinfi-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.grinfi.io/hc/grinfi/articles/1783965297-how-to-setup-api-call
- group: auth
  href: https://artifacts.apis.io/grinfi-io/authentication/grinfi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grinfi-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://grinfi.io/
- group: auth
  href: https://artifacts.apis.io/grinfi-io/security/grinfi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grinfi-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.grinfi.io/en/
- group: docs
  title: ''
  type: APIReference
  url: https://api.grinfi.io/
- group: company
  title: ''
  type: Blog
  url: https://grinfi.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://grinfi.io/#pricing
- group: commercial
  title: Telegrin pricing
  type: Pricing
  url: https://grinfi.io/telegrin/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.grinfi.io/
- group: start
  title: ''
  type: SignUp
  url: https://leadgen.grinfi.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grinfi.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grinfi.io/legal/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://grinfi.io/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://grinfi.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://grinfi.io/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://grinfi.io/legal/privacy
created: '2026-12-24'
description: 'Grinfi (Grinfi OÜ, Tallinn, Estonia) makes B2B lead generation software: Grinfi, a LinkedIn and email outreach automation platform with a CRM, shared inbox and AI personalization; Telegrin, which finds people showing buying intent on Telegram, Threads, LinkedIn, Reddit, X, Bluesky, Hacker News and job boards; and Lead Finder, which builds verified lead lists ordered by an AI agent. Grinfi and Telegrin each publish a REST API with an OpenAPI contract, and all three products run a hosted, OAuth-protected remote MCP server for Claude, ChatGPT, Codex and other MCP clients. The MCP registry listed the company as Grinfi Lead Finder.'
image: https://grinfi.io/images/logo.svg
json_schemas:
- name: company
  property_count: 26
  slug: grinfi-io-company
- name: CreateAgentDto
  property_count: 21
  slug: grinfi-io-create-agent-dto
- name: CreateBrainPersonaDto
  property_count: 10
  slug: grinfi-io-create-brain-persona-dto
- name: CreateCampaignDto
  property_count: 9
  slug: grinfi-io-create-campaign-dto
- name: CreateSetupDto
  property_count: 89
  slug: grinfi-io-create-setup-dto
- name: flow-node
  property_count: 9
  slug: grinfi-io-flow-node
- name: lead
  property_count: 47
  slug: grinfi-io-lead
- name: linkedin-conversation
  property_count: 19
  slug: grinfi-io-linkedin-conversation
- name: linkedin-message
  property_count: 23
  slug: grinfi-io-linkedin-message
- name: PublicCampaignDto
  property_count: 45
  slug: grinfi-io-public-campaign-dto
- name: task
  property_count: 30
  slug: grinfi-io-task
- name: UpdateBrainPersonaDto
  property_count: 9
  slug: grinfi-io-update-brain-persona-dto
jsonld:
- class_count: 120
  name: Grinfi Io Context
  property_count: 373
  slug: grinfi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.grinfi.io requiring OAuth.
  name: Grinfi MCP servers
  slug: grinfi-mcp-servers
modified: '2026-12-24'
name: Grinfi
nav: Providers
network: true
overview: 'Grinfi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Account discovery API, Activities API, Agents (v2) API, and 54 more. Tagged areas include Company, Lead Generation, Sales Automation, LinkedIn, and Email Outreach.


  The Grinfi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Grinfi''s developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, support, and 38 more developer resources.'
plans:
- name: Grinfi Lead Finder Plans Pricing
  plan_count: 1
  slug: grinfi-io-lead-finder-plans-pricing
- name: Grinfi Plans Pricing
  plan_count: 3
  slug: grinfi-io-plans-pricing
- name: Grinfi Telegrin Plans Pricing
  plan_count: 3
  slug: grinfi-io-telegrin-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Grinfi Rate Limits
  slug: grinfi-io-rate-limits
- limit_count: 3
  name: Grinfi Telegrin Rate Limits
  slug: grinfi-io-telegrin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Grinfi API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 13
  slug: grinfi-io-rules
scopes:
- name: Grinfi Scopes
  scope_count: 2
  slug: grinfi-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 48.1
      total: 54
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Grinfi Authentication
  slug: grinfi-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Grinfi Domain Security
  slug: grinfi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: grinfi-io-enroll-contact-in-automation
  slug: grinfi-io-enroll-contact-in-automation
  url: https://artifacts.apis.io/grinfi-io/skills/grinfi-io-enroll-contact-in-automation.md
- name: grinfi-io-telegrin-crm-sync
  slug: grinfi-io-telegrin-crm-sync
  url: https://artifacts.apis.io/grinfi-io/skills/grinfi-io-telegrin-crm-sync.md
- name: grinfi-io-triage-linkedin-inbox
  slug: grinfi-io-triage-linkedin-inbox
  url: https://artifacts.apis.io/grinfi-io/skills/grinfi-io-triage-linkedin-inbox.md
slug: grinfi-io
tags:
- Company
- Lead Generation
- Sales Automation
- LinkedIn
- Email Outreach
- CRM
- Intent Data
- MCP
- B2B
website: https://grinfi.io/
---
