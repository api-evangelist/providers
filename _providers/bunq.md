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
  - security
  - sandbox
  trial: false
  try_now: true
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 235
  human_in_the_loop: 0
  name: bunq Agentic Access
  operation_count: 480
  slug: bunq-agentic-access
  summary_line: 480 operations · 235 acting
api_count: 1
apis:
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: Upload and retrieve attachment content.
  name: bunq Attachment API
  slug: bunq-attachment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: Debit and credit cards linked to monetary accounts.
  name: bunq Card API
  slug: bunq-card-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: Generate and download account statement exports (CSV, MT940, PDF).
  name: bunq Customer Statement API
  slug: bunq-customer-statement-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: Bank, savings, and joint accounts holding money.
  name: bunq Monetary Account API
  slug: bunq-monetary-account-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: Execute and read payments (including SEPA) for a monetary account.
  name: bunq Payment API
  slug: bunq-payment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: Create and read payment requests (money you ask another party to pay).
  name: bunq Request Inquiry API
  slug: bunq-request-inquiry-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The authenticated user (person, company, or payment service provider).
  name: bunq User API
  slug: bunq-user-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The additional-transaction-information-category API from bunq — 1 operation(s) for additional-transaction-information-category.
  name: bunq Additional Transaction Information Category API
  slug: bunq-additional-transaction-information-category-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The additional-transaction-information-category-user-defined API from bunq — 1 operation(s) for additional-transaction-information-category-user-defined.
  name: bunq Additional Transaction Information Category User Defined API
  slug: bunq-additional-transaction-information-category-user-defined-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The attachment-public API from bunq — 2 operation(s) for attachment-public.
  name: bunq Attachment Public API
  slug: bunq-attachment-public-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The avatar API from bunq — 2 operation(s) for avatar.
  name: bunq Avatar API
  slug: bunq-avatar-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The billing-contract-subscription API from bunq — 1 operation(s) for billing-contract-subscription.
  name: bunq Billing Contract Subscription API
  slug: bunq-billing-contract-subscription-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The bunqme-fundraiser-profile API from bunq — 2 operation(s) for bunqme-fundraiser-profile.
  name: bunq Bunqme Fundraiser Profile API
  slug: bunq-bunqme-fundraiser-profile-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The bunqme-fundraiser-result API from bunq — 1 operation(s) for bunqme-fundraiser-result.
  name: bunq Bunqme Fundraiser Result API
  slug: bunq-bunqme-fundraiser-result-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The bunqme-tab API from bunq — 2 operation(s) for bunqme-tab.
  name: bunq Bunqme Tab API
  slug: bunq-bunqme-tab-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The bunqme-tab-result-response API from bunq — 1 operation(s) for bunqme-tab-result-response.
  name: bunq Bunqme Tab Result Response API
  slug: bunq-bunqme-tab-result-response-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The callback-url API from bunq — 2 operation(s) for callback-url.
  name: bunq Callback URL API
  slug: bunq-callback-url-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The card-batch API from bunq — 1 operation(s) for card-batch.
  name: bunq Card Batch API
  slug: bunq-card-batch-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The card-batch-replace API from bunq — 1 operation(s) for card-batch-replace.
  name: bunq Card Batch Replace API
  slug: bunq-card-batch-replace-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The card-credit API from bunq — 1 operation(s) for card-credit.
  name: bunq Card Credit API
  slug: bunq-card-credit-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The card-debit API from bunq — 1 operation(s) for card-debit.
  name: bunq Card Debit API
  slug: bunq-card-debit-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The card-name API from bunq — 1 operation(s) for card-name.
  name: bunq Card Name API
  slug: bunq-card-name-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The certificate-pinned API from bunq — 2 operation(s) for certificate-pinned.
  name: bunq Certificate Pinned API
  slug: bunq-certificate-pinned-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The challenge-request API from bunq — 1 operation(s) for challenge-request.
  name: bunq Challenge Request API
  slug: bunq-challenge-request-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The company API from bunq — 2 operation(s) for company.
  name: bunq Company API
  slug: bunq-company-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The confirmation-of-funds API from bunq — 1 operation(s) for confirmation-of-funds.
  name: bunq Confirmation Of Funds API
  slug: bunq-confirmation-of-funds-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The content API from bunq — 9 operation(s) for content.
  name: bunq Content API
  slug: bunq-content-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The credential-password-ip API from bunq — 2 operation(s) for credential-password-ip.
  name: bunq Credential Password Ip API
  slug: bunq-credential-password-ip-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The currency-cloud-beneficiary API from bunq — 2 operation(s) for currency-cloud-beneficiary.
  name: bunq Currency Cloud Beneficiary API
  slug: bunq-currency-cloud-beneficiary-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The currency-cloud-beneficiary-requirement API from bunq — 1 operation(s) for currency-cloud-beneficiary-requirement.
  name: bunq Currency Cloud Beneficiary Requirement API
  slug: bunq-currency-cloud-beneficiary-requirement-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The currency-cloud-payment-quote API from bunq — 1 operation(s) for currency-cloud-payment-quote.
  name: bunq Currency Cloud Payment Quote API
  slug: bunq-currency-cloud-payment-quote-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The currency-conversion API from bunq — 2 operation(s) for currency-conversion.
  name: bunq Currency Conversion API
  slug: bunq-currency-conversion-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The currency-conversion-quote API from bunq — 2 operation(s) for currency-conversion-quote.
  name: bunq Currency Conversion Quote API
  slug: bunq-currency-conversion-quote-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The definition API from bunq — 1 operation(s) for definition.
  name: bunq Definition API
  slug: bunq-definition-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The device API from bunq — 2 operation(s) for device.
  name: bunq Device API
  slug: bunq-device-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The device-server API from bunq — 2 operation(s) for device-server.
  name: bunq Device Server API
  slug: bunq-device-server-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The draft-payment API from bunq — 2 operation(s) for draft-payment.
  name: bunq Draft Payment API
  slug: bunq-draft-payment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The event API from bunq — 2 operation(s) for event.
  name: bunq Event API
  slug: bunq-event-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The export-annual-overview API from bunq — 2 operation(s) for export-annual-overview.
  name: bunq Export Annual Overview API
  slug: bunq-export-annual-overview-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The export-rib API from bunq — 2 operation(s) for export-rib.
  name: bunq Export Rib API
  slug: bunq-export-rib-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The export-statement-card API from bunq — 2 operation(s) for export-statement-card.
  name: bunq Export Statement Card API
  slug: bunq-export-statement-card-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The export-statement-card-csv API from bunq — 2 operation(s) for export-statement-card-csv.
  name: bunq Export Statement Card CSV API
  slug: bunq-export-statement-card-csv-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The export-statement-card-pdf API from bunq — 2 operation(s) for export-statement-card-pdf.
  name: bunq Export Statement Card PDF API
  slug: bunq-export-statement-card-pdf-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The feature-announcement API from bunq — 1 operation(s) for feature-announcement.
  name: bunq Feature Announcement API
  slug: bunq-feature-announcement-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The generated-cvc2 API from bunq — 2 operation(s) for generated-cvc2.
  name: bunq Generated Cvc2 API
  slug: bunq-generated-cvc2-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The health-check API from bunq — 1 operation(s) for health-check.
  name: bunq Health Check API
  slug: bunq-health-check-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The ideal-merchant-transaction API from bunq — 2 operation(s) for ideal-merchant-transaction.
  name: bunq Ideal Merchant Transaction API
  slug: bunq-ideal-merchant-transaction-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The insight-preference-date API from bunq — 1 operation(s) for insight-preference-date.
  name: bunq Insight Preference Date API
  slug: bunq-insight-preference-date-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The insights API from bunq — 1 operation(s) for insights.
  name: bunq Insights API
  slug: bunq-insights-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The insights-search API from bunq — 1 operation(s) for insights-search.
  name: bunq Insights Search API
  slug: bunq-insights-search-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The installation API from bunq — 2 operation(s) for installation.
  name: bunq Installation API
  slug: bunq-installation-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The instance API from bunq — 2 operation(s) for instance.
  name: bunq Instance API
  slug: bunq-instance-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The invoice API from bunq — 4 operation(s) for invoice.
  name: bunq Invoice API
  slug: bunq-invoice-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The invoice-export API from bunq — 2 operation(s) for invoice-export.
  name: bunq Invoice Export API
  slug: bunq-invoice-export-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The ip API from bunq — 2 operation(s) for ip.
  name: bunq Ip API
  slug: bunq-ip-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The legal-name API from bunq — 1 operation(s) for legal-name.
  name: bunq Legal Name API
  slug: bunq-legal-name-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The limit API from bunq — 1 operation(s) for limit.
  name: bunq Limit API
  slug: bunq-limit-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The mastercard-action API from bunq — 2 operation(s) for mastercard-action.
  name: bunq Mastercard Action API
  slug: bunq-mastercard-action-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The monetary-account-bank API from bunq — 2 operation(s) for monetary-account-bank.
  name: bunq Monetary Account Bank API
  slug: bunq-monetary-account-bank-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The monetary-account-card API from bunq — 2 operation(s) for monetary-account-card.
  name: bunq Monetary Account Card API
  slug: bunq-monetary-account-card-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The monetary-account-external API from bunq — 2 operation(s) for monetary-account-external.
  name: bunq Monetary Account External API
  slug: bunq-monetary-account-external-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The monetary-account-external-savings API from bunq — 2 operation(s) for monetary-account-external-savings.
  name: bunq Monetary Account External Savings API
  slug: bunq-monetary-account-external-savings-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The monetary-account-joint API from bunq — 2 operation(s) for monetary-account-joint.
  name: bunq Monetary Account Joint API
  slug: bunq-monetary-account-joint-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The monetary-account-savings API from bunq — 2 operation(s) for monetary-account-savings.
  name: bunq Monetary Account Savings API
  slug: bunq-monetary-account-savings-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The name API from bunq — 1 operation(s) for name.
  name: bunq Name API
  slug: bunq-name-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The note-attachment API from bunq — 40 operation(s) for note-attachment.
  name: bunq Note Attachment API
  slug: bunq-note-attachment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The note-text API from bunq — 40 operation(s) for note-text.
  name: bunq Note Text API
  slug: bunq-note-text-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The notification-filter-email API from bunq — 1 operation(s) for notification-filter-email.
  name: bunq Notification Filter Email API
  slug: bunq-notification-filter-email-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The notification-filter-failure API from bunq — 1 operation(s) for notification-filter-failure.
  name: bunq Notification Filter Failure API
  slug: bunq-notification-filter-failure-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The notification-filter-push API from bunq — 1 operation(s) for notification-filter-push.
  name: bunq Notification Filter Push API
  slug: bunq-notification-filter-push-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The notification-filter-url API from bunq — 2 operation(s) for notification-filter-url.
  name: bunq Notification Filter URL API
  slug: bunq-notification-filter-url-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The oauth-client API from bunq — 2 operation(s) for oauth-client.
  name: bunq OAUTH Client API
  slug: bunq-oauth-client-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The payment-auto-allocate API from bunq — 3 operation(s) for payment-auto-allocate.
  name: bunq Payment Auto Allocate API
  slug: bunq-payment-auto-allocate-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The payment-batch API from bunq — 2 operation(s) for payment-batch.
  name: bunq Payment Batch API
  slug: bunq-payment-batch-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The payment-service-provider-credential API from bunq — 2 operation(s) for payment-service-provider-credential.
  name: bunq Payment Service Provider Credential API
  slug: bunq-payment-service-provider-credential-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The payment-service-provider-draft-payment API from bunq — 2 operation(s) for payment-service-provider-draft-payment.
  name: bunq Payment Service Provider Draft Payment API
  slug: bunq-payment-service-provider-draft-payment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The payment-service-provider-issuer-transaction API from bunq — 2 operation(s) for payment-service-provider-issuer-transaction.
  name: bunq Payment Service Provider Issuer Transaction API
  slug: bunq-payment-service-provider-issuer-transaction-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The pdf-content API from bunq — 1 operation(s) for pdf-content.
  name: bunq PDF Content API
  slug: bunq-pdf-content-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The replace API from bunq — 1 operation(s) for replace.
  name: bunq Replace API
  slug: bunq-replace-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The request-inquiry-batch API from bunq — 2 operation(s) for request-inquiry-batch.
  name: bunq Request Inquiry Batch API
  slug: bunq-request-inquiry-batch-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The request-response API from bunq — 2 operation(s) for request-response.
  name: bunq Request Response API
  slug: bunq-request-response-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The sandbox-user-company API from bunq — 1 operation(s) for sandbox-user-company.
  name: bunq Sandbox User Company API
  slug: bunq-sandbox-user-company-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The sandbox-user-person API from bunq — 1 operation(s) for sandbox-user-person.
  name: bunq Sandbox User Person API
  slug: bunq-sandbox-user-person-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The schedule API from bunq — 3 operation(s) for schedule.
  name: bunq Schedule API
  slug: bunq-schedule-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The schedule-instance API from bunq — 2 operation(s) for schedule-instance.
  name: bunq Schedule Instance API
  slug: bunq-schedule-instance-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The schedule-payment API from bunq — 2 operation(s) for schedule-payment.
  name: bunq Schedule Payment API
  slug: bunq-schedule-payment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The schedule-payment-batch API from bunq — 2 operation(s) for schedule-payment-batch.
  name: bunq Schedule Payment Batch API
  slug: bunq-schedule-payment-batch-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The server-error API from bunq — 1 operation(s) for server-error.
  name: bunq Server Error API
  slug: bunq-server-error-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The server-public-key API from bunq — 1 operation(s) for server-public-key.
  name: bunq Server Public Key API
  slug: bunq-server-public-key-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The session API from bunq — 1 operation(s) for session.
  name: bunq Session API
  slug: bunq-session-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The session-server API from bunq — 1 operation(s) for session-server.
  name: bunq Session Server API
  slug: bunq-session-server-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The share-invite-monetary-account-inquiry API from bunq — 2 operation(s) for share-invite-monetary-account-inquiry.
  name: bunq Share Invite Monetary Account Inquiry API
  slug: bunq-share-invite-monetary-account-inquiry-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The share-invite-monetary-account-response API from bunq — 2 operation(s) for share-invite-monetary-account-response.
  name: bunq Share Invite Monetary Account Response API
  slug: bunq-share-invite-monetary-account-response-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The sofort-merchant-transaction API from bunq — 2 operation(s) for sofort-merchant-transaction.
  name: bunq Sofort Merchant Transaction API
  slug: bunq-sofort-merchant-transaction-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The statement API from bunq — 2 operation(s) for statement.
  name: bunq Statement API
  slug: bunq-statement-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The switch-service-payment API from bunq — 1 operation(s) for switch-service-payment.
  name: bunq Switch Service Payment API
  slug: bunq-switch-service-payment-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The token-qr-request-ideal API from bunq — 1 operation(s) for token-qr-request-ideal.
  name: bunq Token Qr Request Ideal API
  slug: bunq-token-qr-request-ideal-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The token-qr-request-sofort API from bunq — 1 operation(s) for token-qr-request-sofort.
  name: bunq Token Qr Request Sofort API
  slug: bunq-token-qr-request-sofort-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-currency API from bunq — 1 operation(s) for transferwise-currency.
  name: bunq Transferwise Currency API
  slug: bunq-transferwise-currency-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-quote API from bunq — 2 operation(s) for transferwise-quote.
  name: bunq Transferwise Quote API
  slug: bunq-transferwise-quote-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-quote-temporary API from bunq — 2 operation(s) for transferwise-quote-temporary.
  name: bunq Transferwise Quote Temporary API
  slug: bunq-transferwise-quote-temporary-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-recipient API from bunq — 2 operation(s) for transferwise-recipient.
  name: bunq Transferwise Recipient API
  slug: bunq-transferwise-recipient-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-recipient-requirement API from bunq — 1 operation(s) for transferwise-recipient-requirement.
  name: bunq Transferwise Recipient Requirement API
  slug: bunq-transferwise-recipient-requirement-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-transfer API from bunq — 2 operation(s) for transferwise-transfer.
  name: bunq Transferwise Transfer API
  slug: bunq-transferwise-transfer-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-transfer-requirement API from bunq — 1 operation(s) for transferwise-transfer-requirement.
  name: bunq Transferwise Transfer Requirement API
  slug: bunq-transferwise-transfer-requirement-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The transferwise-user API from bunq — 1 operation(s) for transferwise-user.
  name: bunq Transferwise User API
  slug: bunq-transferwise-user-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The tree-progress API from bunq — 1 operation(s) for tree-progress.
  name: bunq Tree Progress API
  slug: bunq-tree-progress-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The user-company API from bunq — 1 operation(s) for user-company.
  name: bunq User Company API
  slug: bunq-user-company-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The user-payment-service-provider API from bunq — 1 operation(s) for user-payment-service-provider.
  name: bunq User Payment Service Provider API
  slug: bunq-user-payment-service-provider-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The user-person API from bunq — 1 operation(s) for user-person.
  name: bunq User Person API
  slug: bunq-user-person-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The whitelist-sdd API from bunq — 4 operation(s) for whitelist-sdd.
  name: bunq Whitelist Sdd API
  slug: bunq-whitelist-sdd-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The whitelist-sdd-one-off API from bunq — 2 operation(s) for whitelist-sdd-one-off.
  name: bunq Whitelist Sdd One Off API
  slug: bunq-whitelist-sdd-one-off-api
