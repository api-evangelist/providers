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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 522
  human_in_the_loop: 13
  name: SendSeven GmbH Agentic Access
  operation_count: 943
  slug: sendseven-com-agentic-access
  summary_line: 943 operations · 522 acting · 13 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Get AI-powered reply suggestions for conversations based on context and message history.
  name: SendSeven GmbH Agent Suggestions API
  slug: sendseven-com-agent-suggestions-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: 'Beta. Create and manage Conversational Agents: persona, instructions, skills, knowledge sources, handoff rules, test console and turn audit log.'
  name: SendSeven GmbH AI Agents API
  slug: sendseven-com-ai-agents-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The AI Answers API from SendSeven GmbH — 3 operation(s) for ai answers.
  name: SendSeven GmbH AI Answers API
  slug: sendseven-com-ai-answers-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Beta. Manage the skills library for Conversational Agents. Every content change creates an immutable version; import skills in bulk.
  name: SendSeven GmbH AI Skills API
  slug: sendseven-com-ai-skills-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure channel-health and delivery alerts and manage alert notification settings and history.
  name: SendSeven GmbH Alerts API
  slug: sendseven-com-alerts-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Access messaging analytics, conversation metrics, and channel performance data.
  name: SendSeven GmbH Analytics API
  slug: sendseven-com-analytics-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and manage scoped API tokens for programmatic access to the SendSeven API.
  name: SendSeven GmbH API Tokens API
  slug: sendseven-com-api-tokens-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Upload, retrieve, and manage file attachments (images, documents, videos, audio) for messages.
  name: SendSeven GmbH Attachments API
  slug: sendseven-com-attachments-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Retrieve audit and activity events for API requests and user actions.
  name: SendSeven GmbH Audit Log API
  slug: sendseven-com-audit-log-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure automated workflows and message routing rules triggered by events.
  name: SendSeven GmbH Automation API
  slug: sendseven-com-automation-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Monitor and manage email bounces, complaints, and delivery failures.
  name: SendSeven GmbH Bounce Handling API
  slug: sendseven-com-bounce-handling-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and manage messaging campaigns for WhatsApp, SMS, and other channels. Schedule sends and track delivery.
  name: SendSeven GmbH Campaigns API
  slug: sendseven-com-campaigns-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage pre-saved quick reply templates for agents. Supports personal and shared responses with shortcut triggers.
  name: SendSeven GmbH Canned Responses API
  slug: sendseven-com-canned-responses-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Connect new messaging channels (WhatsApp, Telegram, Instagram, etc.) via guided setup wizards with token-based authentication.
  name: SendSeven GmbH Channel Connect API
  slug: sendseven-com-channel-connect-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage connected messaging channels (WhatsApp, Telegram, Messenger, Instagram, SMS, Email). View capabilities, profiles, and configuration.
  name: SendSeven GmbH Channels API
  slug: sendseven-com-channels-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The Chat Translation API from SendSeven GmbH — 3 operation(s) for chat translation.
  name: SendSeven GmbH Chat Translation API
  slug: sendseven-com-chat-translation-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure automated rules that reply to or act on incoming social comments.
  name: SendSeven GmbH Comment Rules API
  slug: sendseven-com-comment-rules-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage inbound social comments (Facebook, Instagram) and send public or private replies.
  name: SendSeven GmbH Comments API
  slug: sendseven-com-comments-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage your organization's profile information displayed to customers across channels.
  name: SendSeven GmbH Company Profile API
  slug: sendseven-com-company-profile-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Perform bulk operations on contacts such as batch tagging, deletion, and export.
  name: SendSeven GmbH Contact Bulk Actions API
  slug: sendseven-com-contact-bulk-actions-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The Contact Tokens API from SendSeven GmbH — 3 operation(s) for contact tokens.
  name: SendSeven GmbH Contact Tokens API
  slug: sendseven-com-contact-tokens-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The Contact Verification API from SendSeven GmbH — 9 operation(s) for contact verification.
  name: SendSeven GmbH Contact Verification API
  slug: sendseven-com-contact-verification-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create, update, search, and manage customer contacts across all channels. Supports tags, custom fields, and subscription management.
  name: SendSeven GmbH Contacts API
  slug: sendseven-com-contacts-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The Context Endpoints API from SendSeven GmbH — 4 operation(s) for context endpoints.
  name: SendSeven GmbH Context Endpoints API
  slug: sendseven-com-context-endpoints-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage customer conversations across all channels. Assign agents, close/reopen, and track conversation state.
  name: SendSeven GmbH Conversations API
  slug: sendseven-com-conversations-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Define and manage custom data fields for contacts to store business-specific information.
  name: SendSeven GmbH Custom Fields API
  slug: sendseven-com-custom-fields-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and manage custom conversation inboxes with filtered views and per-user access control.
  name: SendSeven GmbH Custom Inboxes API
  slug: sendseven-com-custom-inboxes-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage double opt-in confirmation flows for email and messaging subscriptions.
  name: SendSeven GmbH Double Opt-In API
  slug: sendseven-com-double-opt-in-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and customize confirmation message templates for double opt-in flows.
  name: SendSeven GmbH Double Opt-In Templates API
  slug: sendseven-com-double-opt-in-templates-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create, schedule, and send email marketing campaigns using layout templates and content blocks. Track opens and clicks.
  name: SendSeven GmbH Email Campaigns API
  slug: sendseven-com-email-campaigns-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Test and validate email server connections (SMTP/IMAP) for email integrations.
  name: SendSeven GmbH Email Connections API
  slug: sendseven-com-email-connections-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage email-specific contact data including subscription preferences and email addresses.
  name: SendSeven GmbH Email Contacts API
  slug: sendseven-com-email-contacts-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and edit email content blocks that populate layout template slots for campaigns.
  name: SendSeven GmbH Email Contents API
  slug: sendseven-com-email-contents-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Connect email providers (SendGrid, Mailgun, SMTP/IMAP, Gmail) for sending and receiving emails.
  name: SendSeven GmbH Email Integrations API
  slug: sendseven-com-email-integrations-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage connected email mailboxes used for sending and receiving email conversations.
  name: SendSeven GmbH Email Mailboxes API
  slug: sendseven-com-email-mailboxes-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage email delivery provider configurations and DNS verification for custom domains.
  name: SendSeven GmbH Email Providers API
  slug: sendseven-com-email-providers-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure email-specific settings including sender defaults, reply-to addresses, and footer preferences.
  name: SendSeven GmbH Email Settings API
  slug: sendseven-com-email-settings-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and manage HTML email signatures appended to outgoing emails.
  name: SendSeven GmbH Email Signatures API
  slug: sendseven-com-email-signatures-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Design and manage reusable MJML-based email templates with configurable content slots for campaigns.
  name: SendSeven GmbH Email Templates API
  slug: sendseven-com-email-templates-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage FAQ entries in the knowledge base for AI-powered customer self-service.
  name: SendSeven GmbH FAQ Management API
  slug: sendseven-com-faq-management-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The FAQ Migration API from SendSeven GmbH — 3 operation(s) for faq migration.
  name: SendSeven GmbH FAQ Migration API
  slug: sendseven-com-faq-migration-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Build and execute visual automation flows. Triggers, multi-channel sends, conditions, delays, tag updates, tracked links, and webhook nodes. Start runs via API or from contact profiles.
  name: SendSeven GmbH Flows API
  slug: sendseven-com-flows-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage the HubSpot integration including contact sync, segments, and embedded cards.
  name: SendSeven GmbH HubSpot Integration API
  slug: sendseven-com-hubspot-integration-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage third-party integration connections and their configuration.
  name: SendSeven GmbH Integrations API
  slug: sendseven-com-integrations-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Invite new team members to your tenant with role-based access control.
  name: SendSeven GmbH Invitations API
  slug: sendseven-com-invitations-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: View and download billing invoices, payment history, and usage breakdowns.
  name: SendSeven GmbH Invoices API
  slug: sendseven-com-invoices-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The KB Corrections API from SendSeven GmbH — 7 operation(s) for kb corrections.
  name: SendSeven GmbH KB Corrections API
  slug: sendseven-com-kb-corrections-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Organize knowledge base articles into folders for structured AI retrieval.
  name: SendSeven GmbH KB Folders API
  slug: sendseven-com-kb-folders-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The KB Health API from SendSeven GmbH — 1 operation(s) for kb health.
  name: SendSeven GmbH KB Health API
  slug: sendseven-com-kb-health-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage knowledge base articles, website crawls, and FAQ entries used by the AI assistant for answering customer queries.
  name: SendSeven GmbH Knowledge Base API
  slug: sendseven-com-knowledge-base-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The Knowledge Base Learning API from SendSeven GmbH — 4 operation(s) for knowledge base learning.
  name: SendSeven GmbH Knowledge Base Learning API
  slug: sendseven-com-knowledge-base-learning-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Track link clicks in messages and campaigns with per-recipient analytics.
  name: SendSeven GmbH Link Tracking API
  slug: sendseven-com-link-tracking-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure link tracking behavior including custom domains and tracking pixel settings.
  name: SendSeven GmbH Link Tracking Settings API
  slug: sendseven-com-link-tracking-settings-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create and manage contact lists for targeted campaign sends and audience segmentation.
  name: SendSeven GmbH Lists API
  slug: sendseven-com-lists-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Embeddable live chat widget for websites. Manage widget configuration, appearance, and visitor conversations.
  name: SendSeven GmbH Live Chat API
  slug: sendseven-com-live-chat-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The Media Gallery API from SendSeven GmbH — 4 operation(s) for media gallery.
  name: SendSeven GmbH Media Gallery API
  slug: sendseven-com-media-gallery-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Send and receive messages across all channels (WhatsApp, Telegram, SMS, Email, Instagram, Messenger). Supports text, media, interactive messages, reactions, and contact cards.
  name: SendSeven GmbH Messages API
  slug: sendseven-com-messages-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Add internal notes to conversations visible only to team members, not sent to the customer.
  name: SendSeven GmbH Notes API
  slug: sendseven-com-notes-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Register and manage OAuth2 client applications for third-party integrations with SendSeven.
  name: SendSeven GmbH OAuth2 Apps API
  slug: sendseven-com-oauth2-apps-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Customer-service and team reports for a timeframe, workspace reporting settings and PDF export.
  name: SendSeven GmbH Reporting API
  slug: sendseven-com-reporting-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage RBAC roles, permissions, and scope assignments for team members and API tokens.
  name: SendSeven GmbH Roles & Permissions API
  slug: sendseven-com-roles-permissions-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Save and reuse interactive message templates (button menus, list menus) across conversations.
  name: SendSeven GmbH Saved Interactive Messages API
  slug: sendseven-com-saved-interactive-messages-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Schedule one-off and recurring messages. Birthday reminders, anniversaries, cron-style recurring sends with audience filters across all channels.
  name: SendSeven GmbH Scheduler API
  slug: sendseven-com-scheduler-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage SMS provisioning, sender verification, and account balance.
  name: SendSeven GmbH SMS API
  slug: sendseven-com-sms-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create, schedule, and manage social media posts across connected channels.
  name: SendSeven GmbH Social Posts API
  slug: sendseven-com-social-posts-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage contact subscription preferences across channels including opt-in/opt-out status.
  name: SendSeven GmbH Subscriptions API
  slug: sendseven-com-subscriptions-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create color-coded tags and apply them to contacts and conversations for organization and filtering.
  name: SendSeven GmbH Tags API
  slug: sendseven-com-tags-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure tenant-level email settings including sending defaults and delivery preferences.
  name: SendSeven GmbH Tenant Email Settings API
  slug: sendseven-com-tenant-email-settings-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage tenant (workspace) settings, branding, and multi-tenant configuration.
  name: SendSeven GmbH Tenants API
  slug: sendseven-com-tenants-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Public-facing unsubscribe endpoints for one-click email and messaging opt-out.
  name: SendSeven GmbH Unsubscribe API
  slug: sendseven-com-unsubscribe-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage which team members can access specific custom inboxes.
  name: SendSeven GmbH User Inbox Access API
  slug: sendseven-com-user-inbox-access-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Manage team member profiles, preferences, chat nicknames, and notification settings.
  name: SendSeven GmbH Users API
  slug: sendseven-com-users-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure HTTPS webhook endpoints to receive real-time event notifications (messages, conversations, contacts).
  name: SendSeven GmbH Webhooks API
  slug: sendseven-com-webhooks-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The WhatsApp Catalogue API from SendSeven GmbH — 7 operation(s) for whatsapp catalogue.
  name: SendSeven GmbH WhatsApp Catalogue API
  slug: sendseven-com-whatsapp-catalogue-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: The WhatsApp Flows API from SendSeven GmbH — 29 operation(s) for whatsapp flows.
  name: SendSeven GmbH WhatsApp Flows API
  slug: sendseven-com-whatsapp-flows-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Create, sync, preview, and send WhatsApp Business API message templates. Manage variable mappings and template translations.
  name: SendSeven GmbH WhatsApp Templates API
  slug: sendseven-com-whatsapp-templates-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: Configure embeddable website widgets for live chat, newsletter signup, and customer engagement.
  name: SendSeven GmbH Widgets API
  slug: sendseven-com-widgets-api
