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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 311
  human_in_the_loop: 11
  name: vCita Agentic Access
  operation_count: 557
  slug: vcita-agentic-access
  summary_line: 557 operations · 311 acting · 11 human-in-the-loop
api_count: 16
apis:
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Activity Message API from vCita — 1 operation(s) for activity message.
  name: vCita Activity Message API
  slug: vcita-activity-message-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Where an activity came from.
  name: vCita Activity Source API
  slug: vcita-activity-source-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Transcribe audio files using multiple providers
  name: vCita AI Audio Transcriptions API
  slug: vcita-ai-audio-transcriptions-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Manage async chat completion runs
  name: vCita AI Chat Completion Runs API
  slug: vcita-ai-chat-completion-runs-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Create chat completions using multiple LLM providers
  name: vCita AI Chat Completions API
  slug: vcita-ai-chat-completions-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: AI chat behavior configuration for the authenticated business (**Staff tokens**).
  name: vCita AI Chat Configuration API
  slug: vcita-ai-chat-configuration-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Operations related to AI generation feedback management
  name: vCita AI Generation Feedback API
  slug: vcita-ai-generation-feedback-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Persisted AI Receptionist conversations for the authenticated business (**Staff tokens**).
  name: vCita AI Receptionist Conversation API
  slug: vcita-ai-receptionist-conversation-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The AI Recommendations API from vCita — 2 operation(s) for ai recommendations.
  name: vCita AI Recommendations API
  slug: vcita-ai-recommendations-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Operations related to smart reply generation and management
  name: vCita AI SmartReply API
  slug: vcita-ai-smartreply-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Manage async transcription runs
  name: vCita AI Transcription Runs API
  slug: vcita-ai-transcription-runs-api
- baseURL: https://api.vcita.biz/
  baseurl_source: declared
  description: The App Assignments API from vCita — 2 operation(s) for app assignments.
  name: vCita App Assignments API
  slug: vcita-app-assignments-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: CRUD operations for third-party app business mappings
  name: vCita App Business Mappings API
  slug: vcita-app-business-mappings-api
- baseURL: https://api.vcita.biz/
  baseurl_source: declared
  description: The Applications API from vCita — 9 operation(s) for applications.
  name: vCita Applications API
  slug: vcita-applications-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Appointments API from vCita — 3 operation(s) for appointments.
  name: vCita Appointments API
  slug: vcita-appointments-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Apps API from vCita — 1 operation(s) for apps.
  name: vCita Apps API
  slug: vcita-apps-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Automation API from vCita — 2 operation(s) for automation.
  name: vCita Automation API
  slug: vcita-automation-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Availability Slots API from vCita — 1 operation(s) for availability slots.
  name: vCita Availability Slots API
  slug: vcita-availability-slots-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Available Phone Numbers API from vCita — 1 operation(s) for available phone numbers.
  name: vCita Available Phone Numbers API
  slug: vcita-available-phone-numbers-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The BizAI Business Rules API from vCita — 5 operation(s) for bizai business rules.
  name: vCita BizAI Business Rules API
  slug: vcita-bizai-business-rules-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The BizAI Chat Messages API from vCita — 1 operation(s) for bizai chat messages.
  name: vCita BizAI Chat Messages API
  slug: vcita-bizai-chat-messages-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The BizAI Chats API from vCita — 2 operation(s) for bizai chats.
  name: vCita BizAI Chats API
  slug: vcita-bizai-chats-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Bookings API from vCita — 11 operation(s) for bookings.
  name: vCita Bookings API
  slug: vcita-bookings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Bulk Taxes API from vCita — 2 operation(s) for bulk taxes.
  name: vCita Bulk Taxes API
  slug: vcita-bulk-taxes-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Bundled Offering API from vCita — 3 operation(s) for bundled offering.
  name: vCita Bundled Offering API
  slug: vcita-bundled-offering-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business account usage API from vCita — 1 operation(s) for business account usage.
  name: vCita Business account usage API
  slug: vcita-business-account-usage-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business AI Settings API from vCita — 1 operation(s) for business ai settings.
  name: vCita Business AI Settings API
  slug: vcita-business-ai-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business API from vCita — 9 operation(s) for business.
  name: vCita Business API
  slug: vcita-business-api
