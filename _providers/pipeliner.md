---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1098
  human_in_the_loop: 0
  name: Pipeliner CRM Agentic Access
  operation_count: 1510
  slug: pipeliner-agentic-access
  summary_line: 1510 operations · 1098 acting
api_count: 1
apis:
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Account API from Pipeliner CRM — 68 operation(s) for account.
  name: Pipeliner CRM Account API
  slug: pipeliner-account-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Activity API from Pipeliner CRM — 79 operation(s) for activity.
  name: Pipeliner CRM Activity API
  slug: pipeliner-activity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Approval API from Pipeliner CRM — 20 operation(s) for approval.
  name: Pipeliner CRM Approval API
  slug: pipeliner-approval-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Call API from Pipeliner CRM — 5 operation(s) for call.
  name: Pipeliner CRM Call API
  slug: pipeliner-call-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Chat API from Pipeliner CRM — 5 operation(s) for chat.
  name: Pipeliner CRM Chat API
  slug: pipeliner-chat-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Client API from Pipeliner CRM — 22 operation(s) for client.
  name: Pipeliner CRM Client API
  slug: pipeliner-client-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Company Email API from Pipeliner CRM — 2 operation(s) for company email.
  name: Pipeliner CRM Company Email API
  slug: pipeliner-company-email-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Contact API from Pipeliner CRM — 83 operation(s) for contact.
  name: Pipeliner CRM Contact API
  slug: pipeliner-contact-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Country API from Pipeliner CRM — 5 operation(s) for country.
  name: Pipeliner CRM Country API
  slug: pipeliner-country-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Currency API from Pipeliner CRM — 15 operation(s) for currency.
  name: Pipeliner CRM Currency API
  slug: pipeliner-currency-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Custom Entity API from Pipeliner CRM — 17 operation(s) for custom entity.
  name: Pipeliner CRM Custom Entity API
  slug: pipeliner-custom-entity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Data API from Pipeliner CRM — 5 operation(s) for data.
  name: Pipeliner CRM Data API
  slug: pipeliner-data-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Document API from Pipeliner CRM — 25 operation(s) for document.
  name: Pipeliner CRM Document API
  slug: pipeliner-document-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Email API from Pipeliner CRM — 50 operation(s) for email.
  name: Pipeliner CRM Email API
  slug: pipeliner-email-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Email Sequence API from Pipeliner CRM — 20 operation(s) for email sequence.
  name: Pipeliner CRM Email Sequence API
  slug: pipeliner-email-sequence-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Entities API from Pipeliner CRM — 2 operation(s) for entities.
  name: Pipeliner CRM Entities API
  slug: pipeliner-entities-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Field API from Pipeliner CRM — 15 operation(s) for field.
  name: Pipeliner CRM Field API
  slug: pipeliner-field-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Forecast API from Pipeliner CRM — 5 operation(s) for forecast.
  name: Pipeliner CRM Forecast API
  slug: pipeliner-forecast-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Form API from Pipeliner CRM — 15 operation(s) for form.
  name: Pipeliner CRM Form API
  slug: pipeliner-form-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Import API from Pipeliner CRM — 5 operation(s) for import.
  name: Pipeliner CRM Import API
  slug: pipeliner-import-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Interface API from Pipeliner CRM — 5 operation(s) for interface.
  name: Pipeliner CRM Interface API
  slug: pipeliner-interface-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Lead API from Pipeliner CRM — 5 operation(s) for lead.
  name: Pipeliner CRM Lead API
  slug: pipeliner-lead-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Lead & Opportunity API from Pipeliner CRM — 104 operation(s) for lead & opportunity.
  name: Pipeliner CRM Lead & Opportunity API
  slug: pipeliner-lead-opportunity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The MasterRight API from Pipeliner CRM — 40 operation(s) for masterright.
  name: Pipeliner CRM Master Right API
  slug: pipeliner-masterright-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Media API from Pipeliner CRM — 5 operation(s) for media.
  name: Pipeliner CRM Media API
  slug: pipeliner-media-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Memo API from Pipeliner CRM — 10 operation(s) for memo.
  name: Pipeliner CRM Memo API
  slug: pipeliner-memo-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Message API from Pipeliner CRM — 15 operation(s) for message.
  name: Pipeliner CRM Message API
  slug: pipeliner-message-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Note API from Pipeliner CRM — 5 operation(s) for note.
  name: Pipeliner CRM Note API
  slug: pipeliner-note-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Online API from Pipeliner CRM — 35 operation(s) for online.
  name: Pipeliner CRM Online API
  slug: pipeliner-online-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Opportunity API from Pipeliner CRM — 10 operation(s) for opportunity.
  name: Pipeliner CRM Opportunity API
  slug: pipeliner-opportunity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Phone API from Pipeliner CRM — 5 operation(s) for phone.
  name: Pipeliner CRM Phone API
  slug: pipeliner-phone-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Pipeline API from Pipeliner CRM — 5 operation(s) for pipeline.
  name: Pipeliner CRM Pipeline API
  slug: pipeliner-pipeline-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Process API from Pipeliner CRM — 20 operation(s) for process.
  name: Pipeliner CRM Process API
  slug: pipeliner-process-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Product API from Pipeliner CRM — 32 operation(s) for product.
  name: Pipeliner CRM Product API
  slug: pipeliner-product-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Product Line Items API from Pipeliner CRM — 5 operation(s) for product line items.
  name: Pipeliner CRM Product Line Items API
  slug: pipeliner-product-line-items-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Profile API from Pipeliner CRM — 11 operation(s) for profile.
  name: Pipeliner CRM Profile API
  slug: pipeliner-profile-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Project API from Pipeliner CRM — 37 operation(s) for project.
  name: Pipeliner CRM Project API
  slug: pipeliner-project-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Quote API from Pipeliner CRM — 45 operation(s) for quote.
  name: Pipeliner CRM Quote API
  slug: pipeliner-quote-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Report API from Pipeliner CRM — 13 operation(s) for report.
  name: Pipeliner CRM Report API
  slug: pipeliner-report-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The SalesRole API from Pipeliner CRM — 5 operation(s) for salesrole.
  name: Pipeliner CRM Sales Role API
  slug: pipeliner-salesrole-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The SalesUnit API from Pipeliner CRM — 7 operation(s) for salesunit.
  name: Pipeliner CRM Sales Unit API
  slug: pipeliner-salesunit-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Step API from Pipeliner CRM — 15 operation(s) for step.
  name: Pipeliner CRM Step API
  slug: pipeliner-step-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Tag API from Pipeliner CRM — 10 operation(s) for tag.
  name: Pipeliner CRM Tag API
  slug: pipeliner-tag-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Target API from Pipeliner CRM — 10 operation(s) for target.
  name: Pipeliner CRM Target API
  slug: pipeliner-target-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Text API from Pipeliner CRM — 15 operation(s) for text.
  name: Pipeliner CRM Text API
  slug: pipeliner-text-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Timeframe API from Pipeliner CRM — 2 operation(s) for timeframe.
  name: Pipeliner CRM Timeframe API
  slug: pipeliner-timeframe-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Translation API from Pipeliner CRM — 5 operation(s) for translation.
  name: Pipeliner CRM Translation API
  slug: pipeliner-translation-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Type API from Pipeliner CRM — 2 operation(s) for type.
  name: Pipeliner CRM Type API
  slug: pipeliner-type-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Unsubscribed API from Pipeliner CRM — 5 operation(s) for unsubscribed.
  name: Pipeliner CRM Unsubscribed API
  slug: pipeliner-unsubscribed-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Webhook API from Pipeliner CRM — 10 operation(s) for webhook.
  name: Pipeliner CRM Webhook API
  slug: pipeliner-webhook-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Webresource API from Pipeliner CRM — 5 operation(s) for webresource.
  name: Pipeliner CRM Webresource API
  slug: pipeliner-webresource-api