- baseURL: https://api.bunq.com/v1
  baseurl_source: declared
  description: The whitelist-sdd-recurring API from bunq — 2 operation(s) for whitelist-sdd-recurring.
  name: bunq Whitelist Sdd Recurring API
  slug: bunq-whitelist-sdd-recurring-api
artifact_total: 378
asyncapis:
- description: ''
  name: Bunq Webhooks
  slug: bunq-webhooks
collections:
- collection_type: open
  name: bunq Public Attachment API
  slug: open-bunq-attachment-api
- collection_type: open
  name: bunq Public Attachment Card API
  slug: open-bunq-card-api
- collection_type: open
  name: bunq Public Attachment Customer Statement API
  slug: open-bunq-customer-statement-api
- collection_type: open
  name: bunq Public Attachment Handshake API
  slug: open-bunq-handshake-api
- collection_type: open
  name: bunq Public Attachment Monetary Account API
  slug: open-bunq-monetary-account-api
- collection_type: open
  name: bunq Public Attachment Notification Filter API
  slug: open-bunq-notification-filter-api
- collection_type: open
  name: bunq Public Attachment Payment API
  slug: open-bunq-payment-api
- collection_type: open
  name: bunq Public Attachment Request Inquiry API
  slug: open-bunq-request-inquiry-api
