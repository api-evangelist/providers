---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 2
  name: whatsync-app Agentic Access
  operation_count: 91
  slug: whatsync-app-agentic-access
  summary_line: 91 operations · 52 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Account API from whatsync-app — 2 operation(s) for account.
  name: whatsync-app Account API
  phrasing_intents:
  - id: getApiAccount
    intent: Check my account and numbers
    question: Which WhatsApp numbers does my account have?
  - id: listApiTools
    intent: List the tools my key can call
    question: Which tools are granted to my API key?
  phrasing_ops: 2
  slug: whatsync-app-account-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Business and pricing API from whatsync-app — 14 operation(s) for business and pricing.
  name: whatsync-app Business and pricing API
  phrasing_intents:
  - id: create_business_template
    intent: Submit a WhatsApp Business template for review
    question: How do I submit a text-only WhatsApp template for Meta approval?
  - id: estimate_business_price
    intent: Estimate WhatsApp Business message costs
    question: How much will sending WhatsApp messages cost in a given market?
  - id: get_business_account
    intent: Check the connected WhatsApp Business account
    question: Is my official WhatsApp Business account connected and ready to send?
  - id: get_business_billing_context
    intent: Check Business account billing and pricing
    question: Which currency and pricing source does my WhatsApp Business account use?
  - id: get_business_health
    intent: Check WhatsApp Business sending health
    question: Is my WhatsApp Business account blocked or limited?
  - id: get_business_messaging_analytics
    intent: Read WhatsApp Business messaging volume
    question: How many messages have I sent and delivered in the last 30 days?
  - id: get_business_pricing_analytics
    intent: Read historical WhatsApp charges
    question: How much have I spent on WhatsApp messages over the last 30 days?
  - id: get_business_profile
    intent: Read the WhatsApp Business profile
    question: What about text, address and website does my WhatsApp Business profile show?
  phrasing_ops: 14
  slug: whatsync-app-business-and-pricing-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: List approved Meta WhatsApp templates and send one from an Attio workflow with a workspace service API key.
  name: whatsync-app Business templates (Attio workflows) API
  phrasing_intents:
  - id: listApprovedWhatsAppTemplates
    intent: List approved WhatsApp templates
    question: Which WhatsApp templates have I approved for my WhatsApp Business account?
  - id: sendApprovedWhatsAppTemplate
    intent: Send an approved WhatsApp template
    question: How do I send a WhatsApp template message to a customer?
  phrasing_ops: 2
  slug: whatsync-app-business-templates-attio-workflows-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Campaigns API from whatsync-app — 10 operation(s) for campaigns.
  name: whatsync-app Campaigns API
  phrasing_intents:
  - id: add_campaign_recipients
    intent: Add recipients to a draft WhatsApp campaign
    question: How do I add new opted-in recipients to a WhatsApp campaign draft?
  - id: analyze_campaign_csv
    intent: Check a WhatsApp campaign CSV for errors
    question: Can I check a CSV of WhatsApp campaign recipients for invalid phone numbers before sending?
  - id: cancel_campaign
    intent: Cancel a WhatsApp campaign
    question: How do I permanently stop a WhatsApp campaign that is still running?
  - id: create_campaign
    intent: Create a WhatsApp campaign draft
    question: How do I create a draft WhatsApp campaign with an approved template?
  - id: get_campaign
    intent: Check a WhatsApp campaign's progress
    question: How far along is my WhatsApp campaign, and how many recipients were accepted or failed?
  - id: list_campaign_recipients
    intent: List a WhatsApp campaign's recipient outcomes
    question: Which recipients of my WhatsApp campaign actually got the message, and which failed?
  - id: pause_campaign
    intent: Pause a WhatsApp campaign
    question: How do I stop a running WhatsApp campaign from claiming more recipients?
  - id: resume_campaign
    intent: Resume a paused WhatsApp campaign
    question: How do I restart a paused WhatsApp campaign so it sends to its remaining recipients?
  phrasing_ops: 10
  slug: whatsync-app-campaigns-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Forms API from whatsync-app — 6 operation(s) for forms.
  name: whatsync-app Forms API
  phrasing_intents:
  - id: create_whatsapp_form
    intent: Create or edit a WhatsApp form
    question: How do I save a WhatsApp form as a draft on my Business account?
  - id: get_whatsapp_form
    intent: Inspect a WhatsApp form
    question: What is the status of a WhatsApp form and does it have validation errors?
  - id: list_form_responses
    intent: Read WhatsApp form answers
    question: What did customers answer in a WhatsApp form?
  - id: list_whatsapp_forms
    intent: List WhatsApp forms
    question: Which WhatsApp forms are on my Business account and what status are they in?
  - id: publish_whatsapp_form
    intent: Publish a WhatsApp form
    question: How do I publish a WhatsApp form so customers can fill it?
  - id: send_whatsapp_form
    intent: Send a WhatsApp form to one person
    question: How do I send a WhatsApp form to a specific customer?
  phrasing_ops: 6
  slug: whatsync-app-forms-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Groups API from whatsync-app — 15 operation(s) for groups.
  name: whatsync-app Groups API
  phrasing_intents:
  - id: add_group_participants
    intent: Add people to a WhatsApp group
    question: How do I add a few contacts to a WhatsApp group I manage?
  - id: create_group
    intent: Create a WhatsApp group
    question: How do I create a WhatsApp group from my QR account?
  - id: demote_group_admins
    intent: Remove admin rights from WhatsApp group members
    question: How do I take admin rights away from people in a WhatsApp group?
  - id: get_group
    intent: Show a WhatsApp group's details
    question: What is the name, description and members of a WhatsApp group I'm in?
  - id: get_group_invite_link
    intent: Get a WhatsApp group's invite link
    question: How do I get the current invite link for a WhatsApp group?
  - id: leave_group
    intent: Leave a WhatsApp group
    question: How do I leave a WhatsApp group with my QR account?
  - id: list_groups
    intent: List my WhatsApp groups
    question: Which WhatsApp groups is my QR account in?
  - id: promote_group_admins
    intent: Make WhatsApp group members admins
    question: How do I make existing members admins of a WhatsApp group?
  phrasing_ops: 15
  slug: whatsync-app-groups-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Reading and account API from whatsync-app — 11 operation(s) for reading and account.
  name: whatsync-app Reading and account API
  phrasing_intents:
  - id: get_account_context
    intent: Check which WhatsApp account is connected
    question: Which WhatsApp account is my WhatSync connection using?
  - id: get_attachment_link
    intent: Get a download link for a WhatsApp attachment
    question: How do I download a photo or video a contact sent me?
  - id: get_conversation
    intent: Read a WhatsApp conversation
    question: How do I read the full message history of one WhatsApp conversation?
  - id: get_messages
    intent: Retrieve exact WhatsApp messages by ID
    question: How do I fetch specific WhatsApp messages when I have their IDs?
  - id: get_operation
    intent: Check the result of a management operation
    question: Did the management operation I started finish?
  - id: list_connections
    intent: Check linked WhatsApp providers
    question: Which WhatsApp provider is my account connected to?
  - id: list_contacts
    intent: List WhatsApp contacts
    question: Who are the people in my WhatsApp contact list?
  - id: list_conversations
    intent: List WhatsApp conversations
    question: Which WhatsApp conversations do I have?
  phrasing_ops: 11
  slug: whatsync-app-reading-and-account-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Saving and filters API from whatsync-app — 6 operation(s) for saving and filters.
  name: whatsync-app Saving and filters API
  phrasing_intents:
  - id: add_number_filter
    intent: Add phone numbers to the filter list
    question: How do I add a number to the include or exclude list?
  - id: delete_chat
    intent: Permanently delete a saved chat
    question: How do I permanently remove every saved message from a chat?
  - id: get_sync_settings
    intent: Inspect WhatsApp sync settings
    question: Which groups are selected for sync and what filter mode is active?
  - id: list_number_filters
    intent: List included or excluded numbers
    question: Which numbers are currently on the include or exclude list?
  - id: remove_number_filter
    intent: Remove numbers from the include/exclude filter
    question: How do I take a phone number off my WhatsApp include or exclude list without deleting its messages?
  - id: update_sync_settings
    intent: Update WhatsApp sync settings
    question: How do I pause WhatsApp sync for the workspace?
  phrasing_ops: 6
  slug: whatsync-app-saving-and-filters-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Sending and message actions API from whatsync-app — 16 operation(s) for sending and message actions.
  name: whatsync-app Sending and message actions API
  phrasing_intents:
  - id: check_recipient_send_options
    intent: Check how to message a recipient
    question: Is this WhatsApp number allowed to receive messages from my account?
  - id: delete_message
    intent: Delete a sent WhatsApp message
    question: Can I delete a WhatsApp message I sent from my QR account?
  - id: edit_message
    intent: Edit a sent WhatsApp message
    question: Can I edit a WhatsApp message I sent from my QR account?
  - id: forward_message
    intent: Forward a WhatsApp message
    question: Can I forward a WhatsApp message from my QR account to someone else?
  - id: get_send_status
    intent: Check a WhatsApp send's status
    question: Has my WhatsApp message been delivered?
  - id: pin_message
    intent: Pin a WhatsApp message
    question: Can I pin a WhatsApp message in a chat for a set number of days?
  - id: react_to_message
    intent: React to a WhatsApp message
    question: Can I add an emoji reaction to a WhatsApp message?
  - id: send_audio
    intent: Send a WhatsApp audio or voice note
    question: Can I send an audio file as a WhatsApp voice note?
  phrasing_ops: 16
  slug: whatsync-app-sending-and-message-actions-api
