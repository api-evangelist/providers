---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 371
  human_in_the_loop: 17
  name: Oneprofile Agentic Access
  operation_count: 747
  slug: getoneprofile-ai-agentic-access
  summary_line: 747 operations · 371 acting · 17 human-in-the-loop
api_count: 1
apis:
- description: 'Accounts: every company the workspace''s tables name, with the people at it, its key facts, its tables, its org chart and what went to its people; the tables that feed it (Sources) and the merges a per'
  name: Oneprofile Accounts API
  slug: getoneprofile-ai-accounts-api
- description: 'Endpoints for the affiliate program''s own dashboard: enrolling and claiming a code, the summary, stats and activity feed, the commission ledger, and identity verification and payouts.'
  name: Oneprofile Affiliate API
  slug: getoneprofile-ai-affiliate-api
- description: 'An agent''s learnings, the one-line rules it follows on every output, and the thumbs down that teaches them: give one with what was wrong, list the ones on a subject, Undo one, and price the redo it wo'
  name: Oneprofile Agent Learnings API
  slug: getoneprofile-ai-agent-learnings-api
- description: 'Endpoints for an agent''s Preview: example rows run one at a time, and a Looks good on each. Needs work lives under agent-learnings.'
  name: Oneprofile Agent Training API
  slug: getoneprofile-ai-agent-training-api
- description: 'AI apps connected to the workspace: Claude, ChatGPT, Claude Code or any other MCP client a person signed in to Oneprofile''s MCP server with.'
  name: Oneprofile AI Apps API
  slug: getoneprofile-ai-ai-apps-api
- description: Endpoints for the org-level AI business context (company description, ideal customer profile, buyer personas, interest signals and social proof), plus domain-based generation and the reference documen
  name: Oneprofile AI Context API
  slug: getoneprofile-ai-ai-context-api
- description: Endpoints for the generic OAuth install/claim app-listings engine.
  name: Oneprofile App Listings API
  slug: getoneprofile-ai-app-listings-api
- description: 'The docked AI Assistant: its general chat about the workspace and the product, streamed as Server-Sent Events, and the one list of a person''s threads across every assistant, with pin, rename, delete a'
  name: Oneprofile Assistant API
  slug: getoneprofile-ai-assistant-api
- description: 'The messages a person keeps to send the assistant again: the ones the workspace saved and the ones that ship with the product, with save, rename, edit and delete.'
  name: Oneprofile Assistant Prompt API
  slug: getoneprofile-ai-assistant-prompt-api
- description: 'Endpoints for recording where a new workspace came from: the marketing page or campaign its signup link carried, sent once after signup.'
  name: Oneprofile Attribution API
  slug: getoneprofile-ai-attribution-api
- description: Endpoints for managing billing and subscription information.
  name: Oneprofile Billing API
  slug: getoneprofile-ai-billing-api
- description: 'The workspace''s recontact rule: how long before anyone hears from us again.'
  name: Oneprofile Contact Cooldown API
  slug: getoneprofile-ai-contact-cooldown-api
- description: Endpoints for the credit balance meter and usage reporting.
  name: Oneprofile Credits API
  slug: getoneprofile-ai-credits-api
- description: 'Endpoints for the design partner program''s customer surface: whether this workspace is a design partner, the badges its feedback has earned, and sending and reading that feedback.'
  name: Oneprofile Design Partner API
  slug: getoneprofile-ai-design-partner-api
- description: 'Endpoints for sourcing leads from the lead database: count and preview matches, land them in a table, and keep saved searches. Alongside people and company searches, leads can be sourced from buying s'
  name: Oneprofile Find Leads API
  slug: getoneprofile-ai-find-leads-api
- description: Endpoints for discovering a domain's subdomains from public certificate logs and landing the results in a table.
  name: Oneprofile Find Subdomains API
  slug: getoneprofile-ai-find-subdomains-api