- baseURL: https://api.sendseven.com
  baseurl_source: declared
  description: WhatsApp Business API management including business profile, phone number settings, and platform-specific features.
  name: SendSeven GmbH Whats App API
  slug: sendseven-com-whats-app-api
- description: Official hosted remote Model Context Protocol server for SendSeven (Streamable HTTP with OAuth sign-in, no API token required) that lets AI agents read and reply to conversations, message contacts acr
  name: SendSeven MCP Server
  slug: sendseven-com-mcp-server
artifact_total: 451
asyncapis:
- description: ''
  name: Sendseven Com Webhooks
  slug: sendseven-com-webhooks
common:
- group: build
  href: https://artifacts.apis.io/sendseven-com/packages/sendseven-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sendseven-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sendseven-com/packages/sendseven-com-packages.yml
  title: ''
  type: Packages
  url: packages/sendseven-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sendseven-com/integrations/sendseven-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sendseven-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sendseven-com/capabilities/sendseven-com-capability-edges.yml
  title: SendSeven GmbH Business Capability Map
  type: CapabilityMap
  url: capabilities/sendseven-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendseven-com/agentic-access/sendseven-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendseven-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sendseven-com/rate-limits/sendseven-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendseven-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendseven-com/plans/sendseven-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendseven-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/rules/sendseven-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sendseven-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/json-ld/sendseven-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendseven-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendseven-com/vocabulary/sendseven-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendseven-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendseven-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/asyncapi/sendseven-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendseven-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/data-model/sendseven-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendseven-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/conventions/sendseven-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendseven-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/conventions/sendseven-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendseven-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sendseven-com/security/sendseven-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sendseven-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendseven-com/authentication/sendseven-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendseven-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/errors/sendseven-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendseven-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendseven-com/conformance/sendseven-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendseven-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendseven-com/llms/sendseven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendseven-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendseven-com/well-known/sendseven-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendseven-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sendseven-com/well-known/sendseven-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendseven-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendseven-com/hosts/sendseven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendseven-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendseven-com/vendors/sendseven-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendseven-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sendseven.com/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SendSeven-GmbH