- baseURL: https://whatsync.app
  baseurl_source: declared
  description: The Webhooks API from whatsync-app — 7 operation(s) for webhooks.
  name: whatsync-app Webhooks API
  phrasing_intents:
  - id: getApiV1Webhooks
    intent: List webhook endpoints
    question: Which webhook endpoints are registered on my account?
  - id: postApiV1Webhooks
    intent: Create a webhook endpoint
    question: How do I start receiving WhatsApp events at my own URL?
  - id: getApiV1WebhooksEventTypes
    intent: List webhook event types and samples
    question: What event types can I subscribe a webhook to?
  - id: patchApiV1WebhooksById
    intent: Edit, pause or resume a webhook
    question: Can I change the URL or event types of an existing webhook?
  - id: deleteApiV1WebhooksById
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving events for good?
  - id: postApiV1WebhooksByIdRotateSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: postApiV1WebhooksByIdTest
    intent: Send a test event to a webhook
    question: Can I send a test event to check my webhook URL works?
  - id: getApiV1WebhooksByIdDeliveries
    intent: View recent webhook delivery attempts
    question: Did my webhook receive the WhatsApp events I sent?
  phrasing_ops: 9
  slug: whatsync-app-webhooks-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/whatsync-app/capabilities/whatsync-app-capability-edges.yml
  title: whatsync-app Business Capability Map
  type: CapabilityMap
  url: capabilities/whatsync-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whatsync-app/mcp/whatsync-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/whatsync-app-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whatsync-app/agentic-access/whatsync-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whatsync-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/whatsync-app/rules/whatsync-app-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsync-app-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsync-app/json-ld/whatsync-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whatsync-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/whatsync-app/vocabulary/whatsync-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whatsync-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whatsync-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whatsync-app/data-model/whatsync-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whatsync-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/whatsync-app/errors/whatsync-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whatsync-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whatsync-app/conformance/whatsync-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatsync-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whatsync-app/well-known/whatsync-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whatsync-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/whatsync-app/hosts/whatsync-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatsync-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatsync-app/vendors/whatsync-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatsync-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://whatsync.app/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatsync.app/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatsync.app/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://whatsync.app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whatsync.app/developers
