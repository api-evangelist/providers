---
access_model:
  confidence: high
  label: Paid · Free trial · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 1
  name: Smartlead Agentic Access
  operation_count: 98
  slug: smartlead-ai-agentic-access
  summary_line: 98 operations · 42 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: REST endpoints to create, list, fetch, update, schedule, pause, resume, and delete email campaigns, plus manage sequences, A/B variants, and sender account assignments inside a campaign.
  name: Smartlead Campaigns API
  slug: campaigns-api
- description: Endpoints to add leads to a campaign in bulk, fetch leads, update lead status (interested, replied, unsubscribed), search leads globally, and manage lead categories and lead lists.
  name: Smartlead Leads API
  slug: leads-api
- description: Endpoints to add, list, update, and remove sender mailboxes (SMTP, Gmail, Outlook), assign them to campaigns, and track per-account sending limits and warmup state.
  name: Smartlead Email Accounts API
  slug: email-accounts-api
- description: Endpoints for managing Smartlead's deliverability warmup engine — enabling warmup per mailbox, configuring ramp settings, and reading warmup reputation and stats.
  name: Smartlead Email Warmup API
  slug: email-warmup-api
- description: CRUD endpoints for user, client and campaign-scoped webhook subscriptions covering lead events (sent, opened, clicked, replied, bounced, unsubscribed) used to stream Smartlead activity to external sys
  name: Smartlead Webhooks API
  slug: webhooks-api
- description: Endpoints for campaign and account-level analytics — sent, open, click, reply, bounce, and unsubscribe metrics aggregated over time ranges.
  name: Smartlead Analytics API
  slug: analytics-api
- description: Endpoints for agency users to provision and manage white-labeled client accounts, mint and revoke per-client API keys, and meter usage across multiple end customers.
  name: Smartlead Client Management API
  slug: client-management-api
- baseURL: https://server.smartlead.ai/api/v1/campaigns
  baseurl_source: declared
  description: Retrieve campaign performance metrics.
  name: Smartlead Campaign Statistics API
  phrasing_intents:
  - id: getCampaignStatistics
    intent: Get a campaign's email statistics
    question: How many emails did a campaign send, open and click?
  - id: getCampaignAnalytics
    intent: Get a campaign's performance analytics
    question: How is a campaign performing over time?
  phrasing_ops: 2
  slug: smartlead-ai-campaign-statistics-api
- baseURL: https://server.smartlead.ai/api/v1/campaigns
  baseurl_source: declared
  description: Manage Smartlead email campaigns.
  name: Smartlead Campaigns API
  phrasing_intents:
  - id: getAllCampaigns
    intent: List all email campaigns
    question: Which email campaigns do I have set up?
  - id: getCampaignById
    intent: Get an email campaign
    question: What are the settings of one email campaign?
  - id: deleteCampaign
    intent: Delete an email campaign
    question: How do I permanently delete an email campaign?
  - id: createCampaign
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: updateCampaignStatus
    intent: Start, pause or stop a campaign
    question: How do I start an email campaign?
  - id: updateCampaignSettings
    intent: Update a campaign's tracking and limits
    question: How do I turn on email tracking for a campaign?
  - id: updateCampaignSchedule
    intent: Set a campaign's sending schedule
    question: How do I schedule when a campaign sends emails?
  - id: getCampaignSequences
    intent: List a campaign's email sequences
    question: What initial email and follow-up sequences are in a campaign?
  phrasing_ops: 12
  slug: smartlead-ai-campaigns-api