- group: auth
  href: https://artifacts.apis.io/sendseven-com/security/sendseven-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendseven-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendseven-com/security/sendseven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendseven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendseven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sendseven.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.sendseven.com/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sendseven.com/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://sendseven.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://sendseven.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendseven.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendseven.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://sendseven.com/en/contact
created: '2026-11-24'
description: SendSeven GmbH provides a unified messaging platform enabling businesses to send and receive messages across channels such as WhatsApp, Telegram, SMS, Email, and more. Based in Augsburg, Germany, the company emphasizes developer‑first APIs, GDPR‑compliant data handling, AI‑powered agents, and transparent pricing. It serves a global customer base with features like unified inbox, AI assistants, team chat, and extensive integration options.
image: https://sendseven.com/og-images/og-home-v5-en.png
json_schemas:
- name: AbsenceCreate
  property_count: 11
  slug: sendseven-com-absence-create
- name: AccountInsightsResponse
  property_count: 8
  slug: sendseven-com-account-insights-response
- name: AddContactToListRequest
  property_count: 5
  slug: sendseven-com-add-contact-to-list-request
- name: AgentBuilderGenerateRequest
  property_count: 13
  slug: sendseven-com-agent-builder-generate-request
- name: AgentCreate
  property_count: 31
  slug: sendseven-com-agent-create
- name: AgentResponse
  property_count: 42
  slug: sendseven-com-agent-response
- name: AgentSuggestionResponse
  property_count: 9
  slug: sendseven-com-agent-suggestion-response
- name: AgentTestResponse
  property_count: 22
  slug: sendseven-com-agent-test-response
- name: AgentTurnResponse
  property_count: 32
  slug: sendseven-com-agent-turn-response
- name: AgentUpdate
  property_count: 28
  slug: sendseven-com-agent-update
- name: AIAnswerEventListResponse
  property_count: 2
  slug: sendseven-com-aianswer-event-list-response
- name: AIAnswerEventResponse
  property_count: 22
  slug: sendseven-com-aianswer-event-response
- name: AIAnswerRateRequest
  property_count: 5
  slug: sendseven-com-aianswer-rate-request
- name: AIAnswerRateResponse
  property_count: 6
  slug: sendseven-com-aianswer-rate-response
- name: AIReportResponse
  property_count: 10
  slug: sendseven-com-aireport-response
- name: AlertDestinationCreate
  property_count: 4
  slug: sendseven-com-alert-destination-create
- name: AlertDestinationResponse
  property_count: 15
  slug: sendseven-com-alert-destination-response
- name: AlertSettingsBody
  property_count: 5
  slug: sendseven-com-alert-settings-body
- name: AlertSettingsLayeredResponse
  property_count: 8
  slug: sendseven-com-alert-settings-layered-response
- name: AlertSettingsResponse
  property_count: 9
  slug: sendseven-com-alert-settings-response
- name: ApiTokenCreate
  property_count: 5
  slug: sendseven-com-api-token-create
- name: ApiTokenCreated
  property_count: 9
  slug: sendseven-com-api-token-created
- name: ApiTokenRegenerate
  property_count: 3
  slug: sendseven-com-api-token-regenerate
- name: ApiTokenResponse
  property_count: 9
  slug: sendseven-com-api-token-response
- name: ApiTokenUpdate
  property_count: 5
  slug: sendseven-com-api-token-update
- name: AttachmentResponse
  property_count: 5
  slug: sendseven-com-app-schemas-attachment-schema-attachment-response
- name: CampaignUnsubscribesResponse
  property_count: 5
  slug: sendseven-com-app-schemas-campaign-schema-campaign-unsubscribes-response
- name: EmailSettingsResponse
  property_count: 10
  slug: sendseven-com-app-schemas-email-settings-schema-email-settings-response
- name: ArchivedEmailProviderResponse
  property_count: 13
  slug: sendseven-com-archived-email-provider-response
- name: AttachmentAISummary
  property_count: 11
  slug: sendseven-com-attachment-aisummary
- name: AttachmentFromUrlRequest
  property_count: 2
  slug: sendseven-com-attachment-from-url-request
- name: AttachmentSummaryActionResponse
  property_count: 3
  slug: sendseven-com-attachment-summary-action-response
- name: AttachmentUploadResponse
  property_count: 8
  slug: sendseven-com-attachment-upload-response
- name: AttachmentUrlResponse
  property_count: 2
  slug: sendseven-com-attachment-url-response
- name: AutomationBotCreate
  property_count: 59
  slug: sendseven-com-automation-bot-create
- name: AvailabilitySettingsResponse
  property_count: 20
  slug: sendseven-com-availability-settings-response
- name: AvailabilitySettingsUpdate
  property_count: 14
  slug: sendseven-com-availability-settings-update
- name: AvailableEventsResponse
  property_count: 2
  slug: sendseven-com-available-events-response
- name: AvailableNumbersListResponse
  property_count: 3
  slug: sendseven-com-available-numbers-list-response
- name: AvailableScopesResponse
  property_count: 2
  slug: sendseven-com-available-scopes-response
- name: AvailableTokenScopesResponse
  property_count: 3
  slug: sendseven-com-available-token-scopes-response
- name: BalanceResponse
  property_count: 14
  slug: sendseven-com-balance-response
- name: Body_import_email_contacts_api_v1_email_contacts_import_post
  property_count: 16
  slug: sendseven-com-body-import-email-contacts-api-v1-email-contacts-import-post
- name: BounceAnalyticsResponse
  property_count: 8
  slug: sendseven-com-bounce-analytics-response
- name: BounceSuppressionListResponse
  property_count: 4
  slug: sendseven-com-bounce-suppression-list-response
- name: BulkActionExecuteRequest
  property_count: 3
  slug: sendseven-com-bulk-action-execute-request