- collection_type: open
  name: bunq Public Attachment User API
  slug: open-bunq-user-api
- collection_type: open
  name: bunq Public API
  slug: open-bunq
common:
- group: operate
  href: https://artifacts.apis.io/bunq/lifecycle/bunq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bunq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bunq/lifecycle/bunq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bunq-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bunq/well-known/bunq-press-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bunq-press-security.txt
- group: design
  href: https://artifacts.apis.io/bunq/rules/bunq-rules.yml
  title: ''
  type: Spectral
  url: rules/bunq-rules.yml
- group: design
  href: https://artifacts.apis.io/bunq/json-ld/bunq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bunq-context.jsonld
- group: design
  href: https://artifacts.apis.io/bunq/vocabulary/bunq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bunq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bunq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bunq/asyncapi/bunq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bunq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bunq/data-model/bunq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bunq-data-model.yml
- group: design
  href: https://artifacts.apis.io/bunq/conventions/bunq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bunq-conventions.yml
- group: design
  href: https://artifacts.apis.io/bunq/conventions/bunq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bunq-conventions.yml
- group: design
  href: https://artifacts.apis.io/bunq/errors/bunq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bunq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bunq/conformance/bunq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunq-conformance.yml
- group: other
  href: https://artifacts.apis.io/bunq/overlays/bunq-device-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bunq-device-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bunq/llms/bunq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bunq-llms.txt