- description: 'Endpoints for the signed-in user''s Google Drive connection: starting and finishing the OAuth grant, checking or dropping it, and minting the short-lived token the Google Picker needs.'
  name: Oneprofile Google Drive API
  slug: getoneprofile-ai-google-drive-api
- description: Endpoints for the Help Scout support Beacon.
  name: Oneprofile Helpscout API
  slug: getoneprofile-ai-helpscout-api
- description: 'The AI reply layer: workspace settings, drafts, and approval.'
  name: Oneprofile Inbox AI API
  slug: getoneprofile-ai-inbox-ai-api
- description: 'The unified outreach inbox: threads, replies, labels, events.'
  name: Oneprofile Inbox API
  slug: getoneprofile-ai-inbox-api
- description: Endpoints for seeing all available integration types.
  name: Oneprofile Integration Types API
  slug: getoneprofile-ai-integration-types-api
- description: Endpoints for listing, checking and deleting integrations.
  name: Oneprofile Integrations API
  slug: getoneprofile-ai-integrations-api
- description: The mcp-always-include API from Oneprofile — 6 operation(s) for mcp-always-include.
  name: Oneprofile MCP Always Include API
  slug: getoneprofile-ai-mcp-always-include-api
- description: The mcp-searchable-tool API from Oneprofile — 54 operation(s) for mcp-searchable-tool.
  name: Oneprofile MCP Searchable Tool API
  slug: getoneprofile-ai-mcp-searchable-tool-api
- description: Notification rules, per-user preferences, and the Slack connection.
  name: Oneprofile Notifications API
  slug: getoneprofile-ai-notifications-api
- description: 'The Getting started checklist: a workspace''s progress through the six steps from its first people search to its first launched sequence.'
  name: Oneprofile Onboarding API
  slug: getoneprofile-ai-onboarding-api
- description: 'The outbound agent behind a sequence: the voice it writes in, its per-message prompts, what it wrote and what people told it.'
  name: Oneprofile Outbound Agents API
  slug: getoneprofile-ai-outbound-agents-api
- description: 'The approval queue: everything waiting on a person across every sender and channel, and the workspace''s manual or automatic modes per channel.'
  name: Oneprofile Outreach API
  slug: getoneprofile-ai-outreach-api
- description: 'Endpoints for the workspace referral program: the shareable link, the friends who joined through it, and claiming a code after signup.'
  name: Oneprofile Referral API
  slug: getoneprofile-ai-referral-api
- description: Senders, connected mailboxes, tags, and the Google connect flow.
  name: Oneprofile Senders API
  slug: getoneprofile-ai-senders-api
- description: 'Sequence authoring: the graph, the table-backed audience, previews.'
  name: Oneprofile Sequences API
  slug: getoneprofile-ai-sequences-api
- description: The workspace do-not-contact list, enforced before every send.
  name: Oneprofile Suppression API
  slug: getoneprofile-ai-suppression-api
- description: 'Endpoints for the org-shared names given to the column tint palette: what this organisation calls each colour. Org-level, not per-table.'
  name: Oneprofile Table Column Color Labels API
  slug: getoneprofile-ai-table-column-color-labels-api
- description: Endpoints for table columns, formula previews, and on-demand column runs.
  name: Oneprofile Table Columns API
  slug: getoneprofile-ai-table-columns-api
- description: 'The durable audit trail of a table''s enrichment actions: configured, edited, run, cancelled, and settled cost.'
  name: Oneprofile Table Enrichment Audit Logs API
  slug: getoneprofile-ai-table-enrichment-audit-logs-api
- description: Endpoints for the enrichment action catalog, model list, presets, draft generation, and saved agents.
  name: Oneprofile Table Enrichments API
  slug: getoneprofile-ai-table-enrichments-api
- description: Server-sent change feed for a table's grid.
  name: Oneprofile Table Events API
  slug: getoneprofile-ai-table-events-api
- description: Endpoint for downloading a table's rows as CSV.
  name: Oneprofile Table Export API
  slug: getoneprofile-ai-table-export-api
