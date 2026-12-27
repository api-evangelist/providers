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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: sendraven-ai Agentic Access
  operation_count: 100
  slug: sendraven-ai-agentic-access
  summary_line: 100 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Approvals API from sendraven-ai — 2 operation(s) for approvals.
  name: sendraven-ai Approvals API
  phrasing_intents:
  - id: getV1Approvals
    intent: List messages waiting for approval
    question: Which emails are still held for human approval?
  - id: postV1ApprovalsById
    intent: Approve or reject a held message
    question: How do I approve an email that was held for approval?
  phrasing_ops: 2
  slug: sendraven-ai-approvals-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Audiences API from sendraven-ai — 5 operation(s) for audiences.
  name: sendraven-ai Audiences API
  phrasing_intents:
  - id: getV1Audiences
    intent: List contact lists
    question: Which contact lists exist in my workspace?
  - id: postV1Audiences
    intent: Create a contact list
    question: How do I create an empty list of contacts?
  - id: getV1AudiencesById
    intent: Get a contact list
    question: What is the name and contact count of a list?
  - id: deleteV1AudiencesById
    intent: Delete a contact list
    question: How do I delete a list without removing the people on it?
  - id: getV1AudiencesByIdContacts
    intent: List the contacts on a list
    question: Who are the members of a particular contact list?
  - id: postV1AudiencesByIdContacts
    intent: Add or import contacts into an audience
    question: How do I import a big batch of contacts into an audience?
  - id: getV1AudiencesByIdContactsExport
    intent: Export a list's contacts as CSV
    question: How do I download all the contacts on a list as a CSV file?
  - id: deleteV1AudiencesByIdContactsByContactId
    intent: Remove a contact from a list
    question: How do I take one person off a contact list?
  phrasing_ops: 8
  slug: sendraven-ai-audiences-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Automations API from sendraven-ai — 6 operation(s) for automations.
  name: sendraven-ai Automations API
  phrasing_intents:
  - id: getV1Automations
    intent: List automations
    question: Which automations are set up in my workspace?
  - id: postV1Automations
    intent: Create an automation
    question: How do I create a multi-step email sequence that ends on its own?
  - id: getV1AutomationsById
    intent: Get an automation
    question: What steps and enrolments does a specific automation have?
  - id: patchV1AutomationsById
    intent: Change an automation's steps or exits
    question: Can I change the steps of an automation that is already running?
  - id: deleteV1AutomationsById
    intent: Delete an automation
    question: How do I permanently delete an automation and all its enrolments?
  - id: getV1AutomationsByIdMetrics
    intent: Get per-step metrics for an automation
    question: How many people opened or clicked each step of an automation?
  - id: getV1AutomationsByIdEnrollments
    intent: List enrolments in an automation
    question: Who is enrolled in an automation right now?
  - id: postV1AutomationsByIdStatus
    intent: Activate or pause an automation
    question: How do I turn an automation on so it starts sending?
  phrasing_ops: 9
  slug: sendraven-ai-automations-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Broadcasts API from sendraven-ai — 8 operation(s) for broadcasts.
  name: sendraven-ai Broadcasts API
  phrasing_intents:
  - id: getV1Broadcasts
    intent: List email campaigns
    question: Which email campaigns have I sent in my workspace?
  - id: postV1Broadcasts
    intent: Create an email campaign
    question: How do I draft a new email campaign for an audience?
  - id: getV1BroadcastsById
    intent: Get an email campaign
    question: What is the progress of a campaign I already sent?
  - id: patchV1BroadcastsById
    intent: Edit or reschedule a campaign
    question: Can I change the subject or body of a draft campaign?
  - id: deleteV1BroadcastsById
    intent: Delete an email campaign
    question: How do I delete a campaign I no longer need?
  - id: getV1BroadcastsByIdPreview
    intent: Preview a campaign's audience
    question: Who would a campaign reach if I sent it now?
  - id: getV1BroadcastsByIdRecipients
    intent: List a campaign's recipients
    question: Which recipients got each message in a campaign?
  - id: getV1BroadcastsByIdLinksClicked
    intent: List links clicked in a campaign
    question: Which links did recipients click in a campaign?
  phrasing_ops: 11
  slug: sendraven-ai-broadcasts-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Contact Properties API from sendraven-ai — 2 operation(s) for contact properties.
  name: sendraven-ai Contact Properties API
  phrasing_intents:
  - id: getV1ContactProperties
    intent: List custom contact properties
    question: Which custom fields have I declared for contacts?
  - id: postV1ContactProperties
    intent: Create or update a contact property
    question: How do I add a custom field to contacts?
  - id: deleteV1ContactPropertiesByKey
    intent: Delete a contact property definition
    question: How do I remove a custom field definition?
  phrasing_ops: 3
  slug: sendraven-ai-contact-properties-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Contacts API from sendraven-ai — 4 operation(s) for contacts.
  name: sendraven-ai Contacts API
  phrasing_intents:
  - id: getV1Contacts
    intent: Find a contact across all audiences
    question: Is this email address on any of my lists, and is it subscribed?
  - id: postV1Contacts
    intent: Add a contact to an audience
    question: How do I add a new person to one of my audiences?
  - id: getV1ContactsTags
    intent: List tags used in the workspace
    question: Which tags are in use across my workspace?
  - id: getV1ContactsById
    intent: Get a contact by id
    question: What are the details of a contact when I already have its id?
  - id: patchV1ContactsById
    intent: Update a contact's name, attributes or subscription
    question: How do I unsubscribe a contact from my emails?
  - id: deleteV1ContactsById
    intent: Delete a contact from the workspace
    question: How do I remove a contact from my workspace entirely?
  - id: postV1ContactsByIdTags
    intent: Add or remove tags on a contact
    question: How do I tag a contact as a customer or convert?
  phrasing_ops: 7
  slug: sendraven-ai-contacts-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Conversion Goals API from sendraven-ai — 2 operation(s) for conversion goals.
  name: sendraven-ai Conversion Goals API
  phrasing_intents:
  - id: getV1ConversionGoals
    intent: List conversion goals
    question: Which events count as conversions in my workspace?
  - id: postV1ConversionGoals
    intent: Create a conversion goal
    question: How do I count a new event as a conversion?
  - id: getV1ConversionGoalsById
    intent: Retrieve a conversion goal
    question: What window does a specific conversion goal use?
  - id: patchV1ConversionGoalsById
    intent: Change a conversion goal's window
    question: Can I extend the number of days a click has to earn credit?
  - id: deleteV1ConversionGoalsById
    intent: Delete a conversion goal
    question: How do I delete a conversion goal?
  phrasing_ops: 5
  slug: sendraven-ai-conversion-goals-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Conversions API from sendraven-ai — 3 operation(s) for conversions.
  name: sendraven-ai Conversions API
  phrasing_intents:
  - id: getV1Conversions
    intent: List conversions
    question: Which messages led to conversions?
  - id: getV1ConversionsMetrics
    intent: Get conversion metrics
    question: What is the conversion rate for a campaign?
  - id: getV1ConversionsById
    intent: Retrieve a conversion
    question: What details are recorded for one conversion?
  phrasing_ops: 3
  slug: sendraven-ai-conversions-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Domains API from sendraven-ai — 3 operation(s) for domains.
  name: sendraven-ai Domains API
  phrasing_intents:
  - id: getV1Domains
    intent: List sending domains
    question: Which sending domains exist in my workspace?
  - id: postV1Domains
    intent: Add a sending domain
    question: How do I start sending mail from a domain I own?
  - id: getV1DomainsById
    intent: Retrieve a sending domain
    question: How do I check the DNS status of one sending domain?
  - id: patchV1DomainsById
    intent: Change a sending domain's UTM tags
    question: How do I turn on UTM tagging for a sending domain?
  - id: deleteV1DomainsById
    intent: Delete a sending domain
    question: How do I remove a sending domain from my workspace?
  - id: postV1DomainsByIdVerify
    intent: Re-check a sending domain's DNS now
    question: How do I re-check a sending domain's DNS records right away?
  phrasing_ops: 6
  slug: sendraven-ai-domains-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Emails API from sendraven-ai — 4 operation(s) for emails.
  name: sendraven-ai Emails API
  phrasing_intents:
  - id: postV1Emails
    intent: Send an email now, schedule or hold it
    question: How do I send a single email right away?
  - id: getV1Emails
    intent: List sent, scheduled and failed emails
    question: Which emails did I send, scheduled or failed in Sendraven?
  - id: postV1EmailsBatch
    intent: Send up to 100 emails in one request
    question: Can I send a batch of emails in a single call?
  - id: getV1EmailsMetrics
    intent: Get delivery and engagement metrics
    question: What are my overall email delivery and engagement rates?
  - id: getV1EmailsById
    intent: Get an email and its event timeline
    question: Why didn't a specific email arrive?
  - id: patchV1EmailsById
    intent: Add or remove tags on an email
    question: Can I tag an email that is already sent or scheduled?
  - id: deleteV1EmailsById
    intent: Cancel a scheduled email
    question: How do I stop an email that is scheduled to go out?
  phrasing_ops: 7
  slug: sendraven-ai-emails-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Events API from sendraven-ai — 1 operation(s) for events.
  name: sendraven-ai Events API
  phrasing_intents:
  - id: postV1Events
    intent: Trigger an automation by name
    question: How do I start an automation when a customer signs up?
  phrasing_ops: 1
  slug: sendraven-ai-events-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Forwarding Addresses API from sendraven-ai — 2 operation(s) for forwarding addresses.
  name: sendraven-ai Forwarding Addresses API
  phrasing_intents:
  - id: getV1ForwardingAddresses
    intent: List forwarding addresses
    question: Which email addresses are forwarding mail in my workspace?
  - id: postV1ForwardingAddresses
    intent: Add a forwarding address
    question: How do I forward mail to a new inbox?
  - id: getV1ForwardingAddressesById
    intent: Check a forwarding address
    question: Has the confirmation link for a forwarding address been clicked?
  - id: deleteV1ForwardingAddressesById
    intent: Remove a forwarding address
    question: How do I stop forwarding to an address?
  phrasing_ops: 4
  slug: sendraven-ai-forwarding-addresses-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Inbound API from sendraven-ai — 1 operation(s) for inbound.
  name: sendraven-ai Inbound API
  phrasing_intents:
  - id: getV1InboundByMessageIdAttachmentsByIndex
    intent: Download an inbound email attachment
    question: How do I download the first attachment from an inbound email?
  phrasing_ops: 1
  slug: sendraven-ai-inbound-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Segments API from sendraven-ai — 4 operation(s) for segments.
  name: sendraven-ai Segments API
  phrasing_intents:
  - id: getV1Segments
    intent: List audience segments
    question: Which segments have I defined over my audience?
  - id: postV1Segments
    intent: Create an audience segment
    question: How do I define a segment of contacts who opened an email within the last 30 days?
  - id: getV1SegmentsById
    intent: Get a segment's definition
    question: What filters make up a segment I defined?
  - id: patchV1SegmentsById
    intent: Update a segment
    question: Can I change the audience a segment belongs to?
  - id: deleteV1SegmentsById
    intent: Delete a segment
    question: How do I delete a segment I no longer use?
  - id: getV1SegmentsByIdMetrics
    intent: Count contacts matching a segment
    question: How many contacts does a segment match right now?
  - id: getV1SegmentsByIdContacts
    intent: List email addresses in a segment
    question: What email addresses are in a segment right now?
  phrasing_ops: 7
  slug: sendraven-ai-segments-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Suppressions API from sendraven-ai — 3 operation(s) for suppressions.
  name: sendraven-ai Suppressions API
  phrasing_intents:
  - id: getV1Suppressions
    intent: Check whether an address is suppressed
    question: Has a customer been suppressed from receiving mail?
  - id: postV1Suppressions
    intent: Suppress an address from mail
    question: How do I stop mail going to a specific address?
  - id: postV1SuppressionsBatch
    intent: Suppress many email addresses at once
    question: How do I bulk suppress a list of unsubscribe emails?
  - id: deleteV1SuppressionsBatch
    intent: Remove suppressions from many addresses
    question: How do I lift suppression from a batch of addresses?
  - id: deleteV1SuppressionsByEmail
    intent: Remove one suppression for an address
    question: How do I lift a single suppression for one address?
  phrasing_ops: 5
  slug: sendraven-ai-suppressions-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Templates API from sendraven-ai — 4 operation(s) for templates.
  name: sendraven-ai Templates API
  phrasing_intents:
  - id: getV1Templates
    intent: List message templates and their variables
    question: Which email templates are available and what placeholders do they need?
  - id: postV1Templates
    intent: Create or update a message template
    question: How do I create a new email template with a subject and HTML body?
  - id: getV1TemplatesBySlug
    intent: Get a message template
    question: What subject and HTML does a particular template use?
  - id: deleteV1TemplatesBySlug
    intent: Delete a message template
    question: How do I delete a template I no longer use?
  - id: postV1TemplatesBySlugRender
    intent: Render a template without sending
    question: Can I preview how a template will look before sending it to a real person?
  - id: postV1TemplatesBySlugDuplicate
    intent: Duplicate a message template
    question: How do I make a copy of a template with a new slug?
  phrasing_ops: 6
  slug: sendraven-ai-templates-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Threads API from sendraven-ai — 3 operation(s) for threads.
  name: sendraven-ai Threads API
  phrasing_intents:
  - id: getV1Threads
    intent: List conversations
    question: Which conversations are waiting on my reply?
  - id: getV1ThreadsById
    intent: Read a conversation
    question: What did the sender actually write in a conversation?
  - id: postV1ThreadsByIdHandled
    intent: Mark a conversation as handled
    question: How do I clear the awaiting reply flag on a conversation?
  phrasing_ops: 3
  slug: sendraven-ai-threads-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Topics API from sendraven-ai — 4 operation(s) for topics.
  name: sendraven-ai Topics API
  phrasing_intents:
  - id: getV1Topics
    intent: List all marketing topics
    question: What marketing topics can people opt out of individually?
  - id: postV1Topics
    intent: Create or update a marketing topic
    question: How do I create a new marketing topic people can opt out of?
  - id: deleteV1TopicsByKey
    intent: Delete a marketing topic
    question: How do I delete a marketing topic?
  - id: getV1TopicsPreferences
    intent: Get one person's topic preferences
    question: Has a specific person opted out of any marketing topics?
  - id: postV1TopicsPreferences
    intent: Set one person's topic preferences
    question: How do I record a person's choice on which topics they want?
  - id: postV1TopicsByKeyImport
    intent: Bulk import topic preferences
    question: How do I import who opted out of a topic from another provider?
  phrasing_ops: 6
  slug: sendraven-ai-topics-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Usage API from sendraven-ai — 1 operation(s) for usage.
  name: sendraven-ai Usage API
  phrasing_intents:
  - id: getV1Usage
    intent: Check plan usage and sending limits
    question: How many emails have I used this billing period?
  phrasing_ops: 1
  slug: sendraven-ai-usage-api
