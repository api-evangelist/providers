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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Whippy Agentic Access
  operation_count: 34
  slug: whippy-agentic-access
  summary_line: 34 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Send campaigns and inspect campaign analytics.
  name: Whippy Campaigns API
  slug: whippy-campaigns-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: List and inspect channels and channel membership.
  name: Whippy Channels API
  slug: whippy-channels-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Manage contacts and communication preferences.
  name: Whippy Contacts API
  slug: whippy-contacts-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: List, search, and update conversations and their messages.
  name: Whippy Conversations API
  slug: whippy-conversations-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Send SMS / MMS, email, and fax messages.
  name: Whippy Messaging API
  slug: whippy-messaging-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Manage automated multi-step sequences and their contacts.
  name: Whippy Sequences API
  slug: whippy-sequences-api
- baseURL: https://api.whippy.co/v1
  baseurl_source: declared
  description: Push first-party custom events into Whippy.
  name: Whippy Webhooks API
  slug: whippy-webhooks-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Agents API from Whippy, for agents.
  name: Whippy Agents API
  slug: whippy-agents-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Analytics API from Whippy, for analytics.
  name: Whippy Analytics API
  slug: whippy-analytics-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Applications API from Whippy, for applications.
  name: Whippy Applications API
  slug: whippy-applications-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Apps API from Whippy, for apps.
  name: Whippy Apps API
  slug: whippy-apps-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Audit Logs API from Whippy, for audit logs.
  name: Whippy Audit Logs API
  slug: whippy-audit-logs-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Automation Templates API from Whippy, for automation templates.
  name: Whippy Automation Templates API
  slug: whippy-automation-templates-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Call Flow Webhooks API from Whippy, for call flow webhooks.
  name: Whippy Call Flow Webhooks API
  slug: whippy-call-flow-webhooks-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Call Flows API from Whippy, for call flows.
  name: Whippy Call Flows API
  slug: whippy-call-flows-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Calls API from Whippy, for calls.
  name: Whippy Calls API
  slug: whippy-calls-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Clicks API from Whippy, for clicks.
  name: Whippy Clicks API
  slug: whippy-clicks-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Connections API from Whippy, for connections.
  name: Whippy Connections API
  slug: whippy-connections-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Dashboards API from Whippy, for dashboards.
  name: Whippy Dashboards API
  slug: whippy-dashboards-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Domain Purchases API from Whippy, for domain purchases.
  name: Whippy Domain Purchases API
  slug: whippy-domain-purchases-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Domains API from Whippy, for domains.
  name: Whippy Domains API
  slug: whippy-domains-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Email API from Whippy, for email.
  name: Whippy Email API
  slug: whippy-email-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Endpoints API from Whippy, for endpoints.
  name: Whippy Endpoints API
  slug: whippy-endpoints-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Events API from Whippy, for events.
  name: Whippy Events API
  slug: whippy-events-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Fax API from Whippy, for fax.
  name: Whippy Fax API
  slug: whippy-fax-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Forms API from Whippy, for forms.
  name: Whippy Forms API
  slug: whippy-forms-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Integrations API from Whippy, for integrations.
  name: Whippy Integrations API
  slug: whippy-integrations-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Invites API from Whippy, for invites.
  name: Whippy Invites API
  slug: whippy-invites-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Knowledge Base Items API from Whippy, for knowledge base items.
  name: Whippy Knowledge Base Items API
  slug: whippy-knowledge-base-items-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Knowledge Bases API from Whippy, for knowledge bases.
  name: Whippy Knowledge Bases API
  slug: whippy-knowledge-bases-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Leads API from Whippy, for leads.
  name: Whippy Leads API
  slug: whippy-leads-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Links API from Whippy, for links.
  name: Whippy Links API
  slug: whippy-links-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Lists API from Whippy, for lists.
  name: Whippy Lists API
  slug: whippy-lists-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The LLMs API from Whippy, for llms.
  name: Whippy LLMs API
  slug: whippy-llms-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Member Schedules API from Whippy, for member schedules.
  name: Whippy Member Schedules API
  slug: whippy-member-schedules-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Messages API from Whippy, for messages.
  name: Whippy Messages API
  slug: whippy-messages-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Metrics API from Whippy, for metrics.
  name: Whippy Metrics API
  slug: whippy-metrics-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Objects API from Whippy, for objects.
  name: Whippy Objects API
  slug: whippy-objects-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Organization API from Whippy, for organization.
  name: Whippy Organization API
  slug: whippy-organization-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Preferences API from Whippy, for preferences.
  name: Whippy Preferences API
  slug: whippy-preferences-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Properties API from Whippy, for properties.
  name: Whippy Properties API
  slug: whippy-properties-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Records API from Whippy, for records.
  name: Whippy Records API
  slug: whippy-records-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Responses API from Whippy, for responses.
  name: Whippy Responses API
  slug: whippy-responses-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Runs API from Whippy, for runs.
  name: Whippy Runs API
  slug: whippy-runs-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Segments API from Whippy, for segments.
  name: Whippy Segments API
  slug: whippy-segments-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Skills API from Whippy, for skills.
  name: Whippy Skills API
  slug: whippy-skills-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The SMS API from Whippy, for sms.
  name: Whippy SMS API
  slug: whippy-sms-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Step Types API from Whippy, for step types.
  name: Whippy Step Types API
  slug: whippy-step-types-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Steps API from Whippy, for steps.
  name: Whippy Steps API
  slug: whippy-steps-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Tags API from Whippy, for tags.
  name: Whippy Tags API
  slug: whippy-tags-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Team Members API from Whippy, for team members.
  name: Whippy Team Members API
  slug: whippy-team-members-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Team Schedules API from Whippy, for team schedules.
  name: Whippy Team Schedules API
  slug: whippy-team-schedules-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Teams API from Whippy, for teams.
  name: Whippy Teams API
  slug: whippy-teams-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Templates API from Whippy, for templates.
  name: Whippy Templates API
  slug: whippy-templates-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Test Runs API from Whippy, for test runs.
  name: Whippy Test Runs API
  slug: whippy-test-runs-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Tests API from Whippy, for tests.
  name: Whippy Tests API
  slug: whippy-tests-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Tool Executions API from Whippy, for tool executions.
  name: Whippy Tool Executions API
  slug: whippy-tool-executions-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Tools API from Whippy, for tools.
  name: Whippy Tools API
  slug: whippy-tools-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Users API from Whippy, for users.
  name: Whippy Users API
  slug: whippy-users-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Variables API from Whippy, for variables.
  name: Whippy Variables API
  slug: whippy-variables-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Workflows API from Whippy, for workflows.
  name: Whippy Workflows API
  slug: whippy-workflows-api
