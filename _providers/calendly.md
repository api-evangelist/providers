---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Calendly Agentic Access
  operation_count: 65
  slug: calendly-agentic-access
  summary_line: 65 operations · 22 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: 'The Calendly Webhook API enables developers to receive real-time notifications when scheduling events occur in Calendly. By creating webhook subscriptions, applications can automatically receive data '
  name: Calendly Webhook API
  slug: webhook-api
- description: 'The Calendly Embed API allows developers to integrate Calendly scheduling pages directly into their websites and applications. It supports inline embeds, popup widgets, and popup text options, giving '
  name: Calendly Embed API
  slug: embed-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: Endpoints for viewing available times for event types and managing user availability schedules.
  name: Calendly Availability API
  phrasing_intents:
  - id: availability_get-user-availability-schedule
    intent: Get a user's availability schedule
    question: What days and times is a given user's availability schedule set to?
  - id: availability_get-event-type-availability
    intent: Get an event type's availability
    question: What times are set as available for a given event type?
  - id: availability_update-event-type-availability
    intent: Update an event type's availability
    question: How do I change the available hours for an event type?
  - id: availability_list-user-availability-schedules
    intent: List a user's availability schedules
    question: Which availability schedules does a user have?
  - id: availability_list-user-busy-times
    intent: List a user's busy times
    question: When is a user already booked during a date range?
  phrasing_ops: 5
  slug: calendly-availability-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: Endpoints for listing and retrieving organization groups.
  name: Calendly Groups API
  phrasing_intents:
  - id: groups_get-group
    intent: Get a group
    question: What are the details of a group?
  - id: groups_get-group-relationship
    intent: Get a group relationship
    question: What is a group relationship?
  - id: groups_list-group-relationships
    intent: List group relationships
    question: Who is a member of a group?
  - id: groups_list-groups
    intent: List groups in an organization
    question: Which groups exist in my organization?
  phrasing_ops: 4
  slug: calendly-groups-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: Endpoints for managing organization memberships, invitations, and organization-level settings.
  name: Calendly Organizations API
  phrasing_intents:
  - id: organizations_get-organization
    intent: Get an organization
    question: What are the details of a Calendly organization?
  - id: organizations_get-organization-invitation
    intent: Get an organization invitation
    question: Has a pending organization invitation been sent to a member?
  - id: organizations_revoke-organization-invitation
    intent: Revoke an organization invitation
    question: How do I cancel an invitation sent to a member of my organization?
  - id: organizations_get-organization-membership
    intent: Get a user's organization membership
    question: What role does a user hold in an organization?
  - id: organizations_delete-organization-membership
    intent: Remove a user from an organization
    question: How do I remove someone from my organization?
  - id: organizations_get-team
    intent: Get a team
    question: What are the details of one team in an organization?
  - id: organizations_create-organization-invitation
    intent: Invite a user to an organization
    question: How do I invite someone to join my organization?
  - id: organizations_list-organization-invitations
    intent: List organization invitations
    question: Which invitations have been sent to members of my organization?
  phrasing_ops: 10
  slug: calendly-organizations-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: Endpoints for creating and managing shareable scheduling links.
  name: Calendly Shares API
  phrasing_intents:
  - id: shares_create-share
    intent: Customize and share a one-on-one event
    question: Can I customize a one-on-one event for a specific invitee without creating a new event type?
  phrasing_ops: 1
  slug: calendly-shares-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: Endpoints for retrieving user information and managing user accounts within Calendly.
  name: Calendly Users API
  phrasing_intents:
  - id: users_get-current-user
    intent: Get my own user account
    question: Which user account is my API token signed in as?
  - id: users_get-user
    intent: Get a user's profile
    question: How do I look up another user's profile by UUID?
  phrasing_ops: 2
  slug: calendly-users-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The activityLog API from Calendly — 1 operation(s) for activitylog.
  name: Calendly Activity Log API
  phrasing_intents:
  - id: activityLog_list-activity-log-entries
    intent: List account activity log entries
    question: Who changed settings in my account recently?
  phrasing_ops: 1
  slug: calendly-activitylog-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The contacts API from Calendly — 4 operation(s) for contacts.
  name: Calendly Contacts API
  phrasing_intents:
  - id: contacts_create-contact
    intent: Create a contact
    question: How do I add a new person to my contacts?
  - id: contacts_list-contacts
    intent: List contacts
    question: How do I find a contact by email address?
  - id: contacts_delete-contacts-uuid
    intent: Delete a contact
    question: How do I remove a contact?
  - id: contacts_get-contact
    intent: Get a contact
    question: What are the details of a specific contact?
  - id: contacts_patch-contacts-uuid
    intent: Update a contact
    question: How do I change a contact's email address?
  - id: contacts_get-contact-custom-field-definition
    intent: Get a contact custom field definition
    question: What does a particular custom field on contacts look like?
  - id: contacts_list-contact-custom-field-definitions
    intent: List contact custom field definitions
    question: What custom fields are defined for contacts?
  phrasing_ops: 7
  slug: calendly-contacts-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The dataCompliance API from Calendly — 2 operation(s) for datacompliance.
  name: Calendly Data Compliance API
  phrasing_intents:
  - id: dataCompliance_delete-invitee-data
    intent: Delete invitee data from booked events
    question: How do I remove an invitee's data from every event they booked?
  - id: dataCompliance_delete-scheduled-event-data
    intent: Delete scheduled event data
    question: How do I delete data for scheduled events within a date range?
  phrasing_ops: 2
  slug: calendly-datacompliance-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The eventTypes API from Calendly — 5 operation(s) for eventtypes.
  name: Calendly Event Types API
  phrasing_intents:
  - id: eventTypes_create-event-type
    intent: Create a meeting event type
    question: How do I create a new recurring meeting type for a team member?
  - id: eventTypes_list-event-types
    intent: List my event types
    question: Which meeting types have I set up for scheduling?
  - id: eventTypes_create-one-off-event-type
    intent: Schedule a one-off meeting
    question: Can I schedule a single meeting for a host on a specific date?
  - id: eventTypes_get-event-type
    intent: Get an event type
    question: What are the settings of a particular event type?
  - id: eventTypes_update-event-type
    intent: Update an event type
    question: Can I change the duration or description of an existing event type?
  - id: eventTypes_list-event-type-available-times
    intent: List available times for an event type
    question: When is a host free to meet within a date range?
  - id: eventTypes_list-event-type-memberships
    intent: List who hosts an event type
    question: Which hosts are assigned to a given event type?
  phrasing_ops: 7
  slug: calendly-eventtypes-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The Locations API from Calendly — 1 operation(s) for locations.
  name: Calendly Locations API
  phrasing_intents:
  - id: locations_list-user-locations
    intent: List a user's meeting locations
    question: What meeting locations have I configured?
  phrasing_ops: 1
  slug: calendly-locations-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The notetaker API from Calendly — 3 operation(s) for notetaker.
  name: Calendly Notetaker API
  phrasing_intents:
  - id: notetaker_delete-meeting-recaps-uuid
    intent: Delete a meeting recap
    question: Can I delete a meeting recap I no longer need?
  - id: notetaker_get-meeting-recaps-uuid-recap
    intent: Get a meeting recap
    question: Can I read the recap written for a meeting?
  - id: notetaker_update-meeting-recaps-uuid
    intent: Update a meeting recap
    question: Can I edit the summary or action items in a recap?
  - id: notetaker_get-transcript-meeting-recaps
    intent: Get a meeting transcript
    question: Can I get the full transcript of a meeting?
  - id: notetaker_list-meeting-recaps
    intent: List meeting recaps
    question: Which meetings have recaps available?
  phrasing_ops: 5
  slug: calendly-notetaker-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The outgoingCommunications API from Calendly — 1 operation(s) for outgoingcommunications.
  name: Calendly Outgoing Communications API
  phrasing_intents:
  - id: outgoingCommunications_list-outgoing-communications
    intent: List outgoing SMS and email messages
    question: Which SMS and email messages has my organization sent?
  phrasing_ops: 1
  slug: calendly-outgoingcommunications-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The routingForms API from Calendly — 4 operation(s) for routingforms.
  name: Calendly Routing Forms API
  phrasing_intents:
  - id: routingForms_get-routing-form
    intent: Get a routing form
    question: What are the questions and settings of a routing form?
  - id: routingForms_get-routing-form-submission
    intent: Get one routing form submission
    question: How do I fetch a single routing form submission by its UUID?
  - id: routingForms_list-routing-form-submissions
    intent: List routing form submissions
    question: Which routing form submissions have been received for a form?
  - id: routingForms_list-routing-forms
    intent: List routing forms
    question: What routing forms exist in my organization?
  phrasing_ops: 4
  slug: calendly-routingforms-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The scheduledEvents API from Calendly — 8 operation(s) for scheduledevents.
  name: Calendly Scheduled Events API
  phrasing_intents:
  - id: scheduledEvents_create-scheduled-event-cancellation
    intent: Cancel a scheduled event
    question: How do I cancel a scheduled event by its UUID?
  - id: scheduledEvents_create-event-invitee
    intent: Book an invitee directly into an event
    question: Can I book a new invitee into an event type without the Calendly UI?
  - id: scheduledEvents_create-invitee-no-show
    intent: Mark an invitee as a no-show
    question: How do I mark an invitee as a no-show without canceling the event?
  - id: scheduledEvents_delete-invitee-no-show
    intent: Remove an invitee no-show record
    question: How do I undo marking an invitee as a no-show?
  - id: scheduledEvents_get-invitee-no-show
    intent: Get an invitee no-show record
    question: What does a specific invitee no-show record contain?
  - id: scheduledEvents_get-scheduled-event
    intent: Get a scheduled event
    question: What are the details of a scheduled event?
  - id: scheduledEvents_get-event-invitee
    intent: Get one invitee on an event
    question: What are the details of a single invitee on an event?
  - id: scheduledEvents_list-event-invitees
    intent: List invitees on an event
    question: Who are the invitees on a scheduled event?
  phrasing_ops: 9
  slug: calendly-scheduledevents-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The Webhooks API from Calendly — 3 operation(s) for webhooks.
  name: Calendly Webhooks API
  phrasing_intents:
  - id: webhooks_create-webhook-subscription
    intent: Subscribe a URL to webhook events
    question: How do I get notified when a meeting is booked?
  - id: webhooks_list-webhook-subscriptions
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to on my organization?
  - id: webhooks_delete-webhook-subscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending events?
  - id: webhooks_get-webhook-subscription
    intent: Get a webhook subscription
    question: What events is a particular webhook subscribed to?
  - id: webhooks_get-sample-webhook-data
    intent: Get sample webhook payload
    question: What does a sample webhook payload look like for a scheduled event?
  phrasing_ops: 5
  slug: calendly-webhooks-api
