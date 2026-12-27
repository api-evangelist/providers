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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Mailmodo Agentic Access
  operation_count: 29
  slug: mailmodo-agentic-access
  summary_line: 29 operations · 21 acting
api_count: 9
apis:
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: List campaigns, fetch reports, and trigger sends to individuals or lists
  name: Mailmodo Campaigns API
  phrasing_intents:
  - id: triggerCampaign
    intent: Send a transactional campaign to one person
    question: How do I send a transactional campaign to a single recipient?
  - id: bulkTriggerCampaign
    intent: Send a campaign to many recipients at once
    question: Can I send a campaign to a whole list of recipients in one request?
  - id: listCampaigns
    intent: List campaigns in the workspace
    question: Which campaigns are configured in my workspace?
  - id: getCampaignReport
    intent: Get delivery and engagement metrics for a campaign
    question: How many people opened and clicked my campaign?
  phrasing_ops: 4
  slug: mailmodo-campaigns-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: Manage the named contact lists used for segmentation and campaigns
  name: Mailmodo Contact Lists API
  phrasing_intents:
  - id: getAllContactLists
    intent: List contact lists
    question: What contact lists exist in my workspace?
  phrasing_ops: 1
  slug: mailmodo-contact-lists-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: Add, remove, archive, unsubscribe, resubscribe, and look up contacts
  name: Mailmodo Contacts API
  phrasing_intents:
  - id: post-contacts-unsubscribe
    intent: Suppress a contact from all emails
    question: How do I stop a contact from receiving any further emails?
  - id: postContactsUpdateSubscription
    intent: Resubscribe or unsubscribe a contact from email types
    question: How do I resubscribe a contact to some email types?
  - id: postContactsResubscribe
    intent: Resubscribe a suppressed contact
    question: How do I bring back a contact I completely unsubscribed?
  - id: delete
    intent: Archive a contact by email
    question: How do I archive a contact using their email address?
  - id: addContactToList
    intent: Add a contact to a list
    question: How do I add a single contact to a contact list?
  - id: addContactsToListBatch
    intent: Add many contacts to a list in one request
    question: How do I add thousands of contacts to a list at once?
  - id: removeContactFromList
    intent: Remove a contact from a list
    question: How do I take a contact off a list but keep their record?
  - id: unsubscribeContact
    intent: Unsubscribe a contact across the workspace
    question: How do I mark a contact as unsubscribed across the whole workspace?
  phrasing_ops: 11
  slug: mailmodo-contacts-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: Send custom user events into Mailmodo journeys and segments
  name: Mailmodo Events API
  phrasing_intents:
  - id: addEvent
    intent: Send a custom user event
    question: How do I send a custom event so a user gets enrolled in a journey?
  phrasing_ops: 1
  slug: mailmodo-events-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: List interactive AMP email templates available on the workspace
  name: Mailmodo Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List interactive AMP email templates
    question: Which interactive AMP email templates are available on my workspace?
  phrasing_ops: 1
  slug: mailmodo-templates-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The AddEvent API from Mailmodo — 1 operation(s) for addevent.
  name: Mailmodo Add Event API
  phrasing_intents:
  - id: post-add-event
    intent: Record a custom event for a contact
    question: How do I track a custom event like a purchase or signup for a contact?
  phrasing_ops: 1
  slug: mailmodo-addevent-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The AddToList API from Mailmodo — 2 operation(s) for addtolist.
  name: Mailmodo Add To List API
  phrasing_intents:
  - id: post-user
    intent: Add a contact to a list without emailing
    question: How do I add a new subscriber to a list without sending them an email?
  - id: postAddToListBatch
    intent: Bulk add contacts to a list
    question: Can I add up to 100 contacts to a list in one call?
  phrasing_ops: 2
  slug: mailmodo-addtolist-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The BulktriggerCampaign API from Mailmodo — 1 operation(s) for bulktriggercampaign.
  name: Mailmodo Bulktrigger Campaign API
  phrasing_intents:
  - id: post-bulkTriggerCampaign
    intent: Broadcast a triggered campaign to a list
    question: How do I send a triggered campaign to a whole contact list in one request?
  phrasing_ops: 1
  slug: mailmodo-bulktriggercampaign-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The GetAllContactLists API from Mailmodo — 1 operation(s) for getallcontactlists.
  name: Mailmodo Get All Contact Lists API
  phrasing_intents:
  - id: get-getAllContatLists
    intent: List all contact lists
    question: How do I get a list of all the contact lists in my Mailmodo account?
  phrasing_ops: 1
  slug: mailmodo-getallcontactlists-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The GetAllTemplates API from Mailmodo — 1 operation(s) for getalltemplates.
  name: Mailmodo Get All Templates API
  phrasing_intents:
  - id: get-getAllTemplates
    intent: List all active email templates
    question: Which templates are in my Mailmodo account?
  phrasing_ops: 1
  slug: mailmodo-getalltemplates-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The GetContactDetails API from Mailmodo — 1 operation(s) for getcontactdetails.
  name: Mailmodo Get Contact Details API
  phrasing_intents:
  - id: get-getContactDetails?email=gursahay@mailmodo.com
    intent: Get a contact's details by email
    question: How do I look up a subscriber's details from their email address?
  phrasing_ops: 1
  slug: mailmodo-getcontactdetails-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The Hooks API from Mailmodo — 2 operation(s) for hooks.
  name: Mailmodo Hooks API
  phrasing_intents:
  - id: post-hooks-start-journey-id
    intent: Add a user to a journey
    question: How do I start a journey for a contact from my system?
  - id: post-hooks-abort-journey-id
    intent: Abort a journey for a user
    question: Can I stop a journey for a contact?
  phrasing_ops: 2
  slug: mailmodo-hooks-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The RemoveFromList API from Mailmodo — 1 operation(s) for removefromlist.
  name: Mailmodo Remove From List API
  phrasing_intents:
  - id: postRemoveFromList
    intent: Remove a contact from a list
    question: How do I remove a subscriber from a Mailmodo list?
  phrasing_ops: 1
  slug: mailmodo-removefromlist-api