- description: 'Endpoints for building a table from an uploaded CSV: upload and preview the inferred columns, commit the reviewed mapping, then poll the row load.'
  name: Oneprofile Table Imports API
  slug: getoneprofile-ai-table-imports-api
- description: 'Endpoints backing a lookup column''s setup: the connections whose records a column could read, and the identity fields one record type can be looked up by.'
  name: Oneprofile Table Integration Lookup API
  slug: getoneprofile-ai-table-integration-lookup-api
- description: Endpoints for table rows and manual cell edits.
  name: Oneprofile Table Rows API
  slug: getoneprofile-ai-table-rows-api
- description: Endpoints for observing and cancelling table recompute runs.
  name: Oneprofile Table Runs API
  slug: getoneprofile-ai-table-runs-api
- description: 'Endpoints for a table''s recurring import cadence: set it, pause it, and read the next fire times.'
  name: Oneprofile Table Schedules API
  slug: getoneprofile-ai-table-schedules-api
- description: 'Endpoints for the integration a table imports from: attach and preview it, promote imported fields into columns, and run the import on demand.'
  name: Oneprofile Table Sources API
  slug: getoneprofile-ai-table-sources-api
- description: Endpoints for saving and applying column templates.
  name: Oneprofile Table Templates API
  slug: getoneprofile-ai-table-templates-api
- description: 'Endpoints for org-shared per-column display preferences: hidden, pinned, width, and colour tint.'
  name: Oneprofile Table UI Prefs API
  slug: getoneprofile-ai-table-ui-prefs-api
- description: 'Endpoints for PER-USER table preferences: favourites and recently opened. Unlike the rest of the table surface these are personal, so two members of one organisation legitimately see different answers'
  name: Oneprofile Table User Prefs API
  slug: getoneprofile-ai-table-user-prefs-api
- description: 'Endpoints for org-shared saved table views: sort, filters, hidden columns.'
  name: Oneprofile Table Views API
  slug: getoneprofile-ai-table-views-api
- description: 'Endpoints for the webhook URL an app or a tool of your own sends records to: what can send them, make the URL, show it again, replace it, revoke it, save the app''s secrets, resume a paused feed, and r'
  name: Oneprofile Table Webhooks API
  slug: getoneprofile-ai-table-webhooks-api
- description: 'Endpoints for pushing a table''s rows out to a connected integration: list writable destinations, derive their write capabilities, and map export columns.'
  name: Oneprofile Table Writeback API
  slug: getoneprofile-ai-table-writeback-api
- description: Endpoints for creating and managing tables.
  name: Oneprofile Tables API
  slug: getoneprofile-ai-tables-api
- description: 'Granted workspace actions: what the AI Assistant proposed or applied in a conversation, the approve and dismiss decisions on each card, the workspace''s spend threshold and default grants, and the eigh'
  name: Oneprofile Workspace Actions API
  slug: getoneprofile-ai-workspace-actions-api
- description: Endpoints for creating and managing API keys.
  name: Oneprofile API Key API
  slug: getoneprofile-ai-api-key-api
- description: 'The LinkedIn channel: connecting an account to a sender, its safety limits and history, and the protocol the browser extension speaks.'
  name: Oneprofile Linked In API
  slug: getoneprofile-ai-linked-in-api