- baseURL: https://api.whippy.co
  baseurl_source: declared
  description: The Whats App API from Whippy, for whats app.
  name: Whippy Whats App API
  slug: whippy-whats-app-api
artifact_total: 215
collections:
- collection_type: open
  name: Whippy Public Campaigns API
  slug: open-whippy-campaigns-api
- collection_type: open
  name: Whippy Public Campaigns Channels API
  slug: open-whippy-channels-api
- collection_type: open
  name: Whippy Public Campaigns Contacts API
  slug: open-whippy-contacts-api
- collection_type: open
  name: Whippy Public Campaigns Conversations API
  slug: open-whippy-conversations-api
- collection_type: open
  name: Whippy Public Campaigns Messaging API
  slug: open-whippy-messaging-api
- collection_type: open
  name: Whippy Public Campaigns Sequences API
  slug: open-whippy-sequences-api
- collection_type: open
  name: Whippy Public Campaigns Webhooks API
  slug: open-whippy-webhooks-api
- collection_type: open
  name: Whippy Public API
  slug: open-whippy
common:
- group: design
  href: https://artifacts.apis.io/whippy/rules/whippy-rules.yml
  title: ''
  type: Spectral
  url: rules/whippy-rules.yml
- group: design
  href: https://artifacts.apis.io/whippy/json-ld/whippy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whippy-context.jsonld
- group: design
  href: https://artifacts.apis.io/whippy/vocabulary/whippy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whippy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whippy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whippy/data-model/whippy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whippy-data-model.yml
- group: design
  href: https://artifacts.apis.io/whippy/conventions/whippy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whippy-conventions.yml
- group: design
  href: https://artifacts.apis.io/whippy/conventions/whippy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whippy-conventions.yml
- group: design
  href: https://artifacts.apis.io/whippy/errors/whippy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whippy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whippy/conformance/whippy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whippy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whippy/llms/whippy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whippy-llms.txt