- group: auth
  href: https://artifacts.apis.io/bunq/well-known/bunq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bunq-security.txt
- group: auth
  href: https://artifacts.apis.io/bunq/well-known/bunq-mortgages-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bunq-mortgages-security.txt
- group: auth
  href: https://artifacts.apis.io/bunq/well-known/bunq-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bunq-help-security.txt
- group: auth
  href: https://artifacts.apis.io/bunq/well-known/bunq-careers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bunq-careers-security.txt
- group: agent
  href: https://artifacts.apis.io/bunq/well-known/bunq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bunq-well-known.yml
- group: other
  href: https://artifacts.apis.io/bunq/hosts/bunq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunq-hosts.yml
- group: build
  href: https://artifacts.apis.io/bunq/integrations/bunq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bunq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bunq/vendors/bunq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunq-vendors.yml
- group: build
  href: https://artifacts.apis.io/bunq/packages/bunq-packages.yml
  title: ''
  type: SDKs
  url: packages/bunq-packages.yml
- group: build
  href: https://artifacts.apis.io/bunq/packages/bunq-packages.yml
  title: ''
  type: Packages
  url: packages/bunq-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.bunq.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.bunq.com/discover/signup-in-5-minutes
- group: auth
  title: ''
  type: Security
  url: https://www.bunq.com/about/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bunq.com/documents/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.bunq.com/categories/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://doc.bunq.com/api-reference/cards
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.bunq.com/getting-started/readme
- group: other
  href: https://artifacts.apis.io/bunq/capabilities/bunq-capability-edges.yml
  title: bunq Business Capability Map
  type: CapabilityMap
  url: capabilities/bunq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bunq/agentic-access/bunq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bunq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bunq/authentication/bunq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bunq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bunq/security/bunq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bunq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bunq/security/bunq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunq-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bunq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bunq
- group: company
  title: ''
  type: Website
  url: https://www.bunq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.bunq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bunq.com/
- group: commercial
  href: https://artifacts.apis.io/bunq/plans/bunq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bunq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bunq/rate-limits/bunq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bunq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bunq/finops/bunq-finops.yml
  title: ''
  type: FinOps
  url: finops/bunq-finops.yml
- group: start
  title: ''
  type: Sandbox
  url: https://beta.doc.bunq.com/basics/sandbox
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bunq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bunq.com/en-us/documents/pricing-sheet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bunq.com/documents/terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://medium.com/bunq-developers-corner
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/bunq-developers-corner
- group: other
  href: https://artifacts.apis.io/bunq/eligibility/bunq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bunq-eligibility.yml