- baseURL: https://api.vcita.biz/
  baseurl_source: declared
  description: The Business App Installs API from vCita — 2 operation(s) for business app installs.
  name: vCita Business App Installs API
  slug: vcita-business-app-installs-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business Attributes API from vCita — 1 operation(s) for business attributes.
  name: vCita Business Attributes API
  slug: vcita-business-attributes-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business Branding API from vCita — 1 operation(s) for business branding.
  name: vCita Business Branding API
  slug: vcita-business-branding-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business Cart API from vCita — 2 operation(s) for business cart.
  name: vCita Business Cart API
  slug: vcita-business-cart-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Operations for managing business phone numbers
  name: vCita Business Phone Numbers API
  slug: vcita-business-phone-numbers-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business Reviews Settings API from vCita — 2 operation(s) for business reviews settings.
  name: vCita Business Reviews Settings API
  slug: vcita-business-reviews-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business Role API from vCita — 2 operation(s) for business role.
  name: vCita Business Role API
  slug: vcita-business-role-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Business Settings API from vCita — 1 operation(s) for business settings.
  name: vCita Business Settings API
  slug: vcita-business-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Card API from vCita — 3 operation(s) for card.
  name: vCita Card API
  slug: vcita-card-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Card Requests API from vCita — 2 operation(s) for card requests.
  name: vCita Card Requests API
  slug: vcita-card-requests-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Cards API from vCita — 3 operation(s) for cards.
  name: vCita Cards API
  slug: vcita-cards-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Carts API from vCita — 2 operation(s) for carts.
  name: vCita Carts API
  slug: vcita-carts-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Categories API from vCita — 1 operation(s) for categories.
  name: vCita Categories API
  slug: vcita-categories-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Client Messages API from vCita — 1 operation(s) for client messages.
  name: vCita Client Messages API
  slug: vcita-client-messages-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Client Notes API from vCita — 2 operation(s) for client notes.
  name: vCita Client Notes API
  slug: vcita-client-notes-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Client Packages API from vCita — 7 operation(s) for client packages.
  name: vCita Client Packages API
  slug: vcita-client-packages-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Client Payment Cards API from vCita — 2 operation(s) for client payment cards.
  name: vCita Client Payment Cards API
  slug: vcita-client-payment-cards-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Client Settings API from vCita — 2 operation(s) for client settings.
  name: vCita Client Settings API
  slug: vcita-client-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Clients API from vCita — 3 operation(s) for clients.
  name: vCita Clients API
  slug: vcita-clients-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: 'Nexmo-based communication gateway endpoints for SMS/messaging channels. These endpoints follow an async webhook-based lifecycle: channels and sessions start as ''pending'' and are activated asynchronous'
  name: vCita Communication Messages (SMS) API
  slug: vcita-communication-messages-sms-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Operations for retrieving contact-level channel availability
  name: vCita Contact Channels API
  slug: vcita-contact-channels-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Conversations API from vCita — 3 operation(s) for conversations.
  name: vCita Conversations API
  slug: vcita-conversations-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Coupons API from vCita — 9 operation(s) for coupons.
  name: vCita Coupons API
  slug: vcita-coupons-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Credit Note API from vCita — 2 operation(s) for credit note.
  name: vCita Credit Note API
  slug: vcita-credit-note-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Deposits API from vCita — 4 operation(s) for deposits.
  name: vCita Deposits API
  slug: vcita-deposits-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Directory API from vCita — 3 operation(s) for directory.
  name: vCita Directory API
  slug: vcita-directory-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Operations for managing Directory IDP configurations
  name: vCita Directory IDP API
  slug: vcita-directory-idp-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Directory Offering API from vCita — 2 operation(s) for directory offering.
  name: vCita Directory Offering API
  slug: vcita-directory-offering-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Documents API from vCita — 1 operation(s) for documents.
  name: vCita Documents API
  slug: vcita-documents-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Estimates API from vCita — 4 operation(s) for estimates.
  name: vCita Estimates API
  slug: vcita-estimates-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Event Attendances API from vCita — 1 operation(s) for event attendances.
  name: vCita Event Attendances API
  slug: vcita-event-attendances-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Event Instance API from vCita — 1 operation(s) for event instance.
  name: vCita Event Instance API
  slug: vcita-event-instance-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The ExternalCalendarItems API from vCita — 9 operation(s) for externalcalendaritems.
  name: vCita External Calendar Items API
  slug: vcita-externalcalendaritems-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Feature flag catalog management
  name: vCita Feature Flags API
  slug: vcita-feature-flags-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Features Packages API from vCita — 3 operation(s) for features packages.
  name: vCita Features Packages API
  slug: vcita-features-packages-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Fields API from vCita — 2 operation(s) for fields.
  name: vCita Fields API
  slug: vcita-fields-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The File Relations API from vCita — 2 operation(s) for file relations.
  name: vCita File Relations API
  slug: vcita-file-relations-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Files API from vCita — 2 operation(s) for files.
  name: vCita Files API
  slug: vcita-files-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Forms API from vCita — 5 operation(s) for forms.
  name: vCita Forms API
  slug: vcita-forms-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The IDP Actor API facilitates seamless CRUD operations for managing users in an IDP integrated with SSO to the inTandem authorization bridge.
  name: vCita IDP Actor Mapping API
  slug: vcita-idp-actor-mapping-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Import API from vCita — 4 operation(s) for import.
  name: vCita Import API
  slug: vcita-import-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Invoice API from vCita — 2 operation(s) for invoice.
  name: vCita Invoice API
  slug: vcita-invoice-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Invoices API from vCita — 7 operation(s) for invoices.
  name: vCita Invoices API
  slug: vcita-invoices-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The JWKS API from vCita — 2 operation(s) for jwks.
  name: vCita JWKS API
  slug: vcita-jwks-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The LeadGen API from vCita — 1 operation(s) for leadgen.
  name: vCita Lead Gen API
  slug: vcita-leadgen-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Manage feature flags in the license catalog. Admin actors only.
  name: vCita License Features API
  slug: vcita-license-features-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Manage Numbers API from vCita — 4 operation(s) for manage numbers.
  name: vCita Manage Numbers API
  slug: vcita-manage-numbers-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Matters API from vCita — 15 operation(s) for matters.
  name: vCita Matters API
  slug: vcita-matters-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Messages API from vCita — 2 operation(s) for messages.
  name: vCita Messages API
  slug: vcita-messages-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Messaging Channels API from vCita — 1 operation(s) for messaging channels.
  name: vCita Messaging Channels API
  slug: vcita-messaging-channels-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: CRUD operations for navigation menu items
  name: vCita Navigation Items API
  slug: vcita-navigation-items-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Notification Templates API from vCita — 2 operation(s) for notification templates.
  name: vCita Notification Templates API
  slug: vcita-notification-templates-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The offering API facilitates seamless CRUD operations, allowing staff to create, retrieve, update, and delete offering items, and related entities with ease.
  name: vCita Offering API
  slug: vcita-offering-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Online Profiles API from vCita — 3 operation(s) for online profiles.
  name: vCita Online Profiles API
  slug: vcita-online-profiles-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The OpenID API from vCita — 1 operation(s) for openid.
  name: vCita OpenID API
  slug: vcita-openid-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Packages API from vCita — 8 operation(s) for packages.
  name: vCita Packages API
  slug: vcita-packages-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Partners API API from vCita — 11 operation(s) for partners api.
  name: vCita Partners API
  slug: vcita-partners-api-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Cards API from vCita — 1 operation(s) for payment cards.
  name: vCita Payment Cards API
  slug: vcita-payment-cards-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Checkout API from vCita — 2 operation(s) for payment checkout.
  name: vCita Payment Checkout API
  slug: vcita-payment-checkout-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Gateways API from vCita — 3 operation(s) for payment gateways.
  name: vCita Payment Gateways API
  slug: vcita-payment-gateways-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Plan API from vCita — 2 operation(s) for payment plan.
  name: vCita Payment Plan API
  slug: vcita-payment-plan-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Requests API from vCita — 5 operation(s) for payment requests.
  name: vCita Payment Requests API
  slug: vcita-payment-requests-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Settings API from vCita — 2 operation(s) for payment settings.
  name: vCita Payment Settings API
  slug: vcita-payment-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payment Statuses API from vCita — 2 operation(s) for payment statuses.
  name: vCita Payment Statuses API
  slug: vcita-payment-statuses-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payments API from vCita — 7 operation(s) for payments.
  name: vCita Payments API
  slug: vcita-payments-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Payouts API from vCita — 2 operation(s) for payouts.
  name: vCita Payouts API
  slug: vcita-payouts-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Permission API from vCita — 1 operation(s) for permission.
  name: vCita Permission API
  slug: vcita-permission-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Product Orders API from vCita — 3 operation(s) for product orders.
  name: vCita Product Orders API
  slug: vcita-product-orders-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Products API from vCita — 2 operation(s) for products.
  name: vCita Products API
  slug: vcita-products-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Quota Balance API from vCita — 1 operation(s) for quota balance.
  name: vCita Quota Balance API
  slug: vcita-quota-balance-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Quota Consumption API from vCita — 1 operation(s) for quota consumption.
  name: vCita Quota Consumption API
  slug: vcita-quota-consumption-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Refunds API from vCita — 1 operation(s) for refunds.
  name: vCita Refunds API
  slug: vcita-refunds-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Resource API from vCita — 2 operation(s) for resource.
  name: vCita Resource API
  slug: vcita-resource-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Resource Type API from vCita — 2 operation(s) for resource type.
  name: vCita Resource Type API
  slug: vcita-resource-type-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Sales API from vCita — 4 operation(s) for sales.
  name: vCita Sales API
  slug: vcita-sales-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Sales Reports API from vCita — 3 operation(s) for sales reports.
  name: vCita Sales Reports API
  slug: vcita-sales-reports-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Scheduled Payment Rule API from vCita — 3 operation(s) for scheduled payment rule.
  name: vCita Scheduled Payment Rule API
  slug: vcita-scheduled-payment-rule-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Search API from vCita — 2 operation(s) for search.
  name: vCita Search API
  slug: vcita-search-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Service OAuth API from vCita — 1 operation(s) for service oauth.
  name: vCita Service OAuth API
  slug: vcita-service-oauth-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Services API from vCita — 5 operation(s) for services.
  name: vCita Services API
  slug: vcita-services-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The SKU API from vCita — 1 operation(s) for sku.
  name: vCita SKU API
  slug: vcita-sku-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff activity API from vCita — 1 operation(s) for staff activity.
  name: vCita Staff activity API
  slug: vcita-staff-activity-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff AI Settings API from vCita — 1 operation(s) for staff ai settings.
  name: vCita Staff AI Settings API
  slug: vcita-staff-ai-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff API from vCita — 6 operation(s) for staff.
  name: vCita Staff API
  slug: vcita-staff-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Availability API from vCita — 1 operation(s) for staff availability.
  name: vCita Staff Availability API
  slug: vcita-staff-availability-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Business Role API from vCita — 2 operation(s) for staff business role.
  name: vCita Staff Business Role API
  slug: vcita-staff-business-role-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Member API from vCita — 1 operation(s) for staff member.
  name: vCita Staff Member API
  slug: vcita-staff-member-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Notification API from vCita — 3 operation(s) for staff notification.
  name: vCita Staff Notification API
  slug: vcita-staff-notification-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Permission API from vCita — 1 operation(s) for staff permission.
  name: vCita Staff Permission API
  slug: vcita-staff-permission-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Permission Override List API from vCita — 2 operation(s) for staff permission override list.
  name: vCita Staff Permission Override List API
  slug: vcita-staff-permission-override-list-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Staff Quick Action Lists API from vCita — 2 operation(s) for staff quick action lists.
  name: vCita Staff Quick Action Lists API
  slug: vcita-staff-quick-action-lists-api