- group: agent
  href: https://artifacts.apis.io/whippy/mcp/whippy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whippy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whippy/well-known/whippy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whippy-well-known.yml
- group: other
  href: https://artifacts.apis.io/whippy/hosts/whippy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whippy-hosts.yml
- group: build
  href: https://artifacts.apis.io/whippy/integrations/whippy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/whippy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/whippy/vendors/whippy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whippy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.whippy.ai/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.whippy.ai/integrations/categories/support
- group: start
  title: ''
  type: SignUp
  url: https://www.whippy.ai/integrations/signupanywhere
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whippy.ai/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.whippy.ai/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.whippy.co/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://www.whippy.ai/developers
- group: auth
  href: https://artifacts.apis.io/whippy/scopes/whippy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whippy-scopes.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.whippy.ai/pricing
- group: other
  href: https://artifacts.apis.io/whippy/capabilities/whippy-capability-edges.yml
  title: Whippy Business Capability Map
  type: CapabilityMap
  url: capabilities/whippy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whippy/agentic-access/whippy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whippy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whippy/security/whippy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whippy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whippy/authentication/whippy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whippy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.whippy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whippy.ai
- group: commercial
  href: https://artifacts.apis.io/whippy/plans/whippy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whippy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whippy/rate-limits/whippy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whippy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whippy/finops/whippy-finops.yml
  title: ''
  type: FinOps
  url: finops/whippy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.whippy.ai/blog
created: '2026-06-20'
description: Whippy is an AI-powered customer communication platform unifying SMS, email, voice, and fax into a single omnichannel inbox. Its public REST API (X-WHIPPY-KEY header) lets developers send messages, manage contacts and conversations, run campaigns and automated sequences, configure channels, and subscribe to webhooks.
finops:
- has_sources: true
  method: derived
  name: Whippy Finops
  primary_unit: subscription
  service_category: ''
  slug: whippy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whippy.png
json_schemas:
- name: AcceptedResponse
  property_count: 1
  slug: whippy-accepted-response
- name: ArchiveCustomObjectParams
  property_count: 2
  slug: whippy-archive-custom-object-params
- name: ArchiveCustomObjectResponse
  property_count: 1
  slug: whippy-archive-custom-object-response
- name: AttachCampaignAutomationTemplatesParams
  property_count: 1
  slug: whippy-attach-campaign-automation-templates-params
- name: AttachCampaignAutomationTemplatesResponse
  property_count: 1
  slug: whippy-attach-campaign-automation-templates-response
- name: AuthorizeWorkflowConnectionResponse
  property_count: 1
  slug: whippy-authorize-workflow-connection-response
- name: BulkCreateCustomEventParams
  property_count: 1
  slug: whippy-bulk-create-custom-event-params
- name: BulkCreateCustomEventResponse
  property_count: 1
  slug: whippy-bulk-create-custom-event-response
- name: ConfirmDomainPurchaseIntentParams
  property_count: 1
  slug: whippy-confirm-domain-purchase-intent-params
- name: ContactList
  property_count: 2
  slug: whippy-contact-list
- name: CreateContactListParams
  property_count: 5
  slug: whippy-create-contact-list-params
- name: CreateContactLists
  property_count: 1
  slug: whippy-create-contact-lists
- name: CreateConversationNoteParams
  property_count: 7
  slug: whippy-create-conversation-note-params
- name: CreateCustomEventParams
  property_count: 5
  slug: whippy-create-custom-event-params
- name: CreateCustomEventResponse
  property_count: 1
  slug: whippy-create-custom-event-response
- name: CreateCustomObjectParams
  property_count: 11
  slug: whippy-create-custom-object-params
- name: CreateCustomObjectResponse
  property_count: 1
  slug: whippy-create-custom-object-response
- name: CreateDeveloperApplicationParams
  property_count: 4
  slug: whippy-create-developer-application-params
- name: CreateDomainParams
  property_count: 3
  slug: whippy-create-domain-params
- name: CreateDomainPurchaseIntentParams
  property_count: 3
  slug: whippy-create-domain-purchase-intent-params
- name: CreateDraftCampaignResponse
  property_count: 1
  slug: whippy-create-draft-campaign-response
- name: CreateFormParams
  property_count: 12
  slug: whippy-create-form-params
- name: CreateInviteResponse
  property_count: 1
  slug: whippy-create-invite-response