artifact_total: 133
asyncapis:
- description: ''
  name: Pipeliner Webhooks
  slug: pipeliner-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pipeliner/plans/pipeliner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipeliner-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/capabilities/pipeliner-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pipeliner-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipeliner/llms/pipeliner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipeliner-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.coevera.com/
- group: agent
  href: https://artifacts.apis.io/pipeliner/agentic-access/pipeliner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipeliner-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/rules/pipeliner-rules.yml
  title: ''
  type: Spectral
  url: rules/pipeliner-rules.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/json-ld/pipeliner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipeliner-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipeliner/vocabulary/pipeliner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipeliner-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipeliner/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/asyncapi/pipeliner-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pipeliner-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/data-model/pipeliner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipeliner-data-model.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/conventions/pipeliner-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipeliner-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.coevera.com/security/
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pipeliner-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pipeliner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pipeliner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipeliner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/authentication/pipeliner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipeliner-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/errors/pipeliner-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipeliner-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/conformance/pipeliner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipeliner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipeliner/well-known/pipeliner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipeliner-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/hosts/pipeliner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipeliner-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/vendors/pipeliner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipeliner-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pipelinersales.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pipelinersales.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pipelinersales.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.pipelinersales.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://help.pipelinersales.com
- group: company
  title: ''
  type: Blog
  url: https://www.coevera.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coevera.com/crm/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coevera.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coevera.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.coevera.com/sales-crm/sign-up-geolocation/
