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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-11-28'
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
artifact_total: 98
asyncapis:
- description: ''
  name: Sendseven Com Webhooks
  slug: sendseven-com-webhooks
common:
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
  url: https://github.com/sendseven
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
- name: AutomationBotCreate
  property_count: 59
  slug: sendseven-com-automation-bot-create
- name: ChannelResponse
  property_count: 27
  slug: sendseven-com-channel-response
- name: ConversationResponse
  property_count: 51
  slug: sendseven-com-conversation-response
- name: CreateFlowRequest
  property_count: 21
  slug: sendseven-com-create-flow-request
- name: MessageCreate
  property_count: 22
  slug: sendseven-com-message-create
- name: SendTemplateRequest
  property_count: 12
  slug: sendseven-com-send-template-request
jsonld:
- class_count: 120
  name: Sendseven Com Context
  property_count: 481
  slug: sendseven-com-context
layout: provider
modified: '2026-11-24'
name: SendSeven GmbH
nav: Providers
network: true
overview: 'SendSeven GmbH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Agent Suggestions API, AI Agents API, AI Answers API, and 75 more. Tagged areas include Messaging, Communications, Software-as-a-Service, and Germany.


  The SendSeven GmbH catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SendSeven GmbH''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 26 more developer resources.'
plans:
- name: SendSeven GmbH Plans Pricing
  plan_count: 5
  slug: sendseven-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 10
  name: SendSeven GmbH Rate Limits
  slug: sendseven-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SendSeven GmbH API Rules
  rule_count: 57
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 16
  slug: sendseven-com-rules
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 55.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.16
  coverage:
    artifact_dirs: 23
    catalog_earned: 78.2
    catalog_earned_first_party: 24.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 49.4
    discoverability: 76.8
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
- name: sendseven-com-create-and-verify-webhook
  slug: sendseven-com-create-and-verify-webhook
- name: sendseven-com-create-contact-with-method
  slug: sendseven-com-create-contact-with-method
- name: sendseven-com-manage-own-profile
  slug: sendseven-com-manage-own-profile
- name: sendseven-com-subscribe-contact
  slug: sendseven-com-subscribe-contact
slug: sendseven-com
tags:
- Messaging
- Communications
- Software-as-a-Service
- Germany
website: https://sendseven.com/
---