- baseURL: https://api.sendraven.ai
  baseurl_source: declared
  description: The Webhook Endpoints API from sendraven-ai — 3 operation(s) for webhook endpoints.
  name: sendraven-ai Webhook Endpoints API
  phrasing_intents:
  - id: getV1WebhookEndpoints
    intent: List webhook endpoints
    question: Which URLs am I subscribed to for events?
  - id: postV1WebhookEndpoints
    intent: Subscribe a URL to events
    question: How do I start receiving delivery events at my own URL?
  - id: patchV1WebhookEndpointsById
    intent: Update a webhook endpoint
    question: Can I pause deliveries to a webhook endpoint without deleting it?
  - id: deleteV1WebhookEndpointsById
    intent: Delete a webhook endpoint
    question: How do I stop all deliveries to one endpoint?
  - id: getV1WebhookEndpointsByIdEvents
    intent: List delivery attempts for a webhook endpoint
    question: Why didn't my webhook fire for a particular event?
  phrasing_ops: 5
  slug: sendraven-ai-webhook-endpoints-api
artifact_total: 67
asyncapis:
- description: ''
  name: Sendraven Ai Webhooks
  slug: sendraven-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sendraven-ai/capabilities/sendraven-ai-capability-edges.yml
  title: sendraven-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/sendraven-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendraven-ai/agentic-access/sendraven-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendraven-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sendraven-ai/plans/sendraven-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendraven-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/rules/sendraven-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sendraven-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/json-ld/sendraven-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendraven-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendraven-ai/vocabulary/sendraven-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendraven-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/asyncapi/sendraven-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendraven-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/data-model/sendraven-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendraven-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/conventions/sendraven-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendraven-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/conventions/sendraven-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendraven-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/errors/sendraven-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendraven-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendraven-ai/conformance/sendraven-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendraven-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendraven-ai/llms/sendraven-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendraven-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendraven-ai/well-known/sendraven-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendraven-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/sendraven-ai/well-known/sendraven-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendraven-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendraven-ai/hosts/sendraven-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendraven-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sendraven-ai/packages/sendraven-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/sendraven-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/sendraven-ai/packages/sendraven-ai-packages.yml
  title: ''
  type: Packages
  url: packages/sendraven-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendraven.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://sendraven.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendraven.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sendraven.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://sendraven.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://sendraven.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://sendraven.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sendraven.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://sendraven.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/sendraven-ai/authentication/sendraven-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendraven-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendraven-ai/security/sendraven-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendraven-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendraven-ai/security/sendraven-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendraven-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendraven.ai/