- baseURL: https://api.calendly.com
  baseurl_source: declared
  description: The Scheduling Links API from Calendly — 1 operation(s) for scheduling links.
  name: Calendly Scheduling Links API
  phrasing_intents:
  - id: schedulingLinks_create-scheduling-link
    intent: Create a single-use scheduling link
    question: Can I create a one-time scheduling link that only books one event?
  phrasing_ops: 1
  slug: calendly-scheduling-links-api
artifact_total: 113
asyncapis:
- description: 'The Calendly Webhook API enables developers to receive real-time notifications when scheduling events occur in Calendly. By creating webhook subscriptions, applications can automatically receive data '
  name: Calendly Webhook Events
  slug: calendly-webhook-api-asyncapi
- description: ''
  name: Calendly Webhooks
  slug: calendly-webhooks
collections:
- collection_type: open
  name: Calendly Scheduling Activity Log API
  slug: open-calendly-activity-log-api
- collection_type: open
  name: Calendly Scheduling Activity Log Availability API
  slug: open-calendly-availability-api
- collection_type: open
  name: Calendly Scheduling Activity Log Data Compliance API
  slug: open-calendly-data-compliance-api
- collection_type: open
  name: Calendly Scheduling Activity Log Event Types API
  slug: open-calendly-event-types-api