- name: CreateKnowledgeBaseItemParams
  property_count: 4
  slug: whippy-create-knowledge-base-item-params
- name: CreateKnowledgeBaseParams
  property_count: 3
  slug: whippy-create-knowledge-base-params
- name: CreateLeadParams
  property_count: 5
  slug: whippy-create-lead-params
- name: CreateLeadResponse
  property_count: 1
  slug: whippy-create-lead-response
- name: CreateLinkParams
  property_count: 13
  slug: whippy-create-link-params
- name: CreateLink
  property_count: 1
  slug: whippy-create-link
- name: CreateLLMParams
  property_count: 5
  slug: whippy-create-llmparams
- name: CreatePublicCallFlowParams
  property_count: 7
  slug: whippy-create-public-call-flow-params
- name: CreatePublicCallFlowResponse
  property_count: 1
  slug: whippy-create-public-call-flow-response
- name: CreateSequenceContactsRequest
  property_count: 6
  slug: whippy-create-sequence-contacts-request
- name: CreateWorkScheduleParams
  property_count: 4
  slug: whippy-create-work-schedule-params
- name: CreateWorkScheduleResponse
  property_count: 1
  slug: whippy-create-work-schedule-response
- name: CustomEventRequest
  property_count: 5
  slug: whippy-custom-event-request
- name: CustomEventResponse
  property_count: 1
  slug: whippy-custom-event-response
- name: DashboardDefinitionResponse
  property_count: 1
  slug: whippy-dashboard-definition-response
- name: DeveloperEndpointParams
  property_count: 5
  slug: whippy-developer-endpoint-params
- name: DomainListResponse
  property_count: 4
  slug: whippy-domain-list-response
- name: DomainPurchaseIntentResponse
  property_count: 1
  slug: whippy-domain-purchase-intent-response
- name: DomainPurchaseQuoteParams
  property_count: 1
  slug: whippy-domain-purchase-quote-params
- name: DomainPurchaseQuoteResponse
  property_count: 1
  slug: whippy-domain-purchase-quote-response
- name: DomainResponse
  property_count: 1
  slug: whippy-domain-response
- name: EmailCampaignParams
  property_count: 14
  slug: whippy-email-campaign-params
- name: EmailCampaignUpdateParams
  property_count: 14
  slug: whippy-email-campaign-update-params
- name: EnableUserResponse
  property_count: 9
  slug: whippy-enable-user-response
- name: FaxCampaignParams
  property_count: 10
  slug: whippy-fax-campaign-params
- name: FaxCampaignUpdateParams
  property_count: 10
  slug: whippy-fax-campaign-update-params
- name: IndexWorkScheduleResponse
  property_count: 2
  slug: whippy-index-work-schedule-response
- name: InviteCreateParams
  property_count: 1
  slug: whippy-invite-create-params
- name: LinkAnalytics
  property_count: 1
  slug: whippy-link-analytics
- name: ListAgentResponse
  property_count: 2
  slug: whippy-list-agent-response
- name: ListAutomationTemplatesResponse
  property_count: 3
  slug: whippy-list-automation-templates-response
- name: ListCallResponse
  property_count: 3
  slug: whippy-list-call-response
- name: ListContactLists
  property_count: 3
  slug: whippy-list-contact-lists
- name: ListCustomObjectsResponse
  property_count: 2
  slug: whippy-list-custom-objects-response
- name: ListDashboardResponse
  property_count: 2
  slug: whippy-list-dashboard-response
- name: ListDeveloperApplicationsResponse
  property_count: 2
  slug: whippy-list-developer-applications-response
- name: ListDeveloperEndpointsResponse
  property_count: 2
  slug: whippy-list-developer-endpoints-response
- name: ListIntegrationApplicationsResponse
  property_count: 1
  slug: whippy-list-integration-applications-response
- name: ListInvitesResponse
  property_count: 1
  slug: whippy-list-invites-response
- name: ListLinkClicks
  property_count: 3
  slug: whippy-list-link-clicks
- name: ListLinks
  property_count: 3
  slug: whippy-list-links
- name: ListMessagesResponse
  property_count: 3
  slug: whippy-list-messages-response
- name: ListMetricEventFieldsResponse
  property_count: 2
  slug: whippy-list-metric-event-fields-response
- name: ListMetricEventsResponse
  property_count: 1
  slug: whippy-list-metric-events-response