- description: 'SmartLead''s remote Model Context Protocol server. tools/list answers anonymously with three documentation tools (search, a read-only docs filesystem, feedback). It exposes the SmartLead documentation '
  name: SmartLead Documentation MCP Server
  slug: mcp-server
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Global analytics and reporting across all campaigns
  name: Smartlead Analytics API
  phrasing_intents:
  - id: getOverallStats
    intent: Get overall campaign statistics for a date range
    question: How did my campaigns perform overall in a given date range?
  - id: getDayWiseStats
    intent: Get daily campaign statistics for a date range
    question: How did my campaigns perform day by day over a period?
  - id: getCampaignWisePerformance
    intent: Get campaign performance statistics
    question: Which of my campaigns performed best overall?
  - id: getCampaignListAnalytics
    intent: List campaigns with basic metrics
    question: Which campaigns do I have set up?
  - id: getDayWisePositiveReplyStats
    intent: Get daily positive reply statistics
    question: How many positive replies did I get each day?
  - id: getMailboxStats
    intent: Get overall mailbox performance statistics
    question: How is my email account performing overall?
  - id: getLeadStats
    intent: Get overall lead statistics and conversion metrics
    question: What are my overall lead conversion metrics?
  - id: getCategoryWiseResponses
    intent: Get lead response statistics by category
    question: How are leads responding broken down by category?
  phrasing_ops: 8
  slug: smartlead-ai-analytics-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: User authentication and account management
  name: Smartlead Authentication API
  phrasing_intents:
  - id: getUserByApiKey
    intent: Look up a user by API key
    question: How do I find the user account tied to a given API key?
  phrasing_ops: 1
  slug: smartlead-ai-authentication-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Configure and manage email sending accounts
  name: Smartlead Email Accounts API
  phrasing_intents:
  - id: getAllEmailAccounts
    intent: List all email accounts
    question: Which email accounts have I configured for sending?
  - id: getEmailAccountById
    intent: Get an email account
    question: How do I see the settings of one email account?
  - id: updateEmailAccount
    intent: Update an email account's settings
    question: Can I change the from name or signature on an existing email account?
  - id: deleteEmailAccount
    intent: Delete an email account
    question: How do I permanently remove an email account?
  - id: addSmtpEmailAccount
    intent: Add an SMTP email account
    question: How do I add a new SMTP email account for sending?
  - id: addOauthEmailAccount
    intent: Add a Gmail or Microsoft 365 account
    question: Can I connect my Gmail or Microsoft 365 account instead of an SMTP one?
  - id: updateWarmupSettings
    intent: Update an account's warmup settings
    question: How do I ramp up an account's sending volume gradually?
  - id: getWarmupStats
    intent: Get an account's warmup progress
    question: How far along is an account's warmup?
  phrasing_ops: 10
  slug: smartlead-ai-email-accounts-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Manage leads and prospects across campaigns
  name: Smartlead Leads API
  phrasing_intents:
  - id: getCampaignLeads
    intent: List leads in a campaign
    question: How do I see every lead in a campaign?
  - id: addLeadsToCampaign
    intent: Add leads to a campaign
    question: How do I add new leads to a campaign?
  - id: deleteLeadFromCampaign
    intent: Remove a lead from a campaign
    question: How do I take a lead out of a campaign without deleting them globally?
  - id: updateLead
    intent: Update a lead's details
    question: How do I change a lead's company name or phone number?
  - id: pauseLead
    intent: Pause a lead's campaign emails
    question: How do I stop emails going to a lead temporarily?
  - id: resumeLead
    intent: Resume a paused lead
    question: How do I get a paused lead back on the campaign?
  - id: unsubscribeLeadFromCampaign
    intent: Unsubscribe a lead from one campaign
    question: How do I stop a lead from receiving emails in just one campaign?
  - id: updateLeadCategory
    intent: Label a lead with a category
    question: How do I tag a lead as Interested or Not Interested?
  phrasing_ops: 19
  slug: smartlead-ai-leads-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Unified inbox for all campaign communications
  name: Smartlead Master Inbox API
  phrasing_intents:
  - id: replyToEmailThread
    intent: Reply to a lead's email thread
    question: How do I reply to a lead's existing email conversation in a campaign?
  - id: forwardEmail
    intent: Forward an email to another address
    question: Can I forward a lead's email conversation to another person?
  - id: getSentEmails
    intent: List sent emails from the master inbox
    question: Which emails have I sent from the master inbox?
  - id: getInboxReplies
    intent: List all replies in the master inbox
    question: What replies have come in to my master inbox?
  - id: getUnreadReplies
    intent: List unread replies in the master inbox
    question: Which inbox replies are still unread?
  - id: getImportantEmails
    intent: List important emails in the master inbox
    question: Which emails have I marked as important in the master inbox?
  phrasing_ops: 6
  slug: smartlead-ai-master-inbox-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Email deliverability testing and monitoring
  name: Smartlead Smart Delivery API
  phrasing_intents:
  - id: getProviderIds
    intent: Get email provider IDs for spam tests
    question: Which email provider IDs can I use for spam placement tests?
  - id: createAutomatedTest
    intent: Create a recurring spam placement test
    question: How do I set up a spam test that runs on a schedule?
  - id: createManualTest
    intent: Run one spam placement test
    question: How do I run a single spam placement test?
  - id: listTests
    intent: List all spam placement tests
    question: Which spam placement tests have I created?
  - id: getTestDetails
    intent: Get results of a placement test
    question: What were the results of a specific spam placement test?
  - id: getTestEmailContent
    intent: Get the email used in a test
    question: What email content was sent in a placement test?
  - id: stopAutomatedTest
    intent: Stop a running automated test
    question: How do I stop a spam placement test that is running?
  - id: bulkDeleteTests
    intent: Delete several placement tests
    question: Can I delete multiple spam placement tests at once?
  phrasing_ops: 28
  slug: smartlead-ai-smart-delivery-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Automated email account provisioning marketplace
  name: Smartlead Smart Senders API
  phrasing_intents:
  - id: getVendors
    intent: List mailbox vendors with pricing
    question: Which mailbox vendors and their pricing does Smart Senders support?
  - id: searchDomain
    intent: Search available mailbox domains
    question: Which mailbox domains are still available to buy?
  - id: getDomainList
    intent: List purchased and available domains
    question: Which domains have I already purchased for Smart Senders?
  - id: placeOrder
    intent: Buy mailboxes from a vendor
    question: How do I buy mailboxes from a vendor through Smart Senders?
  - id: autoGenerateMailboxes
    intent: Generate mailboxes automatically
    question: Can I have Smart Senders generate a batch of mailboxes automatically?
  phrasing_ops: 5
  slug: smartlead-ai-smart-senders-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Utility endpoints for various operations
  name: Smartlead Utilities API
  phrasing_intents:
  - id: sendSingleEmail
    intent: Send a one-off transactional email
    question: How do I send a single email outside of a campaign?
  - id: trackEmailOpen
    intent: Record an email open
    question: How do I track when a recipient opens an email?
  - id: getCreditsStats
    intent: Check remaining credits
    question: How many credits do I have left?
  phrasing_ops: 3
  slug: smartlead-ai-utilities-api