- collection_type: open
  name: Calendly Scheduling Activity Log Groups API
  slug: open-calendly-groups-api
- collection_type: open
  name: Calendly Scheduling Activity Log Invitees API
  slug: open-calendly-invitees-api
- collection_type: open
  name: Calendly Scheduling Activity Log Organizations API
  slug: open-calendly-organizations-api
- collection_type: open
  name: Calendly Scheduling Activity Log Routing Forms API
  slug: open-calendly-routing-forms-api
- collection_type: open
  name: Calendly Scheduling Activity Log Scheduled Events API
  slug: open-calendly-scheduled-events-api
- collection_type: open
  name: Calendly Scheduling API
  slug: open-calendly-scheduling-api
- collection_type: open
  name: Calendly Scheduling Activity Log Shares API
  slug: open-calendly-shares-api
- collection_type: open
  name: Calendly Scheduling Activity Log Users API
  slug: open-calendly-users-api
- collection_type: open
  name: Calendly Scheduling Activity Log Webhook Subscriptions API
  slug: open-calendly-webhook-subscriptions-api
common:
- group: auth
  href: https://artifacts.apis.io/calendly/scopes/calendly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/calendly-scopes.yml
- group: design
  href: https://artifacts.apis.io/calendly/rules/calendly-rules.yml
  title: ''
  type: Spectral
  url: rules/calendly-rules.yml