- group: auth
  href: https://artifacts.apis.io/whatsync-app/security/whatsync-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatsync-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatsync.app/
- group: docs
  title: ''
  type: Documentation
  url: https://whatsync.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://whatsync.app/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://whatsync.app/attio/whatsapp-link-with-qrcode
- group: operate
  title: ''
  type: Support
  url: https://whatsync.app/contact
- group: company
  title: ''
  type: Blog
  url: https://whatsync.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://whatsync.app/pricing
- group: commercial
  href: https://artifacts.apis.io/whatsync-app/terms/whatsync-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whatsync-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whatsync-app/privacy/whatsync-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whatsync-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whatsync-app/eligibility/whatsync-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whatsync-app-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://whatsync.app/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://whatsync.app/openapi.json
  - status: 401
    url: https://whatsync.app/api/mcp
  - status: 200
    url: https://whatsync.app/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: WhatSync connects WhatsApp to ChatGPT, Claude, and other AI agents, using personal numbers or the WhatsApp Business API. It offers two connection methods—personal WhatsApp linked via device screen, and the official WhatsApp Business API with Meta‑approved templates. Users can filter chats, control data sharing, and the service respects privacy, not selling message contents. Built by Appstronauts, it integrates AI assistants to read, search, and draft replies, with optional voice note transcription on Pro plans.
image: https://whatsync.app/opengraph-image?84b113d7734fa0d6
json_schemas:
- name: SendTemplateRequest
  property_count: 5
  slug: whatsync-app-send-template-request
jsonld:
- class_count: 4
  name: Whatsync App Context
  property_count: 14
  slug: whatsync-app-context
layout: provider
modified: '2026-10-30'
name: whatsync-app
nav: Providers
network: true
overview: 'whatsync-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Business and pricing API, Business templates (Attio workflows) API, and 7 more. Tagged areas include WhatsApp, Artificial Intelligence, ChatGPT, Claude, and Integration.


  The whatsync-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  whatsync-app''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 24 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: whatsync-app API Rules
  rule_count: 18
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 4
  slug: whatsync-app-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.68
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whatsync-app/whatsync-app-2026-11-03T150149.png
security:
- kind: authentication
  name: whatsync-app Authentication
  slug: whatsync-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: whatsync-app Domain Security
  slug: whatsync-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: send-message
  slug: whatsync-app-send-message
  url: https://artifacts.apis.io/whatsync-app/skills/whatsync-app-send-message.md
slug: whatsync-app
tags:
- WhatsApp
- Artificial Intelligence
- ChatGPT
- Claude
- Integration
- MCP
website: https://whatsync.app/
---