- group: start
  title: ''
  type: Login
  url: https://www.coevera.com/log-in/
- group: commercial
  href: https://artifacts.apis.io/pipeliner/terms/pipeliner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pipeliner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/privacy/pipeliner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipeliner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/compliance/pipeliner-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pipeliner-compliance.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/eligibility/pipeliner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pipeliner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pipeliner/ai-preferences/pipeliner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pipeliner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pipeliner/data-license/pipeliner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipeliner-data-license.yml
created: '2026-09-22'
description: Pipeliner CRM provides a visual sales pipeline and customer relationship management platform that helps businesses track leads, manage contacts, and automate sales processes. The solution offers customizable pipelines, activity tracking, reporting, and integration capabilities, enabling teams to improve productivity and close deals more efficiently. It serves a range of industries with a focus on sales automation and pipeline visibility, delivering a cloud‑based CRM experience.
finops:
- has_sources: true
  method: derived
  name: Pipeliner CRM Finops
  primary_unit: user
  service_category: ''
  slug: pipeliner-finops
  template: false
json_schemas:
- name: Account
  property_count: 61
  slug: pipeliner-account
- name: AccountSocialRelation
  property_count: 32
  slug: pipeliner-account-social-relation
- name: Appointment
  property_count: 57
  slug: pipeliner-appointment
- name: ApprovalApprover
  property_count: 12
  slug: pipeliner-approval-approver
- name: ApprovalProcessActivityLogLine
  property_count: 13
  slug: pipeliner-approval-process-activity-log-line
- name: ApprovalProcess
  property_count: 17
  slug: pipeliner-approval-process
- name: Approval
  property_count: 29
  slug: pipeliner-approval
- name: batchAccountInput
  property_count: 44
  slug: pipeliner-batch-account-input
- name: batchApprovalInput
  property_count: 13
  slug: pipeliner-batch-approval-input
- name: batchCallInput
  property_count: 15
  slug: pipeliner-batch-call-input
- name: batchChatConversationInput
  property_count: 4
  slug: pipeliner-batch-chat-conversation-input
- name: batchClientInput
  property_count: 15
  slug: pipeliner-batch-client-input
- name: batchCloudObjectTemplateInput
  property_count: 12
  slug: pipeliner-batch-cloud-object-template-input
- name: batchContactInput
  property_count: 48
  slug: pipeliner-batch-contact-input
- name: batchCountryCrmInput
  property_count: 4
  slug: pipeliner-batch-country-crm-input
- name: batchCustomEntityInput
  property_count: 13
  slug: pipeliner-batch-custom-entity-input
- name: batchDataInput
  property_count: 7
  slug: pipeliner-batch-data-input
- name: batchMasterRightInput
  property_count: 161
  slug: pipeliner-batch-master-right-input
- name: Call
  property_count: 29
  slug: pipeliner-call
- name: ChatConversation
  property_count: 10
  slug: pipeliner-chat-conversation
- name: ClientFavorite
  property_count: 30
  slug: pipeliner-client-favorite
- name: Client
  property_count: 38
  slug: pipeliner-client
- name: ClientStoryRead
  property_count: 16
  slug: pipeliner-client-story-read
- name: CloudObjectRelation
  property_count: 53
  slug: pipeliner-cloud-object-relation
- name: CloudObjectTemplate
  property_count: 22
  slug: pipeliner-cloud-object-template
- name: CompanyEmail
  property_count: 15
  slug: pipeliner-company-email
- name: Contact
  property_count: 60
  slug: pipeliner-contact
- name: ContactSocialRelation
  property_count: 32
  slug: pipeliner-contact-social-relation
- name: CountryCrm
  property_count: 8
  slug: pipeliner-country-crm
- name: createAccountInput
  property_count: 44
  slug: pipeliner-create-account-input
- name: createAccountSocialRelationInput
  property_count: 30
  slug: pipeliner-create-account-social-relation-input
- name: createApprovalInput
  property_count: 14
  slug: pipeliner-create-approval-input
- name: createCallInput
  property_count: 16
  slug: pipeliner-create-call-input
- name: createChatConversationInput
  property_count: 5
  slug: pipeliner-create-chat-conversation-input
- name: createClientInput
  property_count: 24
  slug: pipeliner-create-client-input
- name: createCloudObjectRelationInput
  property_count: 28
  slug: pipeliner-create-cloud-object-relation-input