- group: design
  href: https://artifacts.apis.io/calendly/rules/calendly-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/calendly-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/calendly/rules/calendly-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/calendly-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/calendly/vocabulary/calendly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/calendly-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/calendly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/calendly/asyncapi/calendly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/calendly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/calendly/asyncapi/calendly-webhook-api-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/calendly-webhook-api-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/calendly/data-model/calendly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/calendly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/calendly/changelog/calendly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/calendly-changelog.yml
- group: design
  href: https://artifacts.apis.io/calendly/conventions/calendly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calendly-conventions.yml
- group: design
  href: https://artifacts.apis.io/calendly/errors/calendly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calendly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calendly/conformance/calendly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calendly-conformance.yml
- group: other
  href: https://artifacts.apis.io/calendly/overlays/calendly-activitylog-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/calendly-activitylog-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/calendly/llms/calendly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calendly-llms.txt
- group: agent
  href: https://artifacts.apis.io/calendly/mcp/calendly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calendly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/calendly/well-known/calendly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calendly-well-known.yml
- group: other
  href: https://artifacts.apis.io/calendly/hosts/calendly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calendly-hosts.yml
- group: build
  href: https://artifacts.apis.io/calendly/integrations/calendly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/calendly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/calendly/vendors/calendly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calendly-vendors.yml
- group: build
  href: https://artifacts.apis.io/calendly/packages/calendly-packages.yml
  title: ''
  type: SDKs
  url: packages/calendly-packages.yml
- group: build
  href: https://artifacts.apis.io/calendly/packages/calendly-packages.yml
  title: ''
  type: Packages
  url: packages/calendly-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://calendly.com/help
- group: auth
  title: ''
  type: Security
  url: https://calendly.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://calendly.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://calendly.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://calendly.com/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.calendly.com/docs/getting-started/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.calendly.com/docs/getting-started/introduction.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/calendly/overview
- group: commercial
  href: https://artifacts.apis.io/calendly/plans/calendly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calendly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/calendly/rate-limits/calendly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calendly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/calendly/finops/calendly-finops.yml
  title: ''
  type: FinOps
  url: finops/calendly-finops.yml
- group: other
  href: https://artifacts.apis.io/calendly/capabilities/calendly-capability-edges.yml
  title: Calendly Business Capability Map
  type: CapabilityMap
  url: capabilities/calendly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/calendly/agentic-access/calendly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calendly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calendly/security/calendly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/calendly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calendly/security/calendly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calendly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/calendly/authentication/calendly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calendly-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/calendly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/calendly
- group: start
  title: ''
  type: Portal
  url: https://developer.calendly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.calendly.com/api-docs
- group: company
  title: ''
  type: Website
  url: https://calendly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calendly.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calendly.com/terms
- group: company
  title: ''
  type: Blog
  url: https://calendly.com/blog
- group: start
  title: ''
  type: Login
  url: https://calendly.com/login