- group: commercial
  href: https://artifacts.apis.io/sendraven-ai/terms/sendraven-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendraven-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendraven-ai/privacy/sendraven-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendraven-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendraven-ai/eligibility/sendraven-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendraven-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendraven-ai/ai-preferences/sendraven-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendraven-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendraven-ai/data-license/sendraven-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendraven-ai-data-license.yml
created: '2026-10-31'
description: SendRaven provides email infrastructure tailored for AI agents, enabling them to send transactional emails, receive replies, manage threads, and run campaigns via API or MCP. The platform offers per-key limits, approvals, and a free tier of 3,000 emails per month, with additional features like guardrails, automations, and webhook integrations. It targets developers building AI-driven communication workflows, emphasizing ease of integration and scalable email handling for AI applications.
finops:
- has_sources: true
  method: derived
  name: sendraven-ai Finops
  primary_unit: ''
  service_category: ''
  slug: sendraven-ai-finops
  template: true
image: https://sendraven.ai/opengraph-image
json_schemas:
- name: ApprovalDecision
  property_count: 6
  slug: sendraven-ai-approval-decision
- name: Approval
  property_count: 6
  slug: sendraven-ai-approval
- name: Audience
  property_count: 4
  slug: sendraven-ai-audience
- name: Automation
  property_count: 18
  slug: sendraven-ai-automation