- baseURL: https://server.smartlead.ai/api/v1
  baseurl_source: declared
  description: Configure webhooks for real-time event notifications
  name: Smartlead Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook for campaign events
    question: How do I get notified in real time when a lead opens or clicks an email?
  - id: getWebhookDetails
    intent: Get a webhook's URL and events
    question: What URL and events does a webhook currently listen for?
  - id: updateWebhook
    intent: Update a webhook's URL or events
    question: How do I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop receiving notifications for a webhook?
  phrasing_ops: 4
  slug: smartlead-ai-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Smartlead Ai Webhooks
  slug: smartlead-ai-webhooks
collections:
- collection_type: open
  name: Smartlead Campaign Statistics API
  slug: open-smartlead-ai-campaign-statistics-api
- collection_type: open
  name: Smartlead Campaign Statistics Campaigns API
  slug: open-smartlead-ai-campaigns-api
- collection_type: open
  name: Smartlead API
  slug: open-smartlead-ai
common:
- group: commercial
  href: https://artifacts.apis.io/smartlead-ai/finops/smartlead-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/smartlead-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/smartlead-ai/capabilities/smartlead-ai-capability-edges.yml
  title: Smartlead Business Capability Map
  type: CapabilityMap
  url: capabilities/smartlead-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartlead-ai/agentic-access/smartlead-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartlead-ai-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/smartlead-ai/a2a/smartlead-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/smartlead-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/smartlead-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/smartlead-ai/mcp/smartlead-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smartlead-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/smartlead-ai/mcp/smartlead-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/smartlead-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/smartlead-ai/llms/smartlead-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartlead-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/smartlead-ai/authentication/smartlead-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartlead-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/smartlead-ai/conventions/smartlead-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartlead-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/smartlead-ai/errors/smartlead-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartlead-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/smartlead-ai/rate-limits/smartlead-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartlead-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartlead-ai/plans/smartlead-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartlead-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartlead-ai/lifecycle/smartlead-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartlead-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartlead-ai/asyncapi/smartlead-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smartlead-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/smartlead-ai/data-model/smartlead-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartlead-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartlead-ai/conformance/smartlead-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartlead-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.smartlead.ai/dpa