- group: design
  href: https://artifacts.apis.io/calendly/json-ld/calendly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/calendly-context.jsonld
- group: docs
  href: https://artifacts.apis.io/calendly/json-schema/calendly-event-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/calendly-event-type-schema.json
- group: docs
  href: https://artifacts.apis.io/calendly/json-schema/calendly-scheduled-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/calendly-scheduled-event-schema.json
- group: docs
  href: https://artifacts.apis.io/calendly/json-schema/calendly-invitee-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/calendly-invitee-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.calendly.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/calendly/terms/calendly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calendly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calendly/privacy/calendly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calendly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calendly/eligibility/calendly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calendly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calendly/ai-preferences/calendly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calendly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calendly/data-license/calendly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calendly-data-license.yml
created: '2026-03-20'
description: Calendly is a scheduling automation platform that helps individuals, teams, and organizations automate the meeting lifecycle by removing the back-and-forth of scheduling. Their developer platform provides APIs for programmatically managing scheduling workflows, receiving real-time event notifications via webhooks, and embedding scheduling interfaces directly into third-party applications.
finops:
- has_sources: true
  method: generated
  name: Calendly Finops
  primary_unit: seat
  service_category: Productivity / Scheduling SaaS
  slug: calendly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/calendly.png
json_schemas:
- name: activityLog_list-activity-log-entries_Response_200
  property_count: 5
  slug: calendly-activity-log-list-activity-log-entries-response-200
- name: availability_get-event-type-availability_Response_200
  property_count: 2
  slug: calendly-availability-get-event-type-availability-response-200
- name: availability_list-user-availability-schedules_Response_200
  property_count: 1
  slug: calendly-availability-list-user-availability-schedules-response-200
- name: availability_list-user-busy-times_Response_200
  property_count: 1
  slug: calendly-availability-list-user-busy-times-response-200
- name: availability_update-event-type-availability_Response_200
  property_count: 1
  slug: calendly-availability-update-event-type-availability-response-200
- name: Contacts_list-contact-custom-field-definitions_Response_200
  property_count: 1
  slug: calendly-contacts-list-contact-custom-field-definitions-response-200
- name: Contacts_list-contacts_Response_200
  property_count: 2
  slug: calendly-contacts-list-contacts-response-200
- name: ContactsPostRequestBodyContentApplicationJsonSchemaCustomFieldsItems
  property_count: 2
  slug: calendly-contacts-post-request-body-content-application-json-schema-custom-fields-items
- name: ContactsUuidPatchRequestBodyContentApplicationJsonSchemaCustomFieldsItems
  property_count: 2
  slug: calendly-contacts-uuid-patch-request-body-content-application-json-schema-custom-fields-items
- name: dataCompliance_delete-invitee-data_Response_202
  property_count: 0
  slug: calendly-data-compliance-delete-invitee-data-response-202
- name: dataCompliance_delete-scheduled-event-data_Response_202
  property_count: 0
  slug: calendly-data-compliance-delete-scheduled-event-data-response-202
- name: Email
  property_count: 2
  slug: calendly-email
- name: EventTypeAvailabilitySchedulesPatchRequestBodyContentApplicationJsonSchemaAvailabilityRule
  property_count: 3
  slug: calendly-event-type-availability-schedules-patch-request-body-content-application-json-schema-availability-rule
- name: EventTypeAvailabilitySchedulesPatchRequestBodyContentApplicationJsonSchemaAvailabilitySetting
  property_count: 0
  slug: calendly-event-type-availability-schedules-patch-request-body-content-application-json-schema-availability-setting
- name: Calendly Event Type
  property_count: 20
  slug: calendly-event-type
- name: eventTypes_list-event-type-available-times_Response_200
  property_count: 1
  slug: calendly-event-types-list-event-type-available-times-response-200
- name: eventTypes_list-event-type-memberships_Response_200
  property_count: 2
  slug: calendly-event-types-list-event-type-memberships-response-200
- name: eventTypes_list-event-types_Response_200
  property_count: 2
  slug: calendly-event-types-list-event-types-response-200
- name: EventTypesUuidPatchRequestBodyContentApplicationJsonSchemaLocale
  property_count: 0
  slug: calendly-event-types-uuid-patch-request-body-content-application-json-schema-locale