- baseURL: https://api.mailmodo.com
  baseurl_source: declared
  description: The TriggerCampaign API from Mailmodo — 1 operation(s) for triggercampaign.
  name: Mailmodo Trigger Campaign API
  phrasing_intents:
  - id: post-triggerCampaign-campaign-id
    intent: Send a campaign email to a contact
    question: How do I send a campaign email to a single contact from my system?
  phrasing_ops: 1
  slug: mailmodo-triggercampaign-api
artifact_total: 87
asyncapis:
- description: ''
  name: Mailmodo Webhooks
  slug: mailmodo-webhooks
collections:
- collection_type: postman
  name: Mailmodo Campaigns API
  slug: postman-mailmodo-campaigns-api
- collection_type: postman
  name: Mailmodo Campaigns Contact Lists API
  slug: postman-mailmodo-contact-lists-api
- collection_type: postman
  name: Mailmodo Campaigns Contacts API
  slug: postman-mailmodo-contacts-api
- collection_type: postman
  name: Mailmodo Campaigns Events API
  slug: postman-mailmodo-events-api
- collection_type: postman
  name: Mailmodo Campaigns Templates API
  slug: postman-mailmodo-templates-api
- collection_type: open
  name: Mailmodo Campaigns API
  slug: open-mailmodo-campaigns-api
- collection_type: open
  name: Mailmodo Campaigns Contact Lists API
  slug: open-mailmodo-contact-lists-api
- collection_type: open
  name: Mailmodo Campaigns Contacts API
  slug: open-mailmodo-contacts-api
- collection_type: open
  name: Dynamic form
  slug: open-mailmodo-dynamic-form-api
- collection_type: open
  name: Mailmodo Campaigns Events API
  slug: open-mailmodo-events-api