artifact_total: 124
common:
- group: other
  href: https://artifacts.apis.io/getoneprofile-ai/capabilities/getoneprofile-ai-capability-edges.yml
  title: Oneprofile Business Capability Map
  type: CapabilityMap
  url: capabilities/getoneprofile-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/getoneprofile-ai/vendors/getoneprofile-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getoneprofile-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/getoneprofile-ai/agentic-access/getoneprofile-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getoneprofile-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getoneprofile-ai/plans/getoneprofile-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getoneprofile-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getoneprofile-ai/rules/getoneprofile-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getoneprofile-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getoneprofile-ai/json-ld/getoneprofile-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getoneprofile-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getoneprofile-ai/vocabulary/getoneprofile-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getoneprofile-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getoneprofile-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getoneprofile-ai/data-model/getoneprofile-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getoneprofile-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getoneprofile-ai/changelog/getoneprofile-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getoneprofile-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/getoneprofile-ai/errors/getoneprofile-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getoneprofile-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getoneprofile-ai/conformance/getoneprofile-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getoneprofile-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getoneprofile-ai/llms/getoneprofile-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getoneprofile-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/getoneprofile-ai/a2a/getoneprofile-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getoneprofile-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getoneprofile-ai/well-known/getoneprofile-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getoneprofile-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getoneprofile-ai/hosts/getoneprofile-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getoneprofile-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getoneprofile.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.getoneprofile.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getoneprofile.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getoneprofile.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getoneprofile.ai/get-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.getoneprofile.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.getoneprofile.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getoneprofile.ai/api-reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getoneprofile.ai/
- group: auth
  href: https://artifacts.apis.io/getoneprofile-ai/authentication/getoneprofile-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getoneprofile-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getoneprofile-ai/security/getoneprofile-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getoneprofile-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getoneprofile.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getoneprofile.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getoneprofile.ai/.well-known/skills/index.json
created: '2026-11-10'
description: Oneprofile provides a platform to find, research, and book your next customers. It offers tools for lead generation, outreach, and relationship management, helping businesses discover and engage prospects efficiently. The service integrates data enrichment, contact discovery, and automated outreach to streamline sales pipelines.
image: https://framerusercontent.com/assets/67UmvoBOerKQEdjOJL8U2YfBc.png
json_schemas:
- name: AccountChartPersonReadSchema
  property_count: 10
  slug: getoneprofile-ai-account-chart-person-read-schema
- name: AccountDetailReadSchema
  property_count: 23
  slug: getoneprofile-ai-account-detail-read-schema
- name: AccountHeaderReadSchema
  property_count: 7
  slug: getoneprofile-ai-account-header-read-schema
- name: AccountOrgChartSchema
  property_count: 15
  slug: getoneprofile-ai-account-org-chart-schema
- name: AccountPersonReadSchema
  property_count: 18
  slug: getoneprofile-ai-account-person-read-schema
- name: AccountSourceReadSchema
  property_count: 18
  slug: getoneprofile-ai-account-source-read-schema
- name: AffiliatePerformanceReadSchema
  property_count: 25
  slug: getoneprofile-ai-affiliate-performance-read-schema
- name: AffiliateProfileReadSchema
  property_count: 8
  slug: getoneprofile-ai-affiliate-profile-read-schema
- name: AffiliateProgramReadSchema
  property_count: 9
  slug: getoneprofile-ai-affiliate-program-read-schema
- name: AffiliateSettingsReadSchema
  property_count: 3
  slug: getoneprofile-ai-affiliate-settings-read-schema
- name: AffiliateStatsReadSchema
  property_count: 7
  slug: getoneprofile-ai-affiliate-stats-read-schema
- name: AffiliateSummaryReadSchema
  property_count: 8
  slug: getoneprofile-ai-affiliate-summary-read-schema
- name: AgentLearningReadSchema
  property_count: 17
  slug: getoneprofile-ai-agent-learning-read-schema
- name: AiAppAnswerSchema
  property_count: 1
  slug: getoneprofile-ai-ai-app-answer-schema
- name: AiAppApproveSchema
  property_count: 2
  slug: getoneprofile-ai-ai-app-approve-schema
- name: AiAppRequestReadSchema
  property_count: 6
  slug: getoneprofile-ai-ai-app-request-read-schema
- name: AiContextDocumentReadSchema
  property_count: 18
  slug: getoneprofile-ai-ai-context-document-read-schema
- name: AiContextGenerationJobReadSchema
  property_count: 7
  slug: getoneprofile-ai-ai-context-generation-job-read-schema