- baseURL: https://api.vcita.biz/
  baseurl_source: declared
  description: The Staff Widgets Board API from vCita — 2 operation(s) for staff widgets board.
  name: vCita Staff Widgets Board API
  slug: vcita-staff-widgets-board-api
- baseURL: https://api.vcita.biz/
  baseurl_source: declared
  description: The Staff Widgets Boards Template API from vCita — 2 operation(s) for staff widgets boards template.
  name: vCita Staff Widgets Boards Template API
  slug: vcita-staff-widgets-boards-template-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Subscription API from vCita — 3 operation(s) for subscription.
  name: vCita Subscription API
  slug: vcita-subscription-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Taxes API from vCita — 2 operation(s) for taxes.
  name: vCita Taxes API
  slug: vcita-taxes-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Tokens API from vCita — 3 operation(s) for tokens.
  name: vCita Tokens API
  slug: vcita-tokens-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Transactions API from vCita — 2 operation(s) for transactions.
  name: vCita Transactions API
  slug: vcita-transactions-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Typing Indicator API from vCita — 1 operation(s) for typing indicator.
  name: vCita Typing Indicator API
  slug: vcita-typing-indicator-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The View Filters API from vCita — 1 operation(s) for view filters.
  name: vCita View Filters API
  slug: vcita-view-filters-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Views API from vCita — 3 operation(s) for views.
  name: vCita Views API
  slug: vcita-views-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Views Columns API from vCita — 1 operation(s) for views columns.
  name: vCita Views Columns API
  slug: vcita-views-columns-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Voice Call API from vCita — 2 operation(s) for voice call.
  name: vCita Voice Call API
  slug: vcita-voice-call-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Voice Call Quota API from vCita — 1 operation(s) for voice call quota.
  name: vCita Voice Call Quota API
  slug: vcita-voice-call-quota-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Voice Call Recordings API from vCita — 1 operation(s) for voice call recordings.
  name: vCita Voice Call Recordings API
  slug: vcita-voice-call-recordings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Voice Call Reports API from vCita — 1 operation(s) for voice call reports.
  name: vCita Voice Call Reports API
  slug: vcita-voice-call-reports-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Voice Call Settings API from vCita — 2 operation(s) for voice call settings.
  name: vCita Voice Call Settings API
  slug: vcita-voice-call-settings-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Voice Call Transcripts API from vCita — 1 operation(s) for voice call transcripts.
  name: vCita Voice Call Transcripts API
  slug: vcita-voice-call-transcripts-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: Widget configuration resources under `/v3/online_presence/widget_configurations`.
  name: vCita Web AI Widget API
  slug: vcita-web-ai-widget-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Webhooks API from vCita — 3 operation(s) for webhooks.
  name: vCita Webhooks API
  slug: vcita-webhooks-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Weekly availability API from vCita — 2 operation(s) for weekly availability.
  name: vCita Weekly availability API
  slug: vcita-weekly-availability-api