- name: BulkActionExecuteResponse
  property_count: 3
  slug: sendseven-com-bulk-action-execute-response
- name: BulkActionPreviewRequest
  property_count: 2
  slug: sendseven-com-bulk-action-preview-request
- name: BulkActionPreviewResponse
  property_count: 4
  slug: sendseven-com-bulk-action-preview-response
- name: BulkActionStatusResponse
  property_count: 11
  slug: sendseven-com-bulk-action-status-response
- name: BulkActionUndoResponse
  property_count: 4
  slug: sendseven-com-bulk-action-undo-response
- name: BulkMoveResponse
  property_count: 5
  slug: sendseven-com-bulk-move-response
- name: BulkSuppressRequest
  property_count: 2
  slug: sendseven-com-bulk-suppress-request
- name: BulkSuppressResponse
  property_count: 3
  slug: sendseven-com-bulk-suppress-response
- name: CampaignCreate
  property_count: 25
  slug: sendseven-com-campaign-create
- name: CampaignPerformanceResponse
  property_count: 22
  slug: sendseven-com-campaign-performance-response
- name: CampaignRecipientItem
  property_count: 10
  slug: sendseven-com-campaign-recipient-item
- name: CampaignResponse
  property_count: 47
  slug: sendseven-com-campaign-response
- name: CampaignUpdate
  property_count: 24
  slug: sendseven-com-campaign-update
- name: CannedResponseCreate
  property_count: 5
  slug: sendseven-com-canned-response-create
- name: CannedResponseListResponse
  property_count: 2
  slug: sendseven-com-canned-response-list-response
- name: CannedResponseResponse
  property_count: 10
  slug: sendseven-com-canned-response-response
- name: CannedResponseUpdate
  property_count: 5
  slug: sendseven-com-canned-response-update
- name: CatalogueConnectRequest
  property_count: 4
  slug: sendseven-com-catalogue-connect-request
- name: CatalogueConnectResponse
  property_count: 4
  slug: sendseven-com-catalogue-connect-response
- name: CatalogueStatusResponse
  property_count: 9
  slug: sendseven-com-catalogue-status-response
- name: ChannelConnectDelegateRequest
  property_count: 5
  slug: sendseven-com-channel-connect-delegate-request
- name: ChannelConnectDelegateResponse
  property_count: 6
  slug: sendseven-com-channel-connect-delegate-response
- name: ChannelConnectTokenCreate
  property_count: 9
  slug: sendseven-com-channel-connect-token-create
- name: ChannelConnectTokenCreatedResponse
  property_count: 23
  slug: sendseven-com-channel-connect-token-created-response
- name: ChannelConnectTokenResponse
  property_count: 21
  slug: sendseven-com-channel-connect-token-response
- name: ChannelResponse
  property_count: 27
  slug: sendseven-com-channel-response
- name: CoexistenceStatusResponse
  property_count: 14
  slug: sendseven-com-coexistence-status-response
- name: CommentAndPrivateReplyRequest
  property_count: 6
  slug: sendseven-com-comment-and-private-reply-request
- name: CommentAndPrivateReplyResponse
  property_count: 5
  slug: sendseven-com-comment-and-private-reply-response
- name: CompanyProfileResponse
  property_count: 14
  slug: sendseven-com-company-profile-response
- name: CompanyProfileUpdate
  property_count: 12
  slug: sendseven-com-company-profile-update
- name: ComplianceFooterValidationResponse
  property_count: 4
  slug: sendseven-com-compliance-footer-validation-response
- name: ConfigureWebhooksResponse
  property_count: 4
  slug: sendseven-com-configure-webhooks-response
- name: ContactCreate
  property_count: 12
  slug: sendseven-com-contact-create
- name: ContactExportStatusResponse
  property_count: 15
  slug: sendseven-com-contact-export-status-response
- name: ContactMergeSuggestionResponse
  property_count: 14
  slug: sendseven-com-contact-merge-suggestion-response
- name: ContactMethodCreate
  property_count: 8
  slug: sendseven-com-contact-method-create
- name: ContactNoteListResponse
  property_count: 2
  slug: sendseven-com-contact-note-list-response
- name: ContactNoteResponse
  property_count: 9
  slug: sendseven-com-contact-note-response
- name: ContactPinStatus
  property_count: 5
  slug: sendseven-com-contact-pin-status
- name: ContactResponse
  property_count: 30
  slug: sendseven-com-contact-response
- name: ContactTokenCreate
  property_count: 9
  slug: sendseven-com-contact-token-create
- name: ContactTokenResponse
  property_count: 11
  slug: sendseven-com-contact-token-response
- name: ContactTokenRevokeResponse
  property_count: 3
  slug: sendseven-com-contact-token-revoke-response
- name: ContactUpdate
  property_count: 10
  slug: sendseven-com-contact-update
- name: ContextEndpointCreate
  property_count: 6
  slug: sendseven-com-context-endpoint-create
- name: ContextEndpointResponse
  property_count: 12
  slug: sendseven-com-context-endpoint-response
- name: ContextEndpointTestResponse
  property_count: 4
  slug: sendseven-com-context-endpoint-test-response
- name: ContextEndpointUpdate
  property_count: 6
  slug: sendseven-com-context-endpoint-update
- name: ContextEndpointWithSecretResponse
  property_count: 13
  slug: sendseven-com-context-endpoint-with-secret-response
- name: ConversationResponse
  property_count: 51
  slug: sendseven-com-conversation-response
- name: ConversationStatsResponse
  property_count: 10
  slug: sendseven-com-conversation-stats-response
- name: CrawlJobStatusResponse
  property_count: 29
  slug: sendseven-com-crawl-job-status-response
- name: CrawlPreviewResponse
  property_count: 13
  slug: sendseven-com-crawl-preview-response
- name: CreateFlowRequest
  property_count: 21
  slug: sendseven-com-create-flow-request
- name: CreateScheduledRuleRequest
  property_count: 12
  slug: sendseven-com-create-scheduled-rule-request
- name: CreateScheduledSendRequest
  property_count: 8
  slug: sendseven-com-create-scheduled-send-request
- name: CreateTrackedLinkRequest
  property_count: 8
  slug: sendseven-com-create-tracked-link-request
- name: CreateWaFlowRequest
  property_count: 9
  slug: sendseven-com-create-wa-flow-request
- name: CsvSniffResponse
  property_count: 4
  slug: sendseven-com-csv-sniff-response
- name: CurrentUserResponse
  property_count: 30
  slug: sendseven-com-current-user-response
- name: CustomFieldDefinitionCreate
  property_count: 15
  slug: sendseven-com-custom-field-definition-create
- name: CustomFieldDefinitionResponse
  property_count: 19
  slug: sendseven-com-custom-field-definition-response
- name: CustomFieldDefinitionUpdate
  property_count: 13
  slug: sendseven-com-custom-field-definition-update
- name: CustomFieldKeyReferencesResponse
  property_count: 4
  slug: sendseven-com-custom-field-key-references-response
- name: CustomFieldTypeChangeRequest
  property_count: 5
  slug: sendseven-com-custom-field-type-change-request