- name: ListMetricResponse
  property_count: 2
  slug: whippy-list-metric-response
- name: ListWorkflowAppsResponse
  property_count: 2
  slug: whippy-list-workflow-apps-response
- name: ListWorkflowConnectionsResponse
  property_count: 2
  slug: whippy-list-workflow-connections-response
- name: MetricDefinitionResponse
  property_count: 1
  slug: whippy-metric-definition-response
- name: Parameters-With-Specific-Channels
  property_count: 2
  slug: whippy-parameters-with-specific-channels
- name: PreviewMetricResponse
  property_count: 1
  slug: whippy-preview-metric-response
- name: PublicAuditLogSearchParams
  property_count: 4
  slug: whippy-public-audit-log-search-params
- name: PublicAuditLogSearchResponse
  property_count: 2
  slug: whippy-public-audit-log-search-response
- name: QueryKnowledgeBasesResponse
  property_count: 1
  slug: whippy-query-knowledge-bases-response
- name: QueuedCustomEventResponse
  property_count: 1
  slug: whippy-queued-custom-event-response
- name: SearchAgentVersionSnapshotsResponse
  property_count: 2
  slug: whippy-search-agent-version-snapshots-response
- name: SearchAgentVersionsResponse
  property_count: 2
  slug: whippy-search-agent-versions-response
- name: SearchAgentsResponse
  property_count: 2
  slug: whippy-search-agents-response
- name: SearchCallResponse
  property_count: 3
  slug: whippy-search-call-response
- name: SearchCallsParams
  property_count: 30
  slug: whippy-search-calls-params
- name: SearchKnowledgeBaseVersionsResponse
  property_count: 2
  slug: whippy-search-knowledge-base-versions-response
- name: SearchKnowledgeBasesResponse
  property_count: 2
  slug: whippy-search-knowledge-bases-response
- name: SearchLLMsResponse
  property_count: 2
  slug: whippy-search-llms-response
- name: SearchLLMVersionsResponse
  property_count: 2
  slug: whippy-search-llmversions-response
- name: SearchMessagesParams
  property_count: 19
  slug: whippy-search-messages-params
- name: SearchToolsResponse
  property_count: 2
  slug: whippy-search-tools-response
- name: SendEmailParams
  property_count: 14
  slug: whippy-send-email-params
- name: SendFaxParams
  property_count: 6
  slug: whippy-send-fax-params
- name: SendSMSParams
  property_count: 8
  slug: whippy-send-smsparams
- name: SequenceList
  property_count: 2
  slug: whippy-sequence-list
- name: SequenceRun
  property_count: 5
  slug: whippy-sequence-run
- name: Sequence
  property_count: 6
  slug: whippy-sequence
- name: ShowAgentResponse
  property_count: 1
  slug: whippy-show-agent-response
- name: ShowCallResponse
  property_count: 1
  slug: whippy-show-call-response
- name: ShowContactLists
  property_count: 2
  slug: whippy-show-contact-lists
- name: ShowDashboardResponse
  property_count: 1
  slug: whippy-show-dashboard-response
- name: ShowDeveloerApplicationResponse
  property_count: 1
  slug: whippy-show-develoer-application-response
- name: ShowDeveloerEndpointResponse
  property_count: 1
  slug: whippy-show-develoer-endpoint-response
- name: ShowKnowledgeBaseItemResponse
  property_count: 1
  slug: whippy-show-knowledge-base-item-response
- name: ShowKnowledgeBaseResponse
  property_count: 1
  slug: whippy-show-knowledge-base-response
- name: ShowKnowledgeBaseVersionResponse
  property_count: 1
  slug: whippy-show-knowledge-base-version-response
- name: ShowLink
  property_count: 1
  slug: whippy-show-link
- name: ShowLLMResponse
  property_count: 1
  slug: whippy-show-llmresponse
- name: ShowLLMVersionResponse
  property_count: 1
  slug: whippy-show-llmversion-response
- name: ShowMetricResponse
  property_count: 1
  slug: whippy-show-metric-response
- name: ShowOrganizationResponse
  property_count: 1
  slug: whippy-show-organization-response
- name: ShowPublicCallFlowResponse
  property_count: 1
  slug: whippy-show-public-call-flow-response
- name: ShowToolResponse
  property_count: 1
  slug: whippy-show-tool-response