- baseURL: https://api.vcita.biz/
  baseurl_source: declared
  description: The Widget API from vCita — 2 operation(s) for widget.
  name: vCita Widget API
  slug: vcita-widget-api
- baseURL: https://api.vcita.biz
  baseurl_source: declared
  description: The Wizard API from vCita — 2 operation(s) for wizard.
  name: vCita Wizard API
  slug: vcita-wizard-api
artifact_total: 152
asyncapis:
- description: ''
  name: Vcita Webhooks
  slug: vcita-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vcita/capabilities/vcita-capability-edges.yml
  title: vCita Business Capability Map
  type: CapabilityMap
  url: capabilities/vcita-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vcita/agentic-access/vcita-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vcita-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vcita/plans/vcita-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vcita-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vcita/rules/vcita-rules.yml
  title: ''
  type: Spectral
  url: rules/vcita-rules.yml
- group: design
  href: https://artifacts.apis.io/vcita/json-ld/vcita-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vcita-context.jsonld
- group: design
  href: https://artifacts.apis.io/vcita/vocabulary/vcita-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vcita-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vcita/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vcita/asyncapi/vcita-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vcita-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vcita/data-model/vcita-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vcita-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vcita/authentication/vcita-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vcita-authentication.yml
- group: operate
  href: https://artifacts.apis.io/vcita/lifecycle/vcita-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vcita-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vcita/lifecycle/vcita-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vcita-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vcita/errors/vcita-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vcita-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vcita/conformance/vcita-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vcita-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vcita/llms/vcita-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vcita-llms.txt