- name: Broadcast
  property_count: 27
  slug: sendraven-ai-broadcast
- name: ContactImportResult
  property_count: 10
  slug: sendraven-ai-contact-import-result
- name: ContactProperty
  property_count: 5
  slug: sendraven-ai-contact-property
- name: Contact
  property_count: 14
  slug: sendraven-ai-contact
- name: ContactTagCount
  property_count: 2
  slug: sendraven-ai-contact-tag-count
- name: ContactUpdate
  property_count: 5
  slug: sendraven-ai-contact-update
- name: ConversionGoal
  property_count: 4
  slug: sendraven-ai-conversion-goal
- name: ConversionMetrics
  property_count: 12
  slug: sendraven-ai-conversion-metrics
- name: CreateAutomationRequest
  property_count: 13
  slug: sendraven-ai-create-automation-request
- name: DecideApprovalRequest
  property_count: 3
  slug: sendraven-ai-decide-approval-request
- name: EventResponse
  property_count: 3
  slug: sendraven-ai-event-response
- name: ForwardingAddress
  property_count: 8
  slug: sendraven-ai-forwarding-address
- name: ImportContact
  property_count: 8
  slug: sendraven-ai-import-contact
- name: SegmentCreate
  property_count: 12
  slug: sendraven-ai-segment-create