- collection_type: open
  name: Repeatable Block
  slug: open-mailmodo-repeatable-block-api
- collection_type: open
  name: Mailmodo Campaigns Templates API
  slug: open-mailmodo-templates-api
- collection_type: open
  name: User Journeys
  slug: open-mailmodo-user-journeys-api
- collection_type: open
  name: Mailmodo API
  slug: open-mailmodo
common:
- group: other
  href: https://artifacts.apis.io/mailmodo/capabilities/mailmodo-capability-edges.yml
  title: Mailmodo Business Capability Map
  type: CapabilityMap
  url: capabilities/mailmodo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/overlays/mailmodo-user-journeys-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailmodo-user-journeys-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailmodo/overlays/mailmodo-dynamic-form-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailmodo-dynamic-form-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailmodo/overlays/mailmodo-repeatable-block-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailmodo-repeatable-block-api-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mailmodo/mailmodo-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mailmodo/mailmodo-mcp/releases
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/mailmodo/mailmodo-mcp/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mailmodo/overview
- group: agent
  href: https://artifacts.apis.io/mailmodo/agentic-access/mailmodo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailmodo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/security/mailmodo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailmodo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/security/mailmodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailmodo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/authentication/mailmodo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailmodo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mailmodo.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mailmodo.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mailmodo.com/
- group: operate
  title: ''
  type: Support
  url: https://support.mailmodo.com/
- group: start
  title: ''
  type: Signup
  url: https://manage.mailmodo.com/auth/signup
- group: start
  title: ''
  type: Portal
  url: https://manage.mailmodo.com/
- group: start
  title: ''
  type: Console
  url: https://manage.mailmodo.com/app/settings/apikey
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailmodo.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailmodo.com/gdpr/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailmodo.com/gdpr/privacypolicy/
- group: company
  title: ''
  type: Blog
  url: https://www.mailmodo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailmodo
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/mailmodo/mailmodo-mcp
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/mailmodo/refs/heads/main/rules/mailmodo-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/mailmodo/refs/heads/main/vocabulary/mailmodo-vocabulary.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/mailmodo/refs/heads/main/plans/mailmodo-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/mailmodo/refs/heads/main/rate-limits/mailmodo-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/mailmodo/refs/heads/main/finops/mailmodo-finops.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/packages/mailmodo-packages.yml
  title: ''
  type: Packages
  url: packages/mailmodo-packages.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/packages/mailmodo-packages.yml
  title: ''
  type: SDKs
  url: packages/mailmodo-packages.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/cli/mailmodo-cli.yml
  title: ''
  type: CLI
  url: cli/mailmodo-cli.yml
- group: agent
  href: https://artifacts.apis.io/mailmodo/mcp/mailmodo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailmodo-mcp.yml
- group: build
  href: https://artifacts.apis.io/mailmodo/mcp/mailmodo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mailmodo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mailmodo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mailmodo/llms/mailmodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailmodo-llms.txt
- group: design
  href: https://artifacts.apis.io/mailmodo/conventions/mailmodo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailmodo-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/errors/mailmodo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailmodo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/data-model/mailmodo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailmodo-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/lifecycle/mailmodo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailmodo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailmodo.com/
- group: start
  href: https://artifacts.apis.io/mailmodo/sandbox/mailmodo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mailmodo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/conformance/mailmodo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailmodo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mailmodo/security/mailmodo-trust-center.yml
  title: ''
  type: Compliance
  url: security/mailmodo-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mailmodo/asyncapi/mailmodo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailmodo-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mailmodo.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mailmodo.com/developers/8e957152b6128-getting-started-with-mailmodo-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.mailmodo.com/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/mailmodo/overview
- group: commercial
  href: https://artifacts.apis.io/mailmodo/terms/mailmodo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailmodo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/privacy/mailmodo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailmodo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/compliance/mailmodo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mailmodo-compliance.yml