- name: groups_get-group-relationship_Response_200
  property_count: 1
  slug: calendly-groups-get-group-relationship-response-200
- name: groups_get-group_Response_200
  property_count: 1
  slug: calendly-groups-get-group-response-200
- name: groups_list-group-relationships_Response_200
  property_count: 2
  slug: calendly-groups-list-group-relationships-response-200
- name: groups_list-groups_Response_200
  property_count: 2
  slug: calendly-groups-list-groups-response-200
- name: InviteeLocation
  property_count: 0
  slug: calendly-invitee-location
- name: InviteeQuestionAndAnswer
  property_count: 3
  slug: calendly-invitee-question-and-answer
- name: Calendly Invitee
  property_count: 21
  slug: calendly-invitee
- name: InviteeTracking
  property_count: 6
  slug: calendly-invitee-tracking
- name: InviteesPostRequestBodyContentApplicationJsonSchemaInvitee
  property_count: 6
  slug: calendly-invitees-post-request-body-content-application-json-schema-invitee
- name: LocationConfiguration
  property_count: 4
  slug: calendly-location-configuration
- name: locations_list-user-locations_Response_200
  property_count: 1
  slug: calendly-locations-list-user-locations-response-200
- name: Notetaker_get-meeting-recaps-uuid-recap_Response_200
  property_count: 1
  slug: calendly-notetaker-get-meeting-recaps-uuid-recap-response-200
- name: Notetaker_get-transcript-meeting-recaps_Response_200
  property_count: 1
  slug: calendly-notetaker-get-transcript-meeting-recaps-response-200
- name: Notetaker_list-meeting-recaps_Response_200
  property_count: 2
  slug: calendly-notetaker-list-meeting-recaps-response-200
- name: Notetaker_update-meeting-recaps-uuid_Response_200
  property_count: 1
  slug: calendly-notetaker-update-meeting-recaps-uuid-response-200
- name: OneOffEventTypesPostRequestBodyContentApplicationJsonSchemaLocation
  property_count: 0
  slug: calendly-one-off-event-types-post-request-body-content-application-json-schema-location
- name: organizations_create-organization-invitation_Response_201
  property_count: 1
  slug: calendly-organizations-create-organization-invitation-response-201
- name: organizations_get-organization-invitation_Response_200
  property_count: 1
  slug: calendly-organizations-get-organization-invitation-response-200
- name: organizations_get-organization-membership_Response_200
  property_count: 1
  slug: calendly-organizations-get-organization-membership-response-200
- name: organizations_list-organization-invitations_Response_200
  property_count: 2
  slug: calendly-organizations-list-organization-invitations-response-200
- name: organizations_list-organization-memberships_Response_200
  property_count: 2
  slug: calendly-organizations-list-organization-memberships-response-200
- name: Organizations_list-teams_Response_200
  property_count: 2
  slug: calendly-organizations-list-teams-response-200
- name: outgoingCommunications_list-outgoing-communications_Response_200
  property_count: 3
  slug: calendly-outgoing-communications-list-outgoing-communications-response-200
- name: PhoneNumber
  property_count: 1
  slug: calendly-phone-number
- name: routingForms_get-routing-form_Response_200
  property_count: 1
  slug: calendly-routing-forms-get-routing-form-response-200
- name: routingForms_get-routing-form-submission_Response_200
  property_count: 1
  slug: calendly-routing-forms-get-routing-form-submission-response-200
- name: routingForms_list-routing-form-submissions_Response_200
  property_count: 2
  slug: calendly-routing-forms-list-routing-form-submissions-response-200
- name: routingForms_list-routing-forms_Response_200
  property_count: 2
  slug: calendly-routing-forms-list-routing-forms-response-200
- name: Calendly Scheduled Event
  property_count: 13
  slug: calendly-scheduled-event
- name: scheduledEvents_list-event-invitees_Response_200
  property_count: 2
  slug: calendly-scheduled-events-list-event-invitees-response-200
- name: scheduledEvents_list-scheduled-events_Response_200
  property_count: 2
  slug: calendly-scheduled-events-list-scheduled-events-response-200