- name: createCloudObjectTemplateInput
  property_count: 15
  slug: pipeliner-create-cloud-object-template-input
- name: createContactInput
  property_count: 45
  slug: pipeliner-create-contact-input
- name: createCountryCrmInput
  property_count: 5
  slug: pipeliner-create-country-crm-input
- name: createCurrencyExchangeRateInput
  property_count: 6
  slug: pipeliner-create-currency-exchange-rate-input
- name: createCurrencyExchangeRatesListInput
  property_count: 5
  slug: pipeliner-create-currency-exchange-rates-list-input
- name: createCurrencyInput
  property_count: 6
  slug: pipeliner-create-currency-input
- name: createCustomEntityInput
  property_count: 14
  slug: pipeliner-create-custom-entity-input
- name: createDataInput
  property_count: 10
  slug: pipeliner-create-data-input
- name: createMasterRightInput
  property_count: 162
  slug: pipeliner-create-master-right-input
- name: CurrencyExchangeRate
  property_count: 11
  slug: pipeliner-currency-exchange-rate
- name: CurrencyExchangeRatesList
  property_count: 8
  slug: pipeliner-currency-exchange-rates-list
- name: Currency
  property_count: 10
  slug: pipeliner-currency
- name: CustomEntity
  property_count: 23
  slug: pipeliner-custom-entity
- name: CustomEntityType
  property_count: 14
  slug: pipeliner-custom-entity-type
- name: Data
  property_count: 15
  slug: pipeliner-data
- name: Entity
  property_count: 20
  slug: pipeliner-entity
- name: Error
  property_count: 5
  slug: pipeliner-error
- name: GhostLeadOpptyContactRelation
  property_count: 16
  slug: pipeliner-ghost-lead-oppty-contact-relation
- name: MasterRight
  property_count: 165
  slug: pipeliner-master-right
- name: Opportunity
  property_count: 67
  slug: pipeliner-opportunity
- name: updateAccountInput
  property_count: 43
  slug: pipeliner-update-account-input
- name: updateCallInput
  property_count: 14
  slug: pipeliner-update-call-input
- name: updateChatConversationInput
  property_count: 3
  slug: pipeliner-update-chat-conversation-input
- name: updateClientInput
  property_count: 14
  slug: pipeliner-update-client-input
- name: updateCloudObjectTemplateInput
  property_count: 11
  slug: pipeliner-update-cloud-object-template-input
- name: updateContactInput
  property_count: 47
  slug: pipeliner-update-contact-input
- name: updateCountryCrmInput
  property_count: 3
  slug: pipeliner-update-country-crm-input
- name: updateCustomEntityInput
  property_count: 12
  slug: pipeliner-update-custom-entity-input
- name: updateDataInput
  property_count: 6
  slug: pipeliner-update-data-input
- name: updateMasterRightInput
  property_count: 160
  slug: pipeliner-update-master-right-input
jsonld:
- class_count: 120
  name: Pipeliner Context
  property_count: 255
  slug: pipeliner-context
layout: provider
modified: '2026-09-22'
name: Pipeliner CRM
nav: Providers
network: true
overview: 'Pipeliner CRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Account API, Activity API, Approval API, and 48 more. Tagged areas include CRM, Sales, Automation, Pipelines, and Cloud.


  The Pipeliner CRM catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pipeliner CRM''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Pipeliner CRM Plans Pricing
  plan_count: 3
  slug: pipeliner-plans-pricing
- name: Pipeliner CRM Price Estimates
  plan_count: 0
  slug: pipeliner-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Pipeliner CRM API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: pipeliner-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.37
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 58.9
    discoverability: 69.6
    operational_transparency: 16.7
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pipeliner/pipeliner-2026-10-11T112558.png
security:
- kind: authentication
  name: Pipeliner CRM Authentication
  slug: pipeliner-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pipeliner CRM Domain Security
  slug: pipeliner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pipeliner CRM Vulnerability Disclosure
  slug: pipeliner-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Pipeliner CRM Trust Center
  slug: pipeliner-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: pipeliner-client-list-and-fetch
  slug: pipeliner-client-list-and-fetch
- name: pipeliner-create-and-list-accounts
  slug: pipeliner-create-and-list-accounts
- name: pipeliner-create-and-list-webhook
  slug: pipeliner-create-and-list-webhook
- name: pipeliner-create-product
  slug: pipeliner-create-product
- name: pipeliner-manage-pipeline
  slug: pipeliner-manage-pipeline
slug: pipeliner
tags:
- CRM
- Sales
- Automation
- Pipelines
- Cloud
website: https://www.coevera.com/
---