- name: CustomFieldTypeChangeResult
  property_count: 22
  slug: sendseven-com-custom-field-type-change-result
- name: CustomerServiceReport
  property_count: 17
  slug: sendseven-com-customer-service-report
- name: DashboardMetricsResponse
  property_count: 18
  slug: sendseven-com-dashboard-metrics-response
- name: DataSourceCreate
  property_count: 8
  slug: sendseven-com-data-source-create
- name: DeleteResponse
  property_count: 3
  slug: sendseven-com-delete-response
- name: DocumentMoveResponse
  property_count: 13
  slug: sendseven-com-document-move-response
- name: DoubleOptInSendRequest
  property_count: 5
  slug: sendseven-com-double-opt-in-send-request
- name: DoubleOptInTemplateCopyRequest
  property_count: 4
  slug: sendseven-com-double-opt-in-template-copy-request
- name: DoubleOptInTemplateCreate
  property_count: 7
  slug: sendseven-com-double-opt-in-template-create
- name: DoubleOptInTemplateResponse
  property_count: 11
  slug: sendseven-com-double-opt-in-template-response
- name: DoubleOptInTemplateUpdate
  property_count: 6
  slug: sendseven-com-double-opt-in-template-update
- name: EmailCampaignAnalyticsResponse
  property_count: 23
  slug: sendseven-com-email-campaign-analytics-response
- name: EmailCampaignCreate
  property_count: 21
  slug: sendseven-com-email-campaign-create
- name: EmailCampaignResponse
  property_count: 38
  slug: sendseven-com-email-campaign-response
- name: EmailCampaignUpdate
  property_count: 19
  slug: sendseven-com-email-campaign-update
- name: EmailComposeRequest
  property_count: 12
  slug: sendseven-com-email-compose-request
- name: EmailConnectionListResponse
  property_count: 2
  slug: sendseven-com-email-connection-list-response
- name: EmailConnectionResponse
  property_count: 27
  slug: sendseven-com-email-connection-response
- name: EmailContactResponse
  property_count: 13
  slug: sendseven-com-email-contact-response
- name: EmailContactUpdate
  property_count: 5
  slug: sendseven-com-email-contact-update
- name: EmailContentCreate
  property_count: 20
  slug: sendseven-com-email-content-create
- name: EmailContentPreviewResponse
  property_count: 5
  slug: sendseven-com-email-content-preview-response
- name: EmailContentRenderRequest
  property_count: 3
  slug: sendseven-com-email-content-render-request
- name: EmailContentRenderResponse
  property_count: 6
  slug: sendseven-com-email-content-render-response
- name: EmailContentResponse
  property_count: 31
  slug: sendseven-com-email-content-response
- name: EmailContentUpdate
  property_count: 15
  slug: sendseven-com-email-content-update
- name: EmailForwardRequest
  property_count: 14
  slug: sendseven-com-email-forward-request
- name: EmailIntegrationCreate
  property_count: 17
  slug: sendseven-com-email-integration-create
- name: EmailIntegrationResponse
  property_count: 36
  slug: sendseven-com-email-integration-response
- name: EmailIntegrationUpdate
  property_count: 16
  slug: sendseven-com-email-integration-update
- name: EmailLayoutPreviewResponse
  property_count: 2
  slug: sendseven-com-email-layout-preview-response
- name: EmailLayoutTemplateCreate
  property_count: 7
  slug: sendseven-com-email-layout-template-create
- name: EmailLayoutTemplateListResponse
  property_count: 12
  slug: sendseven-com-email-layout-template-list-response
- name: EmailLayoutTemplateResponse
  property_count: 15
  slug: sendseven-com-email-layout-template-response
- name: EmailLayoutTemplateUpdate
  property_count: 7
  slug: sendseven-com-email-layout-template-update
- name: EmailMailboxCreate
  property_count: 11
  slug: sendseven-com-email-mailbox-create
- name: EmailMailboxListResponse
  property_count: 2
  slug: sendseven-com-email-mailbox-list-response
- name: EmailMailboxResponse
  property_count: 19
  slug: sendseven-com-email-mailbox-response
- name: EmailMailboxUpdate
  property_count: 10
  slug: sendseven-com-email-mailbox-update
- name: EmailProviderConfigCreate
  property_count: 6
  slug: sendseven-com-email-provider-config-create
- name: EmailProviderConfigResponse
  property_count: 13
  slug: sendseven-com-email-provider-config-response
- name: EmailReplyRequest
  property_count: 15
  slug: sendseven-com-email-reply-request
- name: EmailSettingsResetResponse
  property_count: 1
  slug: sendseven-com-email-settings-reset-response
- name: EmailSettingsUpdate
  property_count: 7
  slug: sendseven-com-email-settings-update
- name: EmailTrackingConsentItem
  property_count: 6
  slug: sendseven-com-email-tracking-consent-item
- name: EstimateResponse
  property_count: 10
  slug: sendseven-com-estimate-response
- name: FAQEntryRevisionListResponse
  property_count: 2
  slug: sendseven-com-faqentry-revision-list-response
- name: FAQEntryRevisionResponse
  property_count: 17
  slug: sendseven-com-faqentry-revision-response
- name: FAQItemCreate
  property_count: 7
  slug: sendseven-com-faqitem-create
- name: FAQItemResponse
  property_count: 31
  slug: sendseven-com-faqitem-response
- name: FAQItemUpdate
  property_count: 6
  slug: sendseven-com-faqitem-update
- name: FAQMigrationEstimateResponse
  property_count: 12
  slug: sendseven-com-faqmigration-estimate-response
- name: FAQMigrationStartRequest
  property_count: 7
  slug: sendseven-com-faqmigration-start-request
- name: FAQMigrationStartResponse
  property_count: 10
  slug: sendseven-com-faqmigration-start-response
- name: FAQMigrationStatusResponse
  property_count: 16
  slug: sendseven-com-faqmigration-status-response
- name: FeatureAvailabilityResponse
  property_count: 18
  slug: sendseven-com-feature-availability-response
- name: FlowDetailsResponse
  property_count: 9
  slug: sendseven-com-flow-details-response
- name: FlowSendTranslationContext
  property_count: 6
  slug: sendseven-com-flow-send-translation-context
- name: FolderRecrawlRequest
  property_count: 5
  slug: sendseven-com-folder-recrawl-request
- name: GenerateRequest
  property_count: 5
  slug: sendseven-com-generate-request
- name: HubSpotContactSyncFilterModel
  property_count: 6
  slug: sendseven-com-hub-spot-contact-sync-filter-model
- name: HubSpotPropertyCreate
  property_count: 5
  slug: sendseven-com-hub-spot-property-create
- name: HubSpotSegmentCreate
  property_count: 6
  slug: sendseven-com-hub-spot-segment-create
- name: HubSpotSegmentResponse
  property_count: 11
  slug: sendseven-com-hub-spot-segment-response
- name: HubSpotSettingsUpdate
  property_count: 6
  slug: sendseven-com-hub-spot-settings-update
- name: HubSpotStatusResponse
  property_count: 17
  slug: sendseven-com-hub-spot-status-response