- name: SegmentMetrics
  property_count: 2
  slug: sendraven-ai-segment-metrics
- name: Segment
  property_count: 15
  slug: sendraven-ai-segment
- name: SegmentUpdate
  property_count: 11
  slug: sendraven-ai-segment-update
- name: SendEmailRequest
  property_count: 18
  slug: sendraven-ai-send-email-request
- name: SendingDomain
  property_count: 11
  slug: sendraven-ai-sending-domain
- name: SuppressionBatchRemoveResult
  property_count: 1
  slug: sendraven-ai-suppression-batch-remove-result
- name: SuppressionBatchResult
  property_count: 2
  slug: sendraven-ai-suppression-batch-result
- name: SuppressionRemoveResult
  property_count: 3
  slug: sendraven-ai-suppression-remove-result
- name: Suppression
  property_count: 6
  slug: sendraven-ai-suppression
- name: TemplateRenderResult
  property_count: 3
  slug: sendraven-ai-template-render-result
- name: Template
  property_count: 9
  slug: sendraven-ai-template
- name: ThreadDetail
  property_count: 11
  slug: sendraven-ai-thread-detail
- name: Thread
  property_count: 10
  slug: sendraven-ai-thread
- name: TopicImportResult
  property_count: 2
  slug: sendraven-ai-topic-import-result