- name: schedulingLinks_create-scheduling-link_Response_201
  property_count: 1
  slug: calendly-scheduling-links-create-scheduling-link-response-201
- name: shares_create-share_Response_201
  property_count: 1
  slug: calendly-shares-create-share-response-201
- name: SharesPostRequestBodyContentApplicationJsonSchemaAvailabilityRule
  property_count: 2
  slug: calendly-shares-post-request-body-content-application-json-schema-availability-rule
- name: SharesPostRequestBodyContentApplicationJsonSchemaLocationConfigurationsItems
  property_count: 5
  slug: calendly-shares-post-request-body-content-application-json-schema-location-configurations-items
- name: SharesPostRequestBodyContentApplicationJsonSchemaPeriodType
  property_count: 0
  slug: calendly-shares-post-request-body-content-application-json-schema-period-type
- name: users_get-current-user_Response_200
  property_count: 1
  slug: calendly-users-get-current-user-response-200
- name: users_get-user_Response_200
  property_count: 1
  slug: calendly-users-get-user-response-200
- name: WebhookPayload
  property_count: 4
  slug: calendly-webhook-payload
- name: WebhookSubscriptionsPostRequestBodyContentApplicationJsonSchemaEventsItems
  property_count: 0
  slug: calendly-webhook-subscriptions-post-request-body-content-application-json-schema-events-items
- name: WebhookSubscriptionsPostRequestBodyContentApplicationJsonSchemaScope
  property_count: 0
  slug: calendly-webhook-subscriptions-post-request-body-content-application-json-schema-scope
- name: webhooks_create-webhook-subscription_Response_201
  property_count: 1
  slug: calendly-webhooks-create-webhook-subscription-response-201
- name: webhooks_get-webhook-subscription_Response_200
  property_count: 1
  slug: calendly-webhooks-get-webhook-subscription-response-200
- name: webhooks_list-webhook-subscriptions_Response_200
  property_count: 2
  slug: calendly-webhooks-list-webhook-subscriptions-response-200
jsonld:
- class_count: 0
  name: Calendly Context
  property_count: 9
  slug: calendly-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.calendly.com over HTTP.
  name: Calendly MCP Server
  slug: calendly
modified: '2026-05-19'
name: Calendly
nav: Providers
network: true
overview: 'Calendly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Webhook API, Availability API, Groups API, and 15 more. Tagged areas include Appointments, Automation, Booking, Calendar, and Meetings.


  The Calendly catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Calendly''s developer surface includes changelog, support, pricing, getting-started guide, API reference, authentication, developer portal, and 50 more developer resources.'
plans:
- name: Calendly Plans Pricing
  plan_count: 4
  slug: calendly-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Calendly Rate Limits
  slug: calendly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Calendly — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: calendly-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Calendly — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: calendly-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Calendly API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 6
  slug: calendly-rules
scopes:
- name: Calendly Scopes
  scope_count: 10
  slug: calendly-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.39
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 65.7
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.3
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/calendly/calendly-2026-06-20T173843.png
security:
- kind: authentication
  name: Calendly Authentication
  slug: calendly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Calendly Domain Security
  slug: calendly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Calendly Vulnerability Disclosure
  slug: calendly-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: calendly-create-and-list-event-types
  slug: calendly-create-and-list-event-types
  url: https://artifacts.apis.io/calendly/skills/calendly-create-and-list-event-types.md
- name: calendly-create-and-retrieve-contact
  slug: calendly-create-and-retrieve-contact
  url: https://artifacts.apis.io/calendly/skills/calendly-create-and-retrieve-contact.md
- name: calendly-invite-user-to-organization
  slug: calendly-invite-user-to-organization
  url: https://artifacts.apis.io/calendly/skills/calendly-invite-user-to-organization.md
- name: calendly-scheduled-events-get-invitees
  slug: calendly-scheduled-events-get-invitees
  url: https://artifacts.apis.io/calendly/skills/calendly-scheduled-events-get-invitees.md
slug: calendly
tags:
- Appointments
- Automation
- Booking
- Calendar
- Meetings
- Scheduling
website: https://calendly.com/
---