- group: build
  href: https://artifacts.apis.io/smartlead-ai/packages/smartlead-ai-packages.yml
  title: ''
  type: Packages
  url: packages/smartlead-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/smartlead-ai/cli/smartlead-ai-cli.yml
  title: ''
  type: CLI
  url: cli/smartlead-ai-cli.yml
- group: other
  href: https://artifacts.apis.io/smartlead-ai/overlays/smartlead-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smartlead-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smartlead-ai/well-known/smartlead-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartlead-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/smartlead-ai/security/smartlead-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartlead-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartlead.ai
- group: other
  title: ''
  type: App
  url: https://app.smartlead.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.smartlead.ai/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://api.smartlead.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api.smartlead.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api.smartlead.ai/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Smartlead-Public
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.smartlead.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartlead.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.smartlead.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.smartlead.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.smartlead.ai/login
- group: operate
  title: ''
  type: Support
  url: https://help.smartlead.ai
- group: operate
  title: ''
  type: Help
  url: https://help.smartlead.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartlead.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartlead.ai/new-terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartleadhq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/smartlead_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@smartlead
- group: agent
  title: ''
  type: LlmsText
  url: https://api.smartlead.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/smartlead-ai/terms/smartlead-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartlead-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartlead-ai/privacy/smartlead-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartlead-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartlead-ai/eligibility/smartlead-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartlead-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartlead-ai/ai-preferences/smartlead-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartlead-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartlead-ai/data-license/smartlead-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartlead-ai-data-license.yml
created: '2026-05-23'
description: Smartlead is cold email infrastructure for outbound sales and lead generation, focused on inbox deliverability through unlimited mailbox rotation, automated warmup, and a unified master inbox. Smartlead publishes an OpenAPI 3.1.1 contract with 98 operations at server.smartlead.ai/api/v1 covering campaigns, sequences, leads and lead lists, sender mailboxes and warmup, the master inbox, webhooks, analytics, Smart Delivery placement testing, Smart Senders and agency client management, authenticated with an API key passed as a query parameter. It also ships an unusually forward agent surface for its size — an A2A agent card, a published Agent Skill, a remote documentation MCP server, llms.txt, and a first-party CLI — alongside a 13-event signed webhook catalog.
finops:
- has_sources: true
  method: derived
  name: Smartlead Finops
  primary_unit: credits
  service_category: ''
  slug: smartlead-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartlead-ai.png
layout: provider
mcp_servers:
- description: SmartLead operates a remote MCP server on its documentation/API host. `tools/list` answered anonymously over Streamable HTTP (SSE), so the tool set below is the server's real, live manifest with its r
  name: Smartlead MCP Server
  slug: smart-lead-api
modified: '2026-08-13'
name: Smartlead
nav: Providers
network: true
overview: 'Smartlead publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Campaign Statistics API, Campaigns API, Analytics API, and 16 more. Tagged areas include Cold Email, Outbound, Sales, Deliverability, and Email Warm-up.


  The Smartlead catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Smartlead''s developer surface includes authentication, CLI, documentation, API reference, getting-started guide, pricing, engineering blog, and 41 more developer resources.'
plans:
- name: Smartlead Plans Pricing
  plan_count: 16
  slug: smartlead-ai-plans-pricing
- name: Smartlead Price Estimates
  plan_count: 0
  slug: smartlead-ai-price-estimates
random_paper: 4
rate_limits:
- limit_count: 5
  name: Smartlead Rate Limits
  slug: smartlead-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Smartlead API Rules
  rule_count: 71
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 10
  slug: smartlead-ai-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.18
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartlead-ai/smartlead-ai-2026-06-20T194043.png
security:
- kind: authentication
  name: Smartlead Authentication
  slug: smartlead-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Smartlead Domain Security
  slug: smartlead-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Smartlead
  slug: smartlead-ai-smartlead
  url: https://artifacts.apis.io/smartlead-ai/skills/smartlead-ai-smartlead.md
slug: smartlead-ai
tags:
- Cold Email
- Outbound
- Sales
- Deliverability
- Email Warm-up
- Automation
- Sequences
- A2A
website: https://www.smartlead.ai
---