- name: ImportJobStartResponse
  property_count: 4
  slug: sendseven-com-import-job-start-response
- name: ImportJobStatusResponse
  property_count: 17
  slug: sendseven-com-import-job-status-response
- name: InboxCreate
  property_count: 16
  slug: sendseven-com-inbox-create
- name: InboxListResponse
  property_count: 1
  slug: sendseven-com-inbox-list-response
- name: InboxOut
  property_count: 20
  slug: sendseven-com-inbox-out
- name: InboxUpdate
  property_count: 16
  slug: sendseven-com-inbox-update
- name: InboxUsersUpdate
  property_count: 1
  slug: sendseven-com-inbox-users-update
- name: IntegrationCatalogResponse
  property_count: 1
  slug: sendseven-com-integration-catalog-response
- name: InvitationAcceptRequest
  property_count: 2
  slug: sendseven-com-invitation-accept-request
- name: InvitationAcceptResponse
  property_count: 4
  slug: sendseven-com-invitation-accept-response
- name: InvitationCreate
  property_count: 5
  slug: sendseven-com-invitation-create
- name: InvitationResponse
  property_count: 16
  slug: sendseven-com-invitation-response
- name: InvitationUpdate
  property_count: 3
  slug: sendseven-com-invitation-update
- name: InvoiceDetailResponse
  property_count: 15
  slug: sendseven-com-invoice-detail-response
- name: InvoicePreviewResponse
  property_count: 14
  slug: sendseven-com-invoice-preview-response
- name: JobResponse
  property_count: 12
  slug: sendseven-com-job-response
- name: KBCorrectionApprove
  property_count: 2
  slug: sendseven-com-kbcorrection-approve
- name: KBCorrectionCreate
  property_count: 6
  slug: sendseven-com-kbcorrection-create
- name: KBCorrectionListResponse
  property_count: 2
  slug: sendseven-com-kbcorrection-list-response
- name: KBCorrectionResponse
  property_count: 27
  slug: sendseven-com-kbcorrection-response
- name: KBFolderResponse
  property_count: 14
  slug: sendseven-com-kbfolder-response
- name: KBFolderTreeResponse
  property_count: 4
  slug: sendseven-com-kbfolder-tree-response
- name: KBFolderUpdate
  property_count: 4
  slug: sendseven-com-kbfolder-update
- name: KBHealthResponse
  property_count: 8
  slug: sendseven-com-kbhealth-response
- name: KnowledgeBaseDocumentResponse
  property_count: 15
  slug: sendseven-com-knowledge-base-document-response
- name: LearningRunCreate
  property_count: 5
  slug: sendseven-com-learning-run-create
- name: LinkAnalyticsResponse
  property_count: 14
  slug: sendseven-com-link-analytics-response
- name: LinkOutboundProviderRequest
  property_count: 1
  slug: sendseven-com-link-outbound-provider-request
- name: LinkOutboundProviderResponse
  property_count: 3
  slug: sendseven-com-link-outbound-provider-response
- name: LinkPerformanceSummaryResponse
  property_count: 10
  slug: sendseven-com-link-performance-summary-response
- name: LinkTrackingSettingsResponse
  property_count: 2
  slug: sendseven-com-link-tracking-settings-response
- name: LinkTrackingSettingsUpdate
  property_count: 2
  slug: sendseven-com-link-tracking-settings-update
- name: ListCreate
  property_count: 11
  slug: sendseven-com-list-create
- name: ListResponse
  property_count: 18
  slug: sendseven-com-list-response
- name: ListUpdate
  property_count: 10
  slug: sendseven-com-list-update
- name: LiveChatAgentAssignRequest
  property_count: 1
  slug: sendseven-com-live-chat-agent-assign-request
- name: LiveChatEndResponse
  property_count: 3
  slug: sendseven-com-live-chat-end-response
- name: LiveChatMessageSendResponse
  property_count: 3
  slug: sendseven-com-live-chat-message-send-response
- name: LiveChatMessageSend
  property_count: 2
  slug: sendseven-com-live-chat-message-send
- name: LiveChatSessionResponse
  property_count: 10
  slug: sendseven-com-live-chat-session-response
- name: LowBalanceThresholdUpdateRequest
  property_count: 1
  slug: sendseven-com-low-balance-threshold-update-request
- name: ManagedFAQDetailResponse
  property_count: 10
  slug: sendseven-com-managed-faqdetail-response
- name: ManagedFAQResponse
  property_count: 9
  slug: sendseven-com-managed-faqresponse
- name: MediaGalleryAssetResponse
  property_count: 13
  slug: sendseven-com-media-gallery-asset-response
- name: MediaGalleryCreateRequest
  property_count: 4
  slug: sendseven-com-media-gallery-create-request
- name: MediaGalleryDeleteResponse
  property_count: 2
  slug: sendseven-com-media-gallery-delete-response
- name: MediaGalleryUpdateRequest
  property_count: 5
  slug: sendseven-com-media-gallery-update-request
- name: MessageCreate
  property_count: 22
  slug: sendseven-com-message-create
- name: MessagePricingResponse
  property_count: 18
  slug: sendseven-com-message-pricing-response
- name: MessageResponse
  property_count: 40
  slug: sendseven-com-message-response
- name: MyContactVisibilityResponse
  property_count: 2
  slug: sendseven-com-my-contact-visibility-response
- name: MyScopesResponse
  property_count: 4
  slug: sendseven-com-my-scopes-response
- name: NoteListResponse
  property_count: 2
  slug: sendseven-com-note-list-response
- name: NoteResponse
  property_count: 10
  slug: sendseven-com-note-response
- name: NoteUpdate
  property_count: 2
  slug: sendseven-com-note-update
- name: OAuthAppCreateResponse
  property_count: 16
  slug: sendseven-com-oauth-app-create-response
- name: OAuthAppCreate
  property_count: 7
  slug: sendseven-com-oauth-app-create
- name: OAuthAppResponse
  property_count: 15
  slug: sendseven-com-oauth-app-response
- name: OAuthAppUpdate
  property_count: 8
  slug: sendseven-com-oauth-app-update
- name: OAuthAuthorizationResponse
  property_count: 7
  slug: sendseven-com-oauth-authorization-response
- name: OAuthDeleteResponse
  property_count: 2
  slug: sendseven-com-oauth-delete-response
- name: PaginatedInvoiceResponse
  property_count: 5
  slug: sendseven-com-paginated-invoice-response
- name: PaginatedResponse[SmsSenderResponse]
  property_count: 2
  slug: sendseven-com-paginated-response-sms-sender-response
- name: PostCapabilitiesResponse
  property_count: 3
  slug: sendseven-com-post-capabilities-response
- name: PostInsightsResponse
  property_count: 4
  slug: sendseven-com-post-insights-response
- name: PrivateReplyRequest
  property_count: 5
  slug: sendseven-com-private-reply-request
- name: PrivateReplyResponse
  property_count: 12
  slug: sendseven-com-private-reply-response
- name: PublicReplyResponse
  property_count: 8
  slug: sendseven-com-public-reply-response