created: '2023-11-13'
description: bunq is a Dutch‑based neobank that provides personal and business banking services across the European Union. Through its public REST API (https://api.bunq.com/v1 and sandbox https://public-api.sandbox.bunq.com/v1) developers can programmatically read account information, initiate SEPA and internal payments, create and answer payment requests, manage debit and credit cards, export statements, upload attachments, and subscribe to event callbacks. The API employs a multi‑step handshake involving RSA key registration, device‑server and session‑server authentication, with requests signed via X‑Bunq‑Client‑Signature and authenticated using X‑Bunq‑Client‑Authentication tokens. bunq emphasizes security, transparency and a modern banking experience, positioning itself as a fully digital bank for individuals and enterprises.
finops:
- has_sources: true
  method: generated
  name: bunq Finops
  primary_unit: ''
  service_category: Banking / Fintech
  slug: bunq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bunq.png
json_schemas:
- name: AdditionalTransactionInformationCategoryListing
  property_count: 8
  slug: bunq-additional-transaction-information-category-listing
- name: AdditionalTransactionInformationCategoryUserDefinedCreate
  property_count: 1
  slug: bunq-additional-transaction-information-category-user-defined-create
- name: AdditionalTransactionInformationCategoryUserDefined
  property_count: 5
  slug: bunq-additional-transaction-information-category-user-defined
- name: AttachmentConversationContentListing
  property_count: 0
  slug: bunq-attachment-conversation-content-listing
- name: AttachmentMonetaryAccountContentListing
  property_count: 0
  slug: bunq-attachment-monetary-account-content-listing
- name: AttachmentMonetaryAccountCreate
  property_count: 1
  slug: bunq-attachment-monetary-account-create
- name: AttachmentMonetaryAccount
  property_count: 0
  slug: bunq-attachment-monetary-account
- name: AttachmentPublicContentListing
  property_count: 0
  slug: bunq-attachment-public-content-listing
- name: AttachmentPublicCreate
  property_count: 1
  slug: bunq-attachment-public-create
- name: AttachmentPublicRead
  property_count: 4
  slug: bunq-attachment-public-read
- name: AttachmentPublic
  property_count: 0
  slug: bunq-attachment-public
- name: AttachmentUserContentListing
  property_count: 0
  slug: bunq-attachment-user-content-listing
- name: AttachmentUserRead
  property_count: 4
  slug: bunq-attachment-user-read
- name: AvatarCreate
  property_count: 1
  slug: bunq-avatar-create
- name: AvatarRead
  property_count: 2
  slug: bunq-avatar-read
- name: Avatar
  property_count: 4
  slug: bunq-avatar
- name: BillingContractSubscriptionListing
  property_count: 10
  slug: bunq-billing-contract-subscription-listing
- name: BunqMeFundraiserProfileUserListing
  property_count: 10
  slug: bunq-bunq-me-fundraiser-profile-user-listing
- name: BunqMeFundraiserProfileUserRead
  property_count: 10
  slug: bunq-bunq-me-fundraiser-profile-user-read
- name: BunqMeFundraiserResultRead
  property_count: 5
  slug: bunq-bunq-me-fundraiser-result-read
- name: BunqMeTabCreate
  property_count: 1
  slug: bunq-bunq-me-tab-create
- name: BunqMeTabListing
  property_count: 12
  slug: bunq-bunq-me-tab-listing
- name: BunqMeTabRead
  property_count: 12
  slug: bunq-bunq-me-tab-read
- name: BunqMeTabResultResponseRead
  property_count: 1
  slug: bunq-bunq-me-tab-result-response-read
- name: BunqMeTab
  property_count: 3
  slug: bunq-bunq-me-tab
- name: BunqMeTabUpdate
  property_count: 1
  slug: bunq-bunq-me-tab-update
- name: CardBatchCreate
  property_count: 1
  slug: bunq-card-batch-create
- name: CardBatchReplaceCreate
  property_count: 1
  slug: bunq-card-batch-replace-create
- name: CardBatchReplace
  property_count: 1
  slug: bunq-card-batch-replace
- name: CardBatch
  property_count: 1
  slug: bunq-card-batch
- name: CardCreditCreate
  property_count: 1
  slug: bunq-card-credit-create
- name: CardCredit
  property_count: 10
  slug: bunq-card-credit
- name: CardDebitCreate
  property_count: 1
  slug: bunq-card-debit-create
- name: CardDebit
  property_count: 9
  slug: bunq-card-debit
- name: CardGeneratedCvc2Create
  property_count: 1
  slug: bunq-card-generated-cvc2-create
- name: CardGeneratedCvc2Listing
  property_count: 7
  slug: bunq-card-generated-cvc2-listing
- name: CardGeneratedCvc2Read
  property_count: 7
  slug: bunq-card-generated-cvc2-read
- name: CardGeneratedCvc2
  property_count: 1
  slug: bunq-card-generated-cvc2
- name: CardGeneratedCvc2Update
  property_count: 1
  slug: bunq-card-generated-cvc2-update
- name: CardListing
  property_count: 37
  slug: bunq-card-listing
- name: CardNameListing
  property_count: 1
  slug: bunq-card-name-listing
- name: CardRead
  property_count: 37
  slug: bunq-card-read
- name: Card
  property_count: 13
  slug: bunq-card
- name: CardUpdate
  property_count: 1
  slug: bunq-card-update
- name: CertificatePinnedCreate
  property_count: 1
  slug: bunq-certificate-pinned-create
- name: CertificatePinnedDelete
  property_count: 0
  slug: bunq-certificate-pinned-delete
- name: CertificatePinnedListing
  property_count: 2
  slug: bunq-certificate-pinned-listing
- name: CertificatePinnedRead
  property_count: 2
  slug: bunq-certificate-pinned-read
- name: CertificatePinned
  property_count: 1
  slug: bunq-certificate-pinned
- name: CompanyCreate
  property_count: 1
  slug: bunq-company-create
- name: CompanyListing
  property_count: 1
  slug: bunq-company-listing
- name: CompanyRead
  property_count: 1
  slug: bunq-company-read
- name: Company
  property_count: 12
  slug: bunq-company
- name: CompanyUpdate
  property_count: 1
  slug: bunq-company-update
- name: ConfirmationOfFundsCreate
  property_count: 1
  slug: bunq-confirmation-of-funds-create
- name: ConfirmationOfFunds
  property_count: 2
  slug: bunq-confirmation-of-funds
- name: CurrencyCloudBeneficiaryCreate
  property_count: 1
  slug: bunq-currency-cloud-beneficiary-create
- name: CurrencyCloudBeneficiaryListing
  property_count: 7
  slug: bunq-currency-cloud-beneficiary-listing
- name: CurrencyCloudBeneficiaryRead
  property_count: 7
  slug: bunq-currency-cloud-beneficiary-read
- name: CurrencyCloudBeneficiaryRequirementListing
  property_count: 3
  slug: bunq-currency-cloud-beneficiary-requirement-listing
- name: CurrencyCloudBeneficiary
  property_count: 6
  slug: bunq-currency-cloud-beneficiary
- name: CurrencyCloudPaymentQuoteCreate
  property_count: 1
  slug: bunq-currency-cloud-payment-quote-create
- name: CurrencyCloudPaymentQuote
  property_count: 1
  slug: bunq-currency-cloud-payment-quote
- name: CurrencyConversionListing
  property_count: 14
  slug: bunq-currency-conversion-listing
- name: CurrencyConversionQuoteCreate
  property_count: 1
  slug: bunq-currency-conversion-quote-create
- name: CurrencyConversionQuoteRead
  property_count: 8
  slug: bunq-currency-conversion-quote-read
- name: CurrencyConversionQuote
  property_count: 6
  slug: bunq-currency-conversion-quote
- name: CurrencyConversionQuoteUpdate
  property_count: 1
  slug: bunq-currency-conversion-quote-update
- name: CurrencyConversionRead
  property_count: 14
  slug: bunq-currency-conversion-read
- name: CustomerLimitListing
  property_count: 9
  slug: bunq-customer-limit-listing
- name: DeviceListing
  property_count: 1
  slug: bunq-device-listing
- name: DeviceRead
  property_count: 1
  slug: bunq-device-read
- name: DeviceServerCreate
  property_count: 1
  slug: bunq-device-server-create
- name: DeviceServerListing
  property_count: 6
  slug: bunq-device-server-listing
- name: DeviceServerRead
  property_count: 6
  slug: bunq-device-server-read
- name: DeviceServer
  property_count: 3
  slug: bunq-device-server
- name: DraftPaymentCreate
  property_count: 1
  slug: bunq-draft-payment-create
- name: DraftPaymentListing
  property_count: 10
  slug: bunq-draft-payment-listing
- name: DraftPaymentRead
  property_count: 10
  slug: bunq-draft-payment-read
- name: DraftPayment
  property_count: 5
  slug: bunq-draft-payment
- name: DraftPaymentUpdate
  property_count: 1
  slug: bunq-draft-payment-update
- name: EventListing
  property_count: 8
  slug: bunq-event-listing
- name: EventRead
  property_count: 8
  slug: bunq-event-read
- name: ExportAnnualOverviewContentListing
  property_count: 0
  slug: bunq-export-annual-overview-content-listing
- name: ExportAnnualOverviewCreate
  property_count: 1
  slug: bunq-export-annual-overview-create
- name: ExportAnnualOverviewDelete
  property_count: 0
  slug: bunq-export-annual-overview-delete
- name: ExportAnnualOverviewListing
  property_count: 5
  slug: bunq-export-annual-overview-listing
- name: ExportAnnualOverviewRead
  property_count: 5
  slug: bunq-export-annual-overview-read
- name: ExportAnnualOverview
  property_count: 1
  slug: bunq-export-annual-overview
- name: ExportRibContentListing
  property_count: 0
  slug: bunq-export-rib-content-listing
- name: ExportRibCreate
  property_count: 1
  slug: bunq-export-rib-create
- name: ExportRibDelete
  property_count: 0
  slug: bunq-export-rib-delete
- name: ExportRibListing
  property_count: 3
  slug: bunq-export-rib-listing
- name: ExportRibRead
  property_count: 3
  slug: bunq-export-rib-read
- name: ExportRib
  property_count: 0
  slug: bunq-export-rib
- name: ExportStatementCardCsvCreate
  property_count: 1
  slug: bunq-export-statement-card-csv-create
- name: ExportStatementCardCsvDelete
  property_count: 0
  slug: bunq-export-statement-card-csv-delete
- name: ExportStatementCardCsvListing
  property_count: 8
  slug: bunq-export-statement-card-csv-listing
- name: ExportStatementCardCsvRead
  property_count: 8
  slug: bunq-export-statement-card-csv-read
- name: ExportStatementCardCsv
  property_count: 3
  slug: bunq-export-statement-card-csv
- name: ExportStatementCardListing
  property_count: 8
  slug: bunq-export-statement-card-listing
- name: ExportStatementCardPdfCreate
  property_count: 1
  slug: bunq-export-statement-card-pdf-create
- name: ExportStatementCardPdfDelete
  property_count: 0
  slug: bunq-export-statement-card-pdf-delete
- name: ExportStatementCardPdfListing
  property_count: 7
  slug: bunq-export-statement-card-pdf-listing
- name: ExportStatementCardPdfRead
  property_count: 7
  slug: bunq-export-statement-card-pdf-read
- name: ExportStatementCardPdf
  property_count: 2
  slug: bunq-export-statement-card-pdf
- name: ExportStatementCardRead
  property_count: 8
  slug: bunq-export-statement-card-read
- name: ExportStatementCreate
  property_count: 1
  slug: bunq-export-statement-create
- name: ExportStatementDelete
  property_count: 0
  slug: bunq-export-statement-delete
- name: ExportStatementListing
  property_count: 10
  slug: bunq-export-statement-listing
- name: ExportStatementRead
  property_count: 10
  slug: bunq-export-statement-read
- name: ExportStatement
  property_count: 5
  slug: bunq-export-statement
- name: FeatureAnnouncementRead
  property_count: 4
  slug: bunq-feature-announcement-read
- name: HealthCheckListing
  property_count: 1
  slug: bunq-health-check-listing
- name: IdealMerchantTransactionCreate
  property_count: 1
  slug: bunq-ideal-merchant-transaction-create
- name: IdealMerchantTransactionListing
  property_count: 13
  slug: bunq-ideal-merchant-transaction-listing
- name: IdealMerchantTransactionRead
  property_count: 13
  slug: bunq-ideal-merchant-transaction-read
- name: IdealMerchantTransaction
  property_count: 13
  slug: bunq-ideal-merchant-transaction
- name: InsightEventListing
  property_count: 8
  slug: bunq-insight-event-listing
- name: InsightListing
  property_count: 6
  slug: bunq-insight-listing
- name: InsightPreferenceDateListing
  property_count: 1
  slug: bunq-insight-preference-date-listing
- name: InstallationCreate
  property_count: 3
  slug: bunq-installation-create
- name: InstallationListing
  property_count: 1
  slug: bunq-installation-listing
- name: InstallationRead
  property_count: 1
  slug: bunq-installation-read
- name: Installation
  property_count: 1
  slug: bunq-installation
- name: InvoiceByUserListing
  property_count: 16
  slug: bunq-invoice-by-user-listing
- name: InvoiceByUserRead
  property_count: 16
  slug: bunq-invoice-by-user-read
- name: InvoiceExportPdfCreate
  property_count: 1
  slug: bunq-invoice-export-pdf-create
- name: InvoiceExportPdfDelete
  property_count: 0
  slug: bunq-invoice-export-pdf-delete
- name: InvoiceExportPdfRead
  property_count: 4
  slug: bunq-invoice-export-pdf-read
- name: InvoiceExportPdf
  property_count: 0
  slug: bunq-invoice-export-pdf
- name: InvoiceExportPdfUpdate
  property_count: 1
  slug: bunq-invoice-export-pdf-update
- name: InvoiceListing
  property_count: 18
  slug: bunq-invoice-listing
- name: InvoiceRead
  property_count: 18
  slug: bunq-invoice-read
- name: MasterCardActionListing
  property_count: 48
  slug: bunq-master-card-action-listing
- name: MasterCardActionRead
  property_count: 48
  slug: bunq-master-card-action-read
- name: MasterCardIdentityCheckChallengeRequestUserRead
  property_count: 10
  slug: bunq-master-card-identity-check-challenge-request-user-read
- name: MasterCardIdentityCheckChallengeRequestUser
  property_count: 1
  slug: bunq-master-card-identity-check-challenge-request-user
- name: MasterCardIdentityCheckChallengeRequestUserUpdate
  property_count: 1
  slug: bunq-master-card-identity-check-challenge-request-user-update
- name: MasterCardPaymentListing
  property_count: 0
  slug: bunq-master-card-payment-listing
- name: MonetaryAccountBankCreate
  property_count: 1
  slug: bunq-monetary-account-bank-create
- name: MonetaryAccountBankListing
  property_count: 20
  slug: bunq-monetary-account-bank-listing
- name: MonetaryAccountBankRead
  property_count: 20
  slug: bunq-monetary-account-bank-read
- name: MonetaryAccountBank
  property_count: 22
  slug: bunq-monetary-account-bank
- name: MonetaryAccountBankUpdate
  property_count: 1
  slug: bunq-monetary-account-bank-update
- name: MonetaryAccountCardListing
  property_count: 14
  slug: bunq-monetary-account-card-listing
- name: MonetaryAccountCardRead
  property_count: 14
  slug: bunq-monetary-account-card-read
- name: MonetaryAccountCard
  property_count: 14
  slug: bunq-monetary-account-card
- name: MonetaryAccountCardUpdate
  property_count: 1
  slug: bunq-monetary-account-card-update
- name: MonetaryAccountExternalSavingsCreate
  property_count: 1
  slug: bunq-monetary-account-external-savings-create
- name: MonetaryAccountExternalSavingsListing
  property_count: 22
  slug: bunq-monetary-account-external-savings-listing
- name: MonetaryAccountExternalSavingsRead
  property_count: 22
  slug: bunq-monetary-account-external-savings-read
- name: MonetaryAccountExternalSavings
  property_count: 24
  slug: bunq-monetary-account-external-savings
- name: MonetaryAccountExternalSavingsUpdate
  property_count: 1
  slug: bunq-monetary-account-external-savings-update
- name: MonetaryAccountExternal
  property_count: 23
  slug: bunq-monetary-account-external
- name: MonetaryAccountJointCreate
  property_count: 1
  slug: bunq-monetary-account-joint-create
- name: MonetaryAccountJointListing
  property_count: 20
  slug: bunq-monetary-account-joint-listing
- name: MonetaryAccountJointRead
  property_count: 20
  slug: bunq-monetary-account-joint-read
- name: MonetaryAccountJoint
  property_count: 21
  slug: bunq-monetary-account-joint
- name: MonetaryAccountJointUpdate
  property_count: 1
  slug: bunq-monetary-account-joint-update
- name: MonetaryAccountListing
  property_count: 9
  slug: bunq-monetary-account-listing
- name: MonetaryAccountRead
  property_count: 9
  slug: bunq-monetary-account-read
- name: MonetaryAccountSavingsCreate
  property_count: 1
  slug: bunq-monetary-account-savings-create
- name: MonetaryAccountSavingsListing
  property_count: 22
  slug: bunq-monetary-account-savings-listing
- name: MonetaryAccountSavingsRead
  property_count: 22
  slug: bunq-monetary-account-savings-read
- name: MonetaryAccountSavings
  property_count: 23
  slug: bunq-monetary-account-savings
- name: MonetaryAccountSavingsUpdate
  property_count: 1
  slug: bunq-monetary-account-savings-update
- name: NoteAttachmentAdyenCardTransactionListing
  property_count: 6
  slug: bunq-note-attachment-adyen-card-transaction-listing
- name: NoteAttachmentAdyenCardTransactionRead
  property_count: 6
  slug: bunq-note-attachment-adyen-card-transaction-read
- name: NoteAttachmentBankSwitchServiceNetherlandsIncomingPaymentListing
  property_count: 6
  slug: bunq-note-attachment-bank-switch-service-netherlands-incoming-payment-listing
- name: NoteAttachmentBankSwitchServiceNetherlandsIncomingPaymentRead
  property_count: 6
  slug: bunq-note-attachment-bank-switch-service-netherlands-incoming-payment-read
- name: NoteAttachmentBunqMeFundraiserResultListing
  property_count: 6
  slug: bunq-note-attachment-bunq-me-fundraiser-result-listing
- name: NoteAttachmentBunqMeFundraiserResultRead
  property_count: 6
  slug: bunq-note-attachment-bunq-me-fundraiser-result-read
- name: NoteTextAdyenCardTransactionListing
  property_count: 5
  slug: bunq-note-text-adyen-card-transaction-listing
- name: NoteTextAdyenCardTransactionRead
  property_count: 5
  slug: bunq-note-text-adyen-card-transaction-read
- name: NoteTextBankSwitchServiceNetherlandsIncomingPaymentListing
  property_count: 5
  slug: bunq-note-text-bank-switch-service-netherlands-incoming-payment-listing
- name: NoteTextBankSwitchServiceNetherlandsIncomingPaymentRead
  property_count: 5
  slug: bunq-note-text-bank-switch-service-netherlands-incoming-payment-read
- name: NoteTextBunqMeFundraiserResultListing
  property_count: 5
  slug: bunq-note-text-bunq-me-fundraiser-result-listing
- name: NoteTextBunqMeFundraiserResultRead
  property_count: 5
  slug: bunq-note-text-bunq-me-fundraiser-result-read
- name: NotificationFilterEmailCreate
  property_count: 1
  slug: bunq-notification-filter-email-create
- name: NotificationFilterEmailListing
  property_count: 1
  slug: bunq-notification-filter-email-listing
- name: NotificationFilterEmail
  property_count: 1
  slug: bunq-notification-filter-email
- name: NotificationFilterFailureCreate
  property_count: 1
  slug: bunq-notification-filter-failure-create
- name: NotificationFilterFailureListing
  property_count: 6
  slug: bunq-notification-filter-failure-listing
- name: NotificationFilterFailure
  property_count: 1
  slug: bunq-notification-filter-failure
- name: NotificationFilterPushCreate
  property_count: 1
  slug: bunq-notification-filter-push-create
- name: NotificationFilterPushListing
  property_count: 1
  slug: bunq-notification-filter-push-listing
- name: NotificationFilterPush
  property_count: 1
  slug: bunq-notification-filter-push
- name: NotificationFilterUrlCreate
  property_count: 1
  slug: bunq-notification-filter-url-create
- name: NotificationFilterUrlListing
  property_count: 1
  slug: bunq-notification-filter-url-listing
- name: NotificationFilterUrlMonetaryAccountCreate
  property_count: 1
  slug: bunq-notification-filter-url-monetary-account-create
- name: NotificationFilterUrlMonetaryAccountListing
  property_count: 1
  slug: bunq-notification-filter-url-monetary-account-listing
- name: NotificationFilterUrlMonetaryAccount
  property_count: 1
  slug: bunq-notification-filter-url-monetary-account
- name: NotificationFilterUrl
  property_count: 1
  slug: bunq-notification-filter-url
- name: OauthCallbackUrlCreate
  property_count: 1
  slug: bunq-oauth-callback-url-create
- name: OauthCallbackUrlDelete
  property_count: 0
  slug: bunq-oauth-callback-url-delete
- name: OauthCallbackUrlListing
  property_count: 1
  slug: bunq-oauth-callback-url-listing
- name: OauthCallbackUrlRead
  property_count: 1
  slug: bunq-oauth-callback-url-read
- name: OauthCallbackUrl
  property_count: 1
  slug: bunq-oauth-callback-url
- name: OauthCallbackUrlUpdate
  property_count: 1
  slug: bunq-oauth-callback-url-update
- name: OauthClientCreate
  property_count: 1
  slug: bunq-oauth-client-create
- name: OauthClientListing
  property_count: 6
  slug: bunq-oauth-client-listing
- name: OauthClientRead
  property_count: 6
  slug: bunq-oauth-client-read
- name: OauthClient
  property_count: 1
  slug: bunq-oauth-client
- name: OauthClientUpdate
  property_count: 1
  slug: bunq-oauth-client-update
- name: PaymentAutoAllocateCreate
  property_count: 1
  slug: bunq-payment-auto-allocate-create
- name: PaymentAutoAllocateDefinitionListing
  property_count: 7
  slug: bunq-payment-auto-allocate-definition-listing
- name: PaymentAutoAllocateInstanceListing
  property_count: 9
  slug: bunq-payment-auto-allocate-instance-listing
- name: PaymentAutoAllocateInstanceRead
  property_count: 9
  slug: bunq-payment-auto-allocate-instance-read
- name: PaymentAutoAllocateListing
  property_count: 9
  slug: bunq-payment-auto-allocate-listing
- name: PaymentAutoAllocateRead
  property_count: 9
  slug: bunq-payment-auto-allocate-read
- name: PaymentAutoAllocate
  property_count: 3
  slug: bunq-payment-auto-allocate
- name: PaymentAutoAllocateUpdate
  property_count: 1
  slug: bunq-payment-auto-allocate-update
- name: PaymentAutoAllocateUserListing
  property_count: 1
  slug: bunq-payment-auto-allocate-user-listing
- name: PaymentBatchCreate
  property_count: 1
  slug: bunq-payment-batch-create
- name: PaymentBatchListing
  property_count: 1
  slug: bunq-payment-batch-listing
- name: PaymentBatchRead
  property_count: 1
  slug: bunq-payment-batch-read
- name: PaymentBatch
  property_count: 1
  slug: bunq-payment-batch
- name: PaymentBatchUpdate
  property_count: 1
  slug: bunq-payment-batch-update
- name: PaymentCreate
  property_count: 1
  slug: bunq-payment-create
- name: PaymentListing
  property_count: 28
  slug: bunq-payment-listing
- name: PaymentRead
  property_count: 28
  slug: bunq-payment-read
- name: Payment
  property_count: 29
  slug: bunq-payment
- name: PaymentServiceProviderCredentialRead
  property_count: 7
  slug: bunq-payment-service-provider-credential-read
- name: PermittedIpCreate
  property_count: 1
  slug: bunq-permitted-ip-create
- name: PermittedIpListing
  property_count: 2
  slug: bunq-permitted-ip-listing
- name: PermittedIpRead
  property_count: 2
  slug: bunq-permitted-ip-read
- name: PermittedIp
  property_count: 2
  slug: bunq-permitted-ip
- name: PermittedIpUpdate
  property_count: 1
  slug: bunq-permitted-ip-update
- name: RequestInquiryCreate
  property_count: 1
  slug: bunq-request-inquiry-create
- name: RequestInquiryListing
  property_count: 25
  slug: bunq-request-inquiry-listing
- name: RequestInquiryRead
  property_count: 25
  slug: bunq-request-inquiry-read
- name: RequestInquiry
  property_count: 30
  slug: bunq-request-inquiry
- name: RequestInquiryUpdate
  property_count: 23
  slug: bunq-request-inquiry-update
- name: UserCompanyNameListing
  property_count: 1
  slug: bunq-user-company-name-listing
- name: UserCredentialPasswordIpListing
  property_count: 7
  slug: bunq-user-credential-password-ip-listing
- name: UserCredentialPasswordIpRead
  property_count: 7
  slug: bunq-user-credential-password-ip-read
- name: UserLegalNameListing
  property_count: 1
  slug: bunq-user-legal-name-listing
- name: UserListing
  property_count: 4
  slug: bunq-user-listing
- name: UserRead
  property_count: 4
  slug: bunq-user-read
jsonld:
- class_count: 120
  name: Bunq Context
  property_count: 319
  slug: bunq-context
layout: provider
modified: '2026-07-12'
name: bunq
nav: Providers
network: true
overview: 'bunq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 113 APIs, including Attachment API, Card API, Customer Statement API, and 110 more. Tagged areas include Banking, Neobank, Payments, Account, and SEPA.


  The bunq catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  bunq''s developer surface includes support, signup flow, changelog, API reference, getting-started guide, authentication, documentation, and 45 more developer resources.'
plans:
- name: bunq Plans Pricing
  plan_count: 7
  slug: bunq-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: bunq Rate Limits
  slug: bunq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: bunq API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 5
  slug: bunq-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.31
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 113
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bunq/bunq-2026-06-20T173803.png
security:
- kind: authentication
  name: bunq Authentication
  slug: bunq-authentication
  summary_line: apiKey/signature · 3 schemes
- kind: domain-security
  name: bunq Domain Security
  slug: bunq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: bunq Vulnerability Disclosure
  slug: bunq-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: bunq-create-and-list-notification-filter-url
  slug: bunq-create-and-list-notification-filter-url
  url: https://artifacts.apis.io/bunq/skills/bunq-create-and-list-notification-filter-url.md
- name: bunq-create-monetary-account-bank
  slug: bunq-create-monetary-account-bank
  url: https://artifacts.apis.io/bunq/skills/bunq-create-monetary-account-bank.md
- name: bunq-create-payment-batch
  slug: bunq-create-payment-batch
  url: https://artifacts.apis.io/bunq/skills/bunq-create-payment-batch.md
- name: bunq-create-payment
  slug: bunq-create-payment
  url: https://artifacts.apis.io/bunq/skills/bunq-create-payment.md
- name: bunq-create-request-inquiry
  slug: bunq-create-request-inquiry
  url: https://artifacts.apis.io/bunq/skills/bunq-create-request-inquiry.md
slug: bunq
tags:
- Banking
- Neobank
- Payments
- Account
- SEPA
- Open Banking
- Fintech
- Europe
- Netherlands
website: https://www.bunq.com/
---