- group: agent
  href: https://artifacts.apis.io/vcita/well-known/vcita-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vcita-well-known.yml
- group: other
  href: https://artifacts.apis.io/vcita/hosts/vcita-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vcita-hosts.yml
- group: other
  href: https://artifacts.apis.io/vcita/vendors/vcita-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vcita-vendors.yml
- group: build
  href: https://artifacts.apis.io/vcita/packages/vcita-packages.yml
  title: ''
  type: SDKs
  url: packages/vcita-packages.yml
- group: build
  href: https://artifacts.apis.io/vcita/packages/vcita-packages.yml
  title: ''
  type: Packages
  url: packages/vcita-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vcita.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.vcita.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vcita.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vcita.com:443/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.vcita.com:443/press
- group: start
  title: ''
  type: Login
  url: https://www.vcita.com:443/login
- group: company
  title: ''
  type: Blog
  url: https://www.vcita.com:443/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.intandem.tech/docs/quickstart-platform-api-management
- group: docs
  title: ''
  type: Documentation
  url: https://developers.vcita.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vcita
- group: auth
  href: https://artifacts.apis.io/vcita/security/vcita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vcita-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vcita.com/
created: '2026-11-15'
description: vCita provides an all‑in‑one small business management platform powered by AI, offering CRM, billing and invoicing, online scheduling, client portal, marketing campaigns, and AI‑driven voice and chat receptionists. It helps small businesses streamline client communication, automate lead management, and grow efficiently with integrated tools and AI assistance.
image: https://static.vcita.com/wps-content/2025/04/small-business-management-software-vcita.jpg.webp
json_schemas:
- name: CreateAppAssignmentRequestDto
  property_count: 5
  slug: vcita-create-app-assignment-request-dto