- name: RecipientCountResponse
  property_count: 10
  slug: sendseven-com-recipient-count-response
- name: RecrawlRequest
  property_count: 9
  slug: sendseven-com-recrawl-request
- name: RefreshDomainsResponse
  property_count: 4
  slug: sendseven-com-refresh-domains-response
- name: RemoveSuppressionResponse
  property_count: 2
  slug: sendseven-com-remove-suppression-response
- name: ReportingMetaResponse
  property_count: 11
  slug: sendseven-com-reporting-meta-response
- name: ResolveRelationRequest
  property_count: 5
  slug: sendseven-com-resolve-relation-request
- name: ResponseTimeMetricsResponse
  property_count: 8
  slug: sendseven-com-response-time-metrics-response
- name: RetentionPolicyResponse
  property_count: 21
  slug: sendseven-com-retention-policy-response
- name: RetentionPreviewResponse
  property_count: 8
  slug: sendseven-com-retention-preview-response
- name: RoleCreate
  property_count: 4
  slug: sendseven-com-role-create
- name: RoleResponse
  property_count: 9
  slug: sendseven-com-role-response
- name: RoleUpdate
  property_count: 3
  slug: sendseven-com-role-update
- name: SavedInteractiveMessageCreate
  property_count: 14
  slug: sendseven-com-saved-interactive-message-create
- name: SavedInteractiveMessageResponse
  property_count: 19
  slug: sendseven-com-saved-interactive-message-response
- name: SavedInteractiveMessageUpdate
  property_count: 14
  slug: sendseven-com-saved-interactive-message-update
- name: ScheduleCreate
  property_count: 9
  slug: sendseven-com-schedule-create
- name: ScheduleOut
  property_count: 20
  slug: sendseven-com-schedule-out
- name: ScheduleUpdate
  property_count: 9
  slug: sendseven-com-schedule-update
- name: ScheduledPostCreateRequest
  property_count: 8
  slug: sendseven-com-scheduled-post-create-request
- name: ScheduledPostResponse
  property_count: 18
  slug: sendseven-com-scheduled-post-response
- name: ScheduledPostUpdateRequest
  property_count: 7
  slug: sendseven-com-scheduled-post-update-request
- name: ScheduledRuleResponse
  property_count: 19
  slug: sendseven-com-scheduled-rule-response
- name: ScheduledSendResponse
  property_count: 16
  slug: sendseven-com-scheduled-send-response
- name: SearchKnowledgeResponse
  property_count: 5
  slug: sendseven-com-search-knowledge-response
- name: SegmentConditionsRequest
  property_count: 3
  slug: sendseven-com-segment-conditions-request
- name: SendFlowRequest
  property_count: 15
  slug: sendseven-com-send-flow-request
- name: SendFlowResponse
  property_count: 9
  slug: sendseven-com-send-flow-response
- name: SendMultiProductRequest
  property_count: 5
  slug: sendseven-com-send-multi-product-request
- name: SendPlanResponse
  property_count: 12
  slug: sendseven-com-send-plan-response
- name: SendRequest
  property_count: 14
  slug: sendseven-com-send-request
- name: SendSavedInteractiveMessageRequest
  property_count: 3
  slug: sendseven-com-send-saved-interactive-message-request
- name: SendSavedInteractiveMessageResponse
  property_count: 8
  slug: sendseven-com-send-saved-interactive-message-response
- name: SendSingleProductRequest
  property_count: 4
  slug: sendseven-com-send-single-product-request
- name: SendTemplateRequest
  property_count: 12
  slug: sendseven-com-send-template-request
- name: SendableDomainsResponse
  property_count: 1
  slug: sendseven-com-sendable-domains-response
- name: SetCampaignProviderResponse
  property_count: 3
  slug: sendseven-com-set-campaign-provider-response
- name: SignaturePreviewRequest
  property_count: 10
  slug: sendseven-com-signature-preview-request
- name: SignaturePreviewResponse
  property_count: 4
  slug: sendseven-com-signature-preview-response
- name: SignatureTemplateResponse
  property_count: 8
  slug: sendseven-com-signature-template-response
- name: SignatureTemplateUpdate
  property_count: 3
  slug: sendseven-com-signature-template-update
- name: SkillCreate
  property_count: 8
  slug: sendseven-com-skill-create
- name: SkillGoalStatsResponse
  property_count: 7
  slug: sendseven-com-skill-goal-stats-response
- name: SkillImportResponse
  property_count: 4
  slug: sendseven-com-skill-import-response
- name: SkillResponse
  property_count: 18
  slug: sendseven-com-skill-response
- name: SkillUpdate
  property_count: 8
  slug: sendseven-com-skill-update
- name: SkillVersionResponse
  property_count: 13
  slug: sendseven-com-skill-version-response
- name: SmsPricelistResponse
  property_count: 6
  slug: sendseven-com-sms-pricelist-response
- name: SocialCommentResponse
  property_count: 28
  slug: sendseven-com-social-comment-response
- name: SocialCommentRuleCreate
  property_count: 14
  slug: sendseven-com-social-comment-rule-create
- name: SocialCommentRuleUpdate
  property_count: 13
  slug: sendseven-com-social-comment-rule-update
- name: SubscriberTrendsResponse
  property_count: 10
  slug: sendseven-com-subscriber-trends-response
- name: SubscriptionCreate
  property_count: 12
  slug: sendseven-com-subscription-create
- name: SubscriptionResponse
  property_count: 28
  slug: sendseven-com-subscription-response
- name: SubscriptionStatsResponse
  property_count: 4
  slug: sendseven-com-subscription-stats-response
- name: SuccessResponse
  property_count: 2
  slug: sendseven-com-success-response
- name: SuggestRequest
  property_count: 3
  slug: sendseven-com-suggest-request
- name: SuggestionAcceptResponse
  property_count: 3
  slug: sendseven-com-suggestion-accept-response
- name: TagCreate
  property_count: 3
  slug: sendseven-com-tag-create
- name: TagListResponse
  property_count: 2
  slug: sendseven-com-tag-list-response
- name: TagListWithUsageResponse
  property_count: 2
  slug: sendseven-com-tag-list-with-usage-response
- name: TagResponse
  property_count: 6
  slug: sendseven-com-tag-response
- name: TagUpdate
  property_count: 3
  slug: sendseven-com-tag-update
- name: TenantCreate
  property_count: 16
  slug: sendseven-com-tenant-create
- name: TenantEmailSettingsResponse
  property_count: 23
  slug: sendseven-com-tenant-email-settings-response
- name: TenantEmailSettingsUpdate
  property_count: 16
  slug: sendseven-com-tenant-email-settings-update
- name: TenantResponse
  property_count: 35
  slug: sendseven-com-tenant-response
- name: TenantUpdate
  property_count: 22
  slug: sendseven-com-tenant-update
- name: TestAlertResponse
  property_count: 3
  slug: sendseven-com-test-alert-response
- name: TrackedLinkCreateManual
  property_count: 7
  slug: sendseven-com-tracked-link-create-manual
- name: TrackedLinkDetail
  property_count: 18
  slug: sendseven-com-tracked-link-detail