- name: TopicPreference
  property_count: 7
  slug: sendraven-ai-topic-preference
- name: Topic
  property_count: 6
  slug: sendraven-ai-topic
- name: Usage
  property_count: 20
  slug: sendraven-ai-usage
- name: WebhookDelivery
  property_count: 8
  slug: sendraven-ai-webhook-delivery
- name: WebhookEndpoint
  property_count: 5
  slug: sendraven-ai-webhook-endpoint
- name: WebhookEndpointWithSecret
  property_count: 6
  slug: sendraven-ai-webhook-endpoint-with-secret
jsonld:
- class_count: 84
  name: Sendraven Ai Context
  property_count: 253
  slug: sendraven-ai-context
layout: provider
modified: '2026-10-31'
name: sendraven-ai
nav: Providers
network: true
overview: 'sendraven-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Approvals API, Audiences API, Automations API, and 17 more. Tagged areas include Company, Email, Artificial Intelligence, and Infrastructure.


  The sendraven-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  sendraven-ai''s developer surface includes pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 30 more developer resources.'
plans:
- name: sendraven-ai Plans Pricing
  plan_count: 2
  slug: sendraven-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: sendraven-ai API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: sendraven-ai-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.3
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/sendraven-ai/sendraven-ai-2026-11-03T143026.png
security:
- kind: authentication
  name: sendraven-ai Authentication
  slug: sendraven-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: sendraven-ai Domain Security
  slug: sendraven-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: sendraven-ai Vulnerability Disclosure
  slug: sendraven-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sendraven-ai
tags:
- Company
- Email
- Artificial Intelligence
- Infrastructure
website: https://sendraven.ai/
---