- name: CreateBusinessAppInstallRequestDto
  property_count: 2
  slug: vcita-create-business-app-install-request-dto
- name: Response
  property_count: 2
  slug: vcita-response
jsonld:
- class_count: 120
  name: Vcita Context
  property_count: 313
  slug: vcita-context
layout: provider
modified: '2026-11-15'
name: vCita
nav: Providers
network: true
overview: 'vCita publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 140 APIs, including Activity Message API, Activity Source API, AI Audio Transcriptions API, and 137 more. Tagged areas include Company, Small Business, CRM, Scheduling, and Invoicing.


  The vCita catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  vCita''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: vCita Plans Pricing
  plan_count: 3
  slug: vcita-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: vCita API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 18
  slug: vcita-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.2
    developer_ergonomics: 37.8
    discoverability: 80.4
    operational_transparency: 19.0
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.1
      total: 140
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: vCita Authentication
  slug: vcita-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: vCita Domain Security
  slug: vcita-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: vcita-manage-business-phone-numbers
  slug: vcita-manage-business-phone-numbers
  url: https://artifacts.apis.io/vcita/skills/vcita-manage-business-phone-numbers.md
- name: vcita-manage-online-profile
  slug: vcita-manage-online-profile
  url: https://artifacts.apis.io/vcita/skills/vcita-manage-online-profile.md
slug: vcita
tags:
- Company
- Small Business
- CRM
- Scheduling
- Invoicing
- Artificial Intelligence
website: https://vcita.com/
---