- name: AiContextQaCreateSchema
  property_count: 3
  slug: getoneprofile-ai-ai-context-qa-create-schema
- name: AiContextQaEntrySchema
  property_count: 13
  slug: getoneprofile-ai-ai-context-qa-entry-schema
- name: AiContextReadSchema
  property_count: 26
  slug: getoneprofile-ai-ai-context-read-schema
- name: AiContextUpdateSchema
  property_count: 8
  slug: getoneprofile-ai-ai-context-update-schema
- name: AppListingCallbackRequestSchema
  property_count: 3
  slug: getoneprofile-ai-app-listing-callback-request-schema
- name: AppListingCallbackResponseSchema
  property_count: 1
  slug: getoneprofile-ai-app-listing-callback-response-schema
- name: AppListingConnectionConfigResponseSchema
  property_count: 1
  slug: getoneprofile-ai-app-listing-connection-config-response-schema
- name: AppListingInstallRequestSchema
  property_count: 3
  slug: getoneprofile-ai-app-listing-install-request-schema
- name: AppListingPreflightRequestSchema
  property_count: 1
  slug: getoneprofile-ai-app-listing-preflight-request-schema
- name: AssistantPromptCreateSchema
  property_count: 2
  slug: getoneprofile-ai-assistant-prompt-create-schema
- name: AssistantPromptReadSchema
  property_count: 7
  slug: getoneprofile-ai-assistant-prompt-read-schema
- name: AssistantPromptUpdateSchema
  property_count: 2
  slug: getoneprofile-ai-assistant-prompt-update-schema
- name: AssistantThreadReadSchema
  property_count: 12
  slug: getoneprofile-ai-assistant-thread-read-schema
- name: ChatAttachmentImportRequestSchema
  property_count: 3
  slug: getoneprofile-ai-chat-attachment-import-request-schema
- name: ChatAttachmentImportResponseSchema
  property_count: 8
  slug: getoneprofile-ai-chat-attachment-import-response-schema
- name: ChatAttachmentReadSchema
  property_count: 11
  slug: getoneprofile-ai-chat-attachment-read-schema
- name: ChatAttachmentRowsCountSchema
  property_count: 7
  slug: getoneprofile-ai-chat-attachment-rows-count-schema
- name: CreditPackCheckoutRequestSchema
  property_count: 3
  slug: getoneprofile-ai-credit-pack-checkout-request-schema
- name: CreditPackQuoteReadSchema
  property_count: 5
  slug: getoneprofile-ai-credit-pack-quote-read-schema
- name: CreditPricesReadSchema
  property_count: 8
  slug: getoneprofile-ai-credit-prices-read-schema
- name: LearningRequestReadSchema
  property_count: 5
  slug: getoneprofile-ai-learning-request-read-schema
- name: PaginatedResponse[AiAppReadSchema]
  property_count: 3
  slug: getoneprofile-ai-paginated-response-ai-app-read-schema
- name: PaginatedResponse[AssistantPromptReadSchema]
  property_count: 3
  slug: getoneprofile-ai-paginated-response-assistant-prompt-read-schema
- name: PaginatedResponse[ConnectInputSchema]
  property_count: 3
  slug: getoneprofile-ai-paginated-response-connect-input-schema
- name: PaginatedResponse[TrainingSessionReadSchema]
  property_count: 3
  slug: getoneprofile-ai-paginated-response-training-session-read-schema
- name: SampleRowsResponseSchema
  property_count: 5
  slug: getoneprofile-ai-sample-rows-response-schema
- name: SignupRecordReadSchema
  property_count: 1
  slug: getoneprofile-ai-signup-record-read-schema
- name: SignupSourceClaimReadSchema
  property_count: 1
  slug: getoneprofile-ai-signup-source-claim-read-schema
- name: SignupSourceClaimRequestSchema
  property_count: 4
  slug: getoneprofile-ai-signup-source-claim-request-schema