- name: ShowWorkScheduleResponse
  property_count: 1
  slug: whippy-show-work-schedule-response
- name: ShowWorkflowAppResponse
  property_count: 1
  slug: whippy-show-workflow-app-response
- name: ShowWorkflowConnectionResponse
  property_count: 1
  slug: whippy-show-workflow-connection-response
- name: StartAgentChatResponse
  property_count: 1
  slug: whippy-start-agent-chat-response
- name: TestWorkflowConnectionResponse
  property_count: 1
  slug: whippy-test-workflow-connection-response
- name: UpdateCampaignResponse
  property_count: 1
  slug: whippy-update-campaign-response
- name: UpdateContactListContactsParams
  property_count: 4
  slug: whippy-update-contact-list-contacts-params
- name: UpdateContactListParams
  property_count: 3
  slug: whippy-update-contact-list-params
- name: UpdateCustomObjectParams
  property_count: 12
  slug: whippy-update-custom-object-params
- name: UpdateDeveloperApplicationParams
  property_count: 3
  slug: whippy-update-developer-application-params
- name: UpdateDomainParams
  property_count: 3
  slug: whippy-update-domain-params
- name: UpdateKnowledgeBaseItemParams
  property_count: 3
  slug: whippy-update-knowledge-base-item-params
- name: UpdateLinkParams
  property_count: 13
  slug: whippy-update-link-params
- name: UpdateLink
  property_count: 1
  slug: whippy-update-link
- name: UpdateLLMParams
  property_count: 5
  slug: whippy-update-llmparams
- name: UpdatePublicCallFlowParams
  property_count: 7
  slug: whippy-update-public-call-flow-params
- name: UpdatePublicCallFlowResponse
  property_count: 1
  slug: whippy-update-public-call-flow-response
- name: UpdateWorkScheduleParams
  property_count: 4
  slug: whippy-update-work-schedule-params
- name: UpdateWorkScheduleResponse
  property_count: 1
  slug: whippy-update-work-schedule-response
- name: WorkflowAppActionInputOptionsResponse
  property_count: 1
  slug: whippy-workflow-app-action-input-options-response
jsonld:
- class_count: 120
  name: Whippy Context
  property_count: 194
  slug: whippy-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.whippy.ai over HTTP; 4 tools listed.
  name: Whippy MCP Server
  slug: whippy
modified: '2026-06-20'
name: Whippy
nav: Providers
network: true
overview: 'Whippy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Campaigns API, Channels API, Contacts API, and 59 more. Tagged areas include Communications, Messaging, SMS, Email, and Voice.


  The Whippy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whippy''s developer surface includes support, signup flow, changelog, API reference, pricing, authentication, documentation, and 27 more developer resources.'
plans:
- name: Whippy Plans Pricing
  plan_count: 6
  slug: whippy-plans-pricing
- name: Whippy Price Estimates
  plan_count: 0
  slug: whippy-price-estimates
random_paper: 33
rate_limits:
- limit_count: 12
  name: Whippy Rate Limits
  slug: whippy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 124
  extends:
  - spectral:oas
  name: Whippy API Rules
  rule_count: 83
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 32
  slug: whippy-rules
scopes:
- name: Whippy Scopes
  scope_count: 87
  slug: whippy-scopes
  summary_line: 87 scopes · authorizationCode
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.4
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.82
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 47.1
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 62
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/whippy/whippy-2026-06-20T201440.png
security:
- kind: authentication
  name: Whippy Authentication
  slug: whippy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Whippy Domain Security
  slug: whippy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: whippy-contact-lifecycle
  slug: whippy-contact-lifecycle
  url: https://artifacts.apis.io/whippy/skills/whippy-contact-lifecycle.md
- name: whippy-create-custom-events
  slug: whippy-create-custom-events
  url: https://artifacts.apis.io/whippy/skills/whippy-create-custom-events.md
- name: whippy-manage-objects
  slug: whippy-manage-objects
  url: https://artifacts.apis.io/whippy/skills/whippy-manage-objects.md
- name: whippy-update-user
  slug: whippy-update-user
  url: https://artifacts.apis.io/whippy/skills/whippy-update-user.md
slug: whippy
tags:
- Communications
- Messaging
- SMS
- Email
- Voice
- Artificial Intelligence
- Campaigns
- Sequences
website: https://www.whippy.ai
---