- group: other
  href: https://artifacts.apis.io/mailmodo/eligibility/mailmodo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailmodo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailmodo/ai-preferences/mailmodo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailmodo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mailmodo/data-license/mailmodo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailmodo-data-license.yml
created: '2026-05-25'
description: Mailmodo is an AI-powered interactive email marketing and automation platform headquartered in Bengaluru with a presence in San Francisco. It pioneered AMP-for-Email at scale, letting brands embed forms, quizzes, polls, carousels, and calendars directly inside the inbox to drive engagement and conversions without a landing-page round-trip. The platform layers AI assistance on top of campaigns, journeys, segmentation, and analytics, and exposes a REST API for contact management, transactional sends, broadcast and bulk triggers, custom event ingestion, and campaign reporting.
examples:
- key_count: 2
  name: Mailmodo Add Contact Example
  slug: mailmodo-add-contact-example
- key_count: 2
  name: Mailmodo Add Event Example
  slug: mailmodo-add-event-example
- key_count: 2
  name: Mailmodo Trigger Campaign Example
  slug: mailmodo-trigger-campaign-example
features:
- description: Embed forms, quizzes, polls, carousels, calendars, and other interactive widgets directly inside the email so recipients act without leaving the inbox.
  name: Interactive AMP-for-Email
- description: Generate on-brand HTML/AMP templates from a prompt.
  name: AI Email Template Generator
- description: Compose multi-step journeys from natural-language descriptions.
  name: AI Automation Builder
- description: Translate plain-language audience descriptions into contact segments.
  name: AI Segment Generator
- description: Summarize and recommend next steps from campaign metrics.
  name: AI Campaign Analyzer
- description: Trigger campaigns per recipient with merge data.
  name: Transactional Email API
- description: Send a campaign to many recipients in a single API call.
  name: Bulk Campaign Trigger
- description: Hands-on deliverability service for high-volume senders.
  name: Managed Deliverability
finops:
- has_sources: true
  method: derived
  name: Mailmodo Finops
  primary_unit: 500 contacts
  service_category: ''
  slug: mailmodo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailmodo.png
integrations:
- description: Sync contacts and trigger Mailmodo campaigns from HubSpot.
  name: HubSpot
- description: CRM data sync and campaign triggers.
  name: Salesforce
- description: Ecommerce contact and order event sync.
  name: Shopify
- description: No-code automations across thousands of apps.
  name: Zapier
- description: Visual workflow automation.
  name: Make (Integromat)
- description: Customer messaging platform sync.
  name: Customer.io
- description: Cross-channel engagement platform sync.
  name: MoEngage
- description: Customer engagement platform sync.
  name: WebEngage
- description: CRM sync for SMB use cases.
  name: Zoho CRM
- description: Freshworks CRM and marketing automation sync.
  name: Freshsales / Freshmarketer
- description: Mobile-first engagement platform sync.
  name: CleverTap
- description: Booking event sync into journeys.
  name: Calendly
- description: Webinar registrant sync.
  name: Zoom
- description: Workflow automation integration.
  name: Pabbly
json_schemas:
- name: Mailmodo Campaign
  property_count: 10
  slug: mailmodo-campaign
- name: Mailmodo Contact
  property_count: 8
  slug: mailmodo-contact
- name: Mailmodo Custom Event
  property_count: 4
  slug: mailmodo-event
- name: Mailmodo Template
  property_count: 6
  slug: mailmodo-template
json_structures:
- name: Mailmodo Campaign Structure
  property_count: 0
  slug: mailmodo-campaign-structure
- name: Mailmodo Contact Structure
  property_count: 0
  slug: mailmodo-contact-structure
jsonld:
- class_count: 16
  name: Mailmodo Context
  property_count: 0
  slug: mailmodo-context