- name: SubscriptionReadSchema
  property_count: 19
  slug: getoneprofile-ai-subscription-read-schema
- name: SuccessfullyDeletedResponse
  property_count: 2
  slug: getoneprofile-ai-successfully-deleted-response
- name: SwitchPlanRedirectResponseSchema
  property_count: 2
  slug: getoneprofile-ai-switch-plan-redirect-response-schema
- name: SwitchPlanRequestSchema
  property_count: 5
  slug: getoneprofile-ai-switch-plan-request-schema
- name: ThumbsDownCreateSchema
  property_count: 3
  slug: getoneprofile-ai-thumbs-down-create-schema
- name: ThumbsDownEventReadSchema
  property_count: 22
  slug: getoneprofile-ai-thumbs-down-event-read-schema
- name: ThumbsDownReadSchema
  property_count: 10
  slug: getoneprofile-ai-thumbs-down-read-schema
- name: ThumbsDownRequestCreateSchema
  property_count: 4
  slug: getoneprofile-ai-thumbs-down-request-create-schema
- name: TrainingSessionCreateSchema
  property_count: 2
  slug: getoneprofile-ai-training-session-create-schema
- name: TrainingSessionReadSchema
  property_count: 12
  slug: getoneprofile-ai-training-session-read-schema
- name: TrainingTablePreviewRequestSchema
  property_count: 4
  slug: getoneprofile-ai-training-table-preview-request-schema
- name: TrainingTablePreviewResponseSchema
  property_count: 2
  slug: getoneprofile-ai-training-table-preview-response-schema
- name: WorkspaceChatMessageCreateSchema
  property_count: 5
  slug: getoneprofile-ai-workspace-chat-message-create-schema
jsonld:
- class_count: 120
  name: Getoneprofile Ai Context
  property_count: 253
  slug: getoneprofile-ai-context
layout: provider
modified: '2026-11-10'
name: Oneprofile
nav: Providers
network: true
overview: 'Oneprofile publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Accounts API, Affiliate API, Agent Learnings API, and 51 more. Tagged areas include Sales Outreach, AI Research, Email Automation, LinkedIn Outreach, and CRM Integration.


  The Oneprofile catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oneprofile''s developer surface includes changelog, pricing, getting-started guide, engineering blog, API reference, documentation, authentication, and 23 more developer resources.'
plans:
- name: Oneprofile Plans Pricing
  plan_count: 3
  slug: getoneprofile-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Oneprofile API Rules
  rule_count: 60
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 19
  slug: getoneprofile-ai-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 43.6
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 54
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getoneprofile-ai/getoneprofile-ai-2026-12-08T212136.png
security:
- kind: authentication
  name: Oneprofile Authentication
  slug: getoneprofile-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Oneprofile Domain Security
  slug: getoneprofile-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: getoneprofile-ai-create-and-reveal-webhook
  slug: getoneprofile-ai-create-and-reveal-webhook
  url: https://artifacts.apis.io/getoneprofile-ai/skills/getoneprofile-ai-create-and-reveal-webhook.md
- name: getoneprofile-ai-credit-pack-purchase
  slug: getoneprofile-ai-credit-pack-purchase
  url: https://artifacts.apis.io/getoneprofile-ai/skills/getoneprofile-ai-credit-pack-purchase.md
- name: getoneprofile-ai-notification-preferences
  slug: getoneprofile-ai-notification-preferences
  url: https://artifacts.apis.io/getoneprofile-ai/skills/getoneprofile-ai-notification-preferences.md
- name: getoneprofile-ai-onboarding-sync
  slug: getoneprofile-ai-onboarding-sync
  url: https://artifacts.apis.io/getoneprofile-ai/skills/getoneprofile-ai-onboarding-sync.md
slug: getoneprofile-ai
tags:
- Sales Outreach
- AI Research
- Email Automation
- LinkedIn Outreach
- CRM Integration
website: https://getoneprofile.ai/
---