- name: TrackedLinkResponse
  property_count: 12
  slug: sendseven-com-tracked-link-response
- name: TrackedLinkUpdate
  property_count: 4
  slug: sendseven-com-tracked-link-update
- name: TrackingDomainsResponse
  property_count: 2
  slug: sendseven-com-tracking-domains-response
- name: TranslateMessageRequest
  property_count: 2
  slug: sendseven-com-translate-message-request
- name: TranslateMessageResponse
  property_count: 6
  slug: sendseven-com-translate-message-response
- name: TranslateOriginalResponse
  property_count: 6
  slug: sendseven-com-translate-original-response
- name: TranslateTextRequest
  property_count: 3
  slug: sendseven-com-translate-text-request
- name: TranslateTextResponse
  property_count: 2
  slug: sendseven-com-translate-text-response
- name: UnlinkOutboundProviderResponse
  property_count: 3
  slug: sendseven-com-unlink-outbound-provider-response
- name: UnsubscribeListResponse
  property_count: 4
  slug: sendseven-com-unsubscribe-list-response
- name: UnsubscribeStats
  property_count: 7
  slug: sendseven-com-unsubscribe-stats
- name: UpdateProfileRequest
  property_count: 14
  slug: sendseven-com-update-profile-request
- name: UpdateScheduledRuleRequest
  property_count: 12
  slug: sendseven-com-update-scheduled-rule-request
- name: UpdateScheduledSendRequest
  property_count: 4
  slug: sendseven-com-update-scheduled-send-request
- name: UserInboxAccessResponse
  property_count: 4
  slug: sendseven-com-user-inbox-access-response
- name: UserInboxAccessUpdate
  property_count: 3
  slug: sendseven-com-user-inbox-access-update
- name: UserRoleResponseSchema
  property_count: 8
  slug: sendseven-com-user-role-response-schema
- name: UserSignatureResponse
  property_count: 9
  slug: sendseven-com-user-signature-response
- name: UserSignatureUpdate
  property_count: 4
  slug: sendseven-com-user-signature-update
- name: UserTagsResponse
  property_count: 1
  slug: sendseven-com-user-tags-response
- name: UserTagsUpdate
  property_count: 1
  slug: sendseven-com-user-tags-update
- name: UserTenantResponse
  property_count: 11
  slug: sendseven-com-user-tenant-response
- name: VerificationCreate
  property_count: 8
  slug: sendseven-com-verification-create
- name: VerificationResponse
  property_count: 13
  slug: sendseven-com-verification-response
- name: VerificationSettingsResponse
  property_count: 14
  slug: sendseven-com-verification-settings-response
- name: VerificationSettingsUpdate
  property_count: 7
  slug: sendseven-com-verification-settings-update
- name: WebhookEndpointCreate
  property_count: 10
  slug: sendseven-com-webhook-endpoint-create
- name: WebhookEndpointResponse
  property_count: 28
  slug: sendseven-com-webhook-endpoint-response
- name: WebhookEndpointUpdate
  property_count: 11
  slug: sendseven-com-webhook-endpoint-update
- name: WebhookRetryResponse
  property_count: 4
  slug: sendseven-com-webhook-retry-response
- name: WebhookSettingsResponse
  property_count: 3
  slug: sendseven-com-webhook-settings-response
- name: WebhookVerificationResponse
  property_count: 5
  slug: sendseven-com-webhook-verification-response
- name: WebsiteCrawlRequest
  property_count: 11
  slug: sendseven-com-website-crawl-request
- name: WhatsAppAuthTemplateCreate
  property_count: 2
  slug: sendseven-com-whats-app-auth-template-create
- name: WhatsAppWindowStatusResponse
  property_count: 8
  slug: sendseven-com-whats-app-window-status-response
- name: WidgetAnalyticsResponse
  property_count: 8
  slug: sendseven-com-widget-analytics-response
- name: WidgetCreate
  property_count: 7
  slug: sendseven-com-widget-create
- name: WidgetIdentitySecretRotateResponse
  property_count: 3
  slug: sendseven-com-widget-identity-secret-rotate-response
- name: WidgetIdentityVerificationResponse
  property_count: 5
  slug: sendseven-com-widget-identity-verification-response
- name: WidgetIdentityVerificationUpdate
  property_count: 1
  slug: sendseven-com-widget-identity-verification-update
- name: WidgetResponse
  property_count: 12
  slug: sendseven-com-widget-response
jsonld:
- class_count: 120
  name: Sendseven Com Context
  property_count: 481
  slug: sendseven-com-context
layout: provider
mcp_servers:
- description: Official hosted remote MCP server for the SendSeven unified messaging platform (Streamable HTTP, OAuth sign-in; no API token needed). Open source and self-hostable; published to the official MCP Regis
  name: SendSeven MCP Server
  slug: sendseven-mcp-server
modified: '2026-11-24'
name: SendSeven GmbH
nav: Providers
network: true
overview: 'SendSeven GmbH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Agent Suggestions API, AI Agents API, AI Answers API, and 76 more. Tagged areas include Messaging, Communications, Software-as-a-Service, Germany, and Marketing Automation.


  The SendSeven GmbH catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SendSeven GmbH''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 30 more developer resources.'
plans:
- name: SendSeven GmbH Plans Pricing
  plan_count: 5
  slug: sendseven-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 11
  name: SendSeven GmbH Rate Limits
  slug: sendseven-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SendSeven GmbH API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 17
  slug: sendseven-com-rules
score:
  band: exemplar
  composite: 68.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 56.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.0
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 45.9
    discoverability: 86.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 78
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: SendSeven GmbH Authentication
  slug: sendseven-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SendSeven GmbH Domain Security
  slug: sendseven-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SendSeven GmbH Vulnerability Disclosure
  slug: sendseven-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: sendseven-com-configure-alert-destination
  slug: sendseven-com-configure-alert-destination
  url: https://artifacts.apis.io/sendseven-com/skills/sendseven-com-configure-alert-destination.md
- name: sendseven-com-create-and-verify-webhook
  slug: sendseven-com-create-and-verify-webhook
  url: https://artifacts.apis.io/sendseven-com/skills/sendseven-com-create-and-verify-webhook.md
- name: sendseven-com-create-contact-with-method
  slug: sendseven-com-create-contact-with-method
  url: https://artifacts.apis.io/sendseven-com/skills/sendseven-com-create-contact-with-method.md
- name: sendseven-com-manage-own-profile
  slug: sendseven-com-manage-own-profile
  url: https://artifacts.apis.io/sendseven-com/skills/sendseven-com-manage-own-profile.md
- name: sendseven-com-subscribe-contact
  slug: sendseven-com-subscribe-contact
  url: https://artifacts.apis.io/sendseven-com/skills/sendseven-com-subscribe-contact.md
slug: sendseven-com
tags:
- Messaging
- Communications
- Software-as-a-Service
- Germany
- Marketing Automation
- Customer Service
- AI Agents
- Multi-Channel
- Unified Inbox
- WhatsApp Business
- CRM
website: https://sendseven.com/
---