layout: provider
mcp_servers:
- description: Mailmodo ships a first-party Model Context Protocol server for its public REST API. It is available BOTH as a hosted remote endpoint an MCP client can POST to today and as a local stdio package (npx /
  name: Mailmodo MCP Server
  slug: mailmodo-mcp-server
modified: '2026-08-13'
name: Mailmodo
nav: Providers
network: true
overview: 'Mailmodo publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Campaigns API, Contact Lists API, Contacts API, and 11 more. Tagged areas include Email, Interactive Email, AMP for Email, Marketing Automation, and Transactional Email.


  The Mailmodo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mailmodo''s developer surface includes authentication, documentation, API reference, support, signup flow, developer portal, developer console, and 49 more developer resources.'
plans:
- name: Mailmodo Plans Pricing
  plan_count: 3
  slug: mailmodo-plans-pricing
- name: Mailmodo Price Estimates
  plan_count: 0
  slug: mailmodo-price-estimates
random_paper: 10
rate_limits:
- limit_count: 0
  name: Mailmodo Rate Limits
  slug: mailmodo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mailmodo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mailmodo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Mailmodo API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: mailmodo-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: base
      contribution: -4.08
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.85
  coverage:
    artifact_dirs: 47
    catalog_earned: 76.5
    catalog_earned_first_party: 12.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 72.4
    developer_ergonomics: 58.1
    discoverability: 80.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  open_source:
    applies: true
    score: 25.0
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mailmodo/mailmodo-2026-06-20T184904.png
security:
- kind: authentication
  name: Mailmodo Authentication
  slug: mailmodo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mailmodo Domain Security
  slug: mailmodo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mailmodo Trust Center
  slug: mailmodo-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 6
skills:
- name: mailmodo-broadcast-campaign-to-list
  slug: mailmodo-broadcast-campaign-to-list
  url: https://artifacts.apis.io/mailmodo/skills/mailmodo-broadcast-campaign-to-list.md
- name: mailmodo-campaign-reporting
  slug: mailmodo-campaign-reporting
  url: https://artifacts.apis.io/mailmodo/skills/mailmodo-campaign-reporting.md
- name: mailmodo-event-driven-journey
  slug: mailmodo-event-driven-journey
  url: https://artifacts.apis.io/mailmodo/skills/mailmodo-event-driven-journey.md
- name: mailmodo-manage-subscriptions
  slug: mailmodo-manage-subscriptions
  url: https://artifacts.apis.io/mailmodo/skills/mailmodo-manage-subscriptions.md
- name: mailmodo-send-transactional-email
  slug: mailmodo-send-transactional-email
  url: https://artifacts.apis.io/mailmodo/skills/mailmodo-send-transactional-email.md
- name: mailmodo-sync-contacts
  slug: mailmodo-sync-contacts
  url: https://artifacts.apis.io/mailmodo/skills/mailmodo-sync-contacts.md
slug: mailmodo
solutions:
- description: Cart recovery, product launches, post-purchase journeys with AMP forms.
  name: Ecommerce
- description: Onboarding, activation, NPS, and feature-adoption journeys.
  name: SaaS
- description: Interactive newsletters with embedded polls and content carousels.
  name: Media & Newsletter
- description: Managed deliverability with custom SLAs.
  name: Enterprise Marketing
tags:
- Email
- Interactive Email
- AMP for Email
- Marketing Automation
- Transactional Email
- Campaigns
- Journeys
- Customer Engagement
use_cases:
- description: Capture survey, lead, and feedback responses inline.
  name: Interactive Forms in Email
- description: Drive engagement and sales via in-email quizzes and games.
  name: Quizzes & Gamification
- description: Automate welcome, activation, and re-engagement flows.
  name: Lifecycle & Onboarding Journeys
- description: Order confirmations, receipts, password resets driven by API.
  name: Transactional & Triggered Email
- description: Send rich interactive newsletters to large contact lists.
  name: Newsletters & Broadcasts
website: https://www.mailmodo.com
---
