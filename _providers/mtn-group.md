---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 213
  human_in_the_loop: 2
  name: MTN Group Agentic Access
  operation_count: 418
  slug: mtn-group-agentic-access
  summary_line: 418 operations · 213 acting · 2 human-in-the-loop
api_count: 111
apis:
- description: Enable remote collection of bills, fees or taxes from consumer and business MoMo wallets. Operations include RequestToPay, invoices, pre-approvals, delivery notification, account balance and account h
  name: MTN MoMo Collection API
  slug: momo-collection
- description: Disburse payments from a business MoMo wallet to consumers or other businesses — salary payments, benefits disbursement and supplier payouts — with deposit, refund, transfer and transaction-status ope
  name: MTN MoMo Disbursements API
  slug: momo-disbursement
- description: Transfer funds into MTN MoMo wallets from remittance originators, including cash transfer, transfer, account balance and account holder validation operations.
  name: MTN MoMo Remittance API
  slug: momo-remittance
- description: Provision sandbox API users and API keys for the MTN MoMo Open API test environment, the self-serve step that lets a developer obtain credentials before calling Collection, Disbursements or Remittance
  name: MTN MoMo Sandbox User Provisioning API
  slug: momo-sandbox-user-provisioning
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Accessible to Client APP (3PP) - ApiKeyAuth, to subscribe (MO/MT), unsubscribe and push/send message.
  name: MTN Group Accessible to 3PP API
  slug: mtn-group-accessible-to-3pp-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Used by USSDGW - using ApiKeyAuth, to send MO generated messages to 3PP through MADAPI.
  name: MTN Group Accessible to USSD Gateway API
  slug: mtn-group-accessible-to-ussd-gateway-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Activation API from MTN Group — 1 operation(s) for activation.
  name: MTN Group Activation API
  slug: mtn-group-activation-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Add User API from MTN Group — 1 operation(s) for add user.
  name: MTN Group Add User API
  slug: mtn-group-add-user-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Admin Suspend API from MTN Group — 1 operation(s) for admin suspend.
  name: MTN Group Admin Suspend API
  slug: mtn-group-admin-suspend-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The Adverts API from MTN Group — 3 operation(s) for adverts.
  name: MTN Group Adverts API
  slug: mtn-group-adverts-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Advice Reconcile API from MTN Group — 1 operation(s) for advice reconcile.
  name: MTN Group Advice Reconcile API
  slug: mtn-group-advice-reconcile-api
- baseURL: https://api.mtn.com/v1/agents
  baseurl_source: contract
  description: The agents API from MTN Group — 4 operation(s) for agents.
  name: MTN Group Agents API
  slug: mtn-group-agents-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4
  baseurl_source: contract
  description: The appliedCustomerBillingRate API from MTN Group — 2 operation(s) for appliedcustomerbillingrate.
  name: MTN Group Applied Customer Billing Rate API
  slug: mtn-group-appliedcustomerbillingrate-api
- baseURL: https://api.mtn.com/v1/bss-oauth
  baseurl_source: contract
  description: The auth API from MTN Group — 1 operation(s) for auth.
  name: MTN Group Auth API
  slug: mtn-group-auth-api
- baseURL: https://api.mtn.com/tmf-api/prepaybalancemanagement/v1
  baseurl_source: contract
  description: The Balance Buckets Methods API from MTN Group — 1 operation(s) for balance buckets methods.
  name: MTN Group Balance Buckets Methods API
  slug: mtn-group-balance-buckets-methods-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Balance Management API from MTN Group — 1 operation(s) for balance management.
  name: MTN Group Balance Management API
  slug: mtn-group-balance-management-api
- baseURL: https://api.mtn.com/tmf-api/prepaybalancemanagement/v1
  baseurl_source: contract
  description: The BalanceTransfer API from MTN Group — 1 operation(s) for balancetransfer.
  name: MTN Group Balance Transfer API
  slug: mtn-group-balancetransfer-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The banktech API from MTN Group — 1 operation(s) for banktech.
  name: MTN Group Banktech API
  slug: mtn-group-banktech-api
- baseURL: https://za.api.mtn.com
  baseurl_source: contract
  description: The Callmeback API from MTN Group — 1 operation(s) for callmeback.
  name: MTN Group Callmeback API
  slug: mtn-group-callmeback-api
- baseURL: https://za.api.mtn.com/v2
  baseurl_source: contract
  description: The callmeback with geographicLocation API from MTN Group — 1 operation(s) for callmeback with geographiclocation.
  name: MTN Group callmeback with geographicLocation API
  slug: mtn-group-callmeback-with-geographiclocation-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Cancel Customer PreApproval API from MTN Group — 1 operation(s) for cancel customer preapproval.
  name: MTN Group Cancel Customer PreApproval API
  slug: mtn-group-cancel-customer-preapproval-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The capabilityCheck API from MTN Group — 1 operation(s) for capabilitycheck.
  name: MTN Group Capability Check API
  slug: mtn-group-capabilitycheck-api
- baseURL: https://api.mtn.com/tmf-api/productcatalog/v1
  baseurl_source: contract
  description: The catalog API from MTN Group — 2 operation(s) for catalog.
  name: MTN Group Catalog API
  slug: mtn-group-catalog-api
- baseURL: https://api.mtn.com/tmf-api/productcatalog/v1
  baseurl_source: contract
  description: The category API from MTN Group — 1 operation(s) for category.
  name: MTN Group Category API
  slug: mtn-group-category-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: Channel VAS Controller
  name: MTN Group Channel Vas Controller API
  slug: mtn-group-channel-vas-controller-api
- baseURL: https://api.mtn.com/v1/messages
  baseurl_source: contract
  description: The Communication API from MTN Group — 4 operation(s) for communication.
  name: MTN Group Communication API
  slug: mtn-group-communication-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The communicationMessage API from MTN Group — 4 operation(s) for communicationmessage.
  name: MTN Group Communication Message API
  slug: mtn-group-communicationmessage-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Consent API from MTN Group — 2 operation(s) for consent.
  name: MTN Group Consent API
  slug: mtn-group-consent-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Consent Validation Implementation to confirm user consent
  name: MTN Group Consent Validation API
  slug: mtn-group-consent-validation-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Content Push API from MTN Group — 2 operation(s) for content push.
  name: MTN Group Content Push API
  slug: mtn-group-content-push-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Create Customer API from MTN Group — 1 operation(s) for create customer.
  name: MTN Group Create Customer API
  slug: mtn-group-create-customer-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Create Customer PreApproval API from MTN Group — 1 operation(s) for create customer preapproval.
  name: MTN Group Create Customer PreApproval API
  slug: mtn-group-create-customer-preapproval-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Customer Attribute API from MTN Group — 1 operation(s) for customer attribute.
  name: MTN Group Customer Attribute API
  slug: mtn-group-customer-attribute-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Customer Characteristics API from MTN Group — 1 operation(s) for customer characteristics.
  name: MTN Group Customer Characteristics API
  slug: mtn-group-customer-characteristics-api
- baseURL: https://api.mtn.com/v1/kycVerification
  baseurl_source: contract
  description: The Customer KYC API from MTN Group — 7 operation(s) for customer kyc.
  name: MTN Group Customer KYC API
  slug: mtn-group-customer-kyc-api
- baseURL: https://api.mtn.com/v1/mobile
  baseurl_source: contract
  description: The Customer Mobile Carrier Data API from MTN Group — 2 operation(s) for customer mobile carrier data.
  name: MTN Group Customer Mobile Carrier Data API
  slug: mtn-group-customer-mobile-carrier-data-api
- baseURL: https://za.api.mtn.com/customerPromotion/v1
  baseurl_source: contract
  description: The Customer Promotion API from MTN Group — 3 operation(s) for customer promotion.
  name: MTN Group Customer Promotion API
  slug: mtn-group-customer-promotion-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4
  baseurl_source: contract
  description: The customerBillOnDemand API from MTN Group — 2 operation(s) for customerbillondemand.
  name: MTN Group Customer Bill On Demand API
  slug: mtn-group-customerbillondemand-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The CustomerTransferService API from MTN Group — 3 operation(s) for customertransferservice.
  name: MTN Group Customer Transfer Service API
  slug: mtn-group-customertransferservice-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Deactivation API from MTN Group — 1 operation(s) for deactivation.
  name: MTN Group Deactivation API
  slug: mtn-group-deactivation-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Debit API from MTN Group — 1 operation(s) for debit.
  name: MTN Group Debit API
  slug: mtn-group-debit-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Device Information API from MTN Group — 1 operation(s) for device information.
  name: MTN Group Device Information API
  slug: mtn-group-device-information-api
- baseURL: https://api.mtn.com/v1/devices
  baseurl_source: contract
  description: The Device Swap API API from MTN Group — 2 operation(s) for device swap api.
  name: MTN Group Device Swap API
  slug: mtn-group-device-swap-api-api
- baseURL: https://mtn.com/tmf-api/document/v4
  baseurl_source: contract
  description: The document API from MTN Group — 2 operation(s) for document.
  name: MTN Group Document API
  slug: mtn-group-document-api
- baseURL: https://za.api.mtn.com/v1
  baseurl_source: contract
  description: The Employee Leaves API from MTN Group — 1 operation(s) for employee leaves.
  name: MTN Group Employee Leaves API
  slug: mtn-group-employee-leaves-api
- baseURL: https://serverRoot/tmf-api/event/v4
  baseurl_source: contract
  description: The event API from MTN Group — 2 operation(s) for event.
  name: MTN Group Event API
  slug: mtn-group-event-api
- baseURL: https://api.mtn.com/v1/eec
  baseurl_source: contract
  description: The GENEYSIS-EEC-TOKENS API from MTN Group — 1 operation(s) for geneysis-eec-tokens.
  name: MTN Group GENEYSIS EEC TOKENS API
  slug: mtn-group-geneysis-eec-tokens-api
- baseURL: https://api.mtn.com/v1/oauth
  baseurl_source: contract
  description: The Get access token API from MTN Group — 1 operation(s) for get access token.
  name: MTN Group Get access token API
  slug: mtn-group-get-access-token-api
- baseURL: https://serverRoot/tmf-api/event/v4
  baseurl_source: contract
  description: The hub API from MTN Group — 2 operation(s) for hub.
  name: MTN Group Hub API
  slug: mtn-group-hub-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The Incident ticket API from MTN Group — 1 operation(s) for incident ticket.
  name: MTN Group Incident ticket API
  slug: mtn-group-incident-ticket-api
- baseURL: https://api.mtn.com/party/v1
  baseurl_source: contract
  description: The individual API from MTN Group — 2 operation(s) for individual.
  name: MTN Group Individual API
  slug: mtn-group-individual-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Kyc API from MTN Group — 2 operation(s) for kyc.
  name: MTN Group Kyc API
  slug: mtn-group-kyc-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The license-aggregator-controller API from MTN Group — 2 operation(s) for license-aggregator-controller.
  name: MTN Group License Aggregator Controller API
  slug: mtn-group-license-aggregator-controller-api
- baseURL: https://api.mtn.com/v1/customerManagement
  baseurl_source: contract
  description: The Link Accounts API from MTN Group — 1 operation(s) for link accounts.
  name: MTN Group Link Accounts API
  slug: mtn-group-link-accounts-api
- baseURL: http://api.mtn.com/tmf-api/loyaltyManagement/v1
  baseurl_source: contract
  description: The Loyalty Balance API from MTN Group — 1 operation(s) for loyalty balance.
  name: MTN Group Loyalty Balance API
  slug: mtn-group-loyalty-balance-api
- baseURL: http://api.mtn.com/tmf-api/loyaltyManagement/v1
  baseurl_source: contract
  description: The Loyalty Burn API from MTN Group — 1 operation(s) for loyalty burn.
  name: MTN Group Loyalty Burn API
  slug: mtn-group-loyalty-burn-api
- baseURL: http://api.mtn.com/tmf-api/loyaltyManagement/v1
  baseurl_source: contract
  description: The Loyalty Member API from MTN Group — 2 operation(s) for loyalty member.
  name: MTN Group Loyalty Member API
  slug: mtn-group-loyalty-member-api
- baseURL: http://api.mtn.com/v1/loyaltyManagement
  baseurl_source: contract
  description: The Loyalty Program Product API from MTN Group — 2 operation(s) for loyalty program product.
  name: MTN Group Loyalty Program Product API
  slug: mtn-group-loyalty-program-product-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Member Summary API from MTN Group — 1 operation(s) for member summary.
  name: MTN Group Member Summary API
  slug: mtn-group-member-summary-api
- baseURL: https://api.mtn.com/v1/customerManagement
  baseurl_source: contract
  description: The MoMo API from MTN Group — 1 operation(s) for momo.
  name: MTN Group Mo Mo API
  slug: mtn-group-momo-api
- baseURL: http://api.mtn.com/v1
  baseurl_source: contract
  description: The monitor API from MTN Group — 2 operation(s) for monitor.
  name: MTN Group Monitor API
  slug: mtn-group-monitor-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The netflix-integration-controller API from MTN Group — 4 operation(s) for netflix-integration-controller.
  name: MTN Group Netflix Integration Controller API
  slug: mtn-group-netflix-integration-controller-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Send Notifications
  name: MTN Group Notifications API
  slug: mtn-group-notifications-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The NumberRecycleService API from MTN Group — 1 operation(s) for numberrecycleservice.
  name: MTN Group Number Recycle Service API
  slug: mtn-group-numberrecycleservice-api
- baseURL: https://api.mtn.com/party/v1
  baseurl_source: contract
  description: The organization API from MTN Group — 2 operation(s) for organization.
  name: MTN Group Organization API
  slug: mtn-group-organization-api
- baseURL: https://serverRoot/tmf-api/digitalIdentityManagement/v4
  baseurl_source: contract
  description: The Organizations API from MTN Group — 3 operation(s) for organizations.
  name: MTN Group Organizations API
  slug: mtn-group-organizations-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The OTP API from MTN Group — 2 operation(s) for otp.
  name: MTN Group OTP API
  slug: mtn-group-otp-api
- baseURL: https://api.mtn.com/digitalPartners/v1
  baseurl_source: contract
  description: The partners API from MTN Group — 2 operation(s) for partners.
  name: MTN Group Partners API
  slug: mtn-group-partners-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The partyAccount API from MTN Group — 1 operation(s) for partyaccount.
  name: MTN Group Party Account API
  slug: mtn-group-partyaccount-api
- baseURL: https://api.mtn.com/partyInteraction/v1
  baseurl_source: contract
  description: The partyInteraction API from MTN Group — 1 operation(s) for partyinteraction.
  name: MTN Group Party Interaction API
  slug: mtn-group-partyinteraction-api
- baseURL: https://za.api.mtn.com/v1/riskManagement
  baseurl_source: contract
  description: The partyRoleRiskAssessment API from MTN Group — 8 operation(s) for partyroleriskassessment.
  name: MTN Group Party Role Risk Assessment API
  slug: mtn-group-partyroleriskassessment-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Payment API from MTN Group — 13 operation(s) for payment.
  name: MTN Group Payment API
  slug: mtn-group-payment-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The payment methods API from MTN Group — 2 operation(s) for payment methods.
  name: MTN Group payment methods API
  slug: mtn-group-payment-methods-api
- baseURL: https://api.mtn.com/customerPinManagement/v2
  baseurl_source: contract
  description: The PIN API from MTN Group — 2 operation(s) for pin.
  name: MTN Group PIN API
  slug: mtn-group-pin-api
- baseURL: https://za.api.mtn.com/insurance
  baseurl_source: contract
  description: The Policy API from MTN Group — 1 operation(s) for policy.
  name: MTN Group Policy API
  slug: mtn-group-policy-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Premiums API from MTN Group — 1 operation(s) for premiums.
  name: MTN Group Premiums API
  slug: mtn-group-premiums-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Process Operations API from MTN Group — 6 operation(s) for process operations.
  name: MTN Group Process Operations API
  slug: mtn-group-process-operations-api
- baseURL: https://serverRoot/tmf-api/productInventory/v4
  baseurl_source: contract
  description: The product API from MTN Group — 2 operation(s) for product.
  name: MTN Group Product API
  slug: mtn-group-product-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Productivity Report API from MTN Group — 1 operation(s) for productivity report.
  name: MTN Group Productivity Report API
  slug: mtn-group-productivity-report-api
- baseURL: https://api.mtn.com/v1/g2m
  baseurl_source: contract
  description: The productOffering API from MTN Group — 1 operation(s) for productoffering.
  name: MTN Group Product Offering API
  slug: mtn-group-productoffering-api
- baseURL: https://api.mtn.com/tmf-api/productordering/v1
  baseurl_source: contract
  description: The productOrder API from MTN Group — 2 operation(s) for productorder.
  name: MTN Group Product Order API
  slug: mtn-group-productorder-api
- baseURL: https://api.mtn.com/v3
  baseurl_source: contract
  description: The products API from MTN Group — 13 operation(s) for products.
  name: MTN Group Products API
  slug: mtn-group-products-api
- baseURL: https://api.mtn.com/v1/datashare
  baseurl_source: contract
  description: The Provider API from MTN Group — 3 operation(s) for provider.
  name: MTN Group Provider API
  slug: mtn-group-provider-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Purchase API from MTN Group — 1 operation(s) for purchase.
  name: MTN Group Purchase API
  slug: mtn-group-purchase-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Query By Data API from MTN Group — 1 operation(s) for query by data.
  name: MTN Group Query By Data API
  slug: mtn-group-query-by-data-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Query By Transaction ID API from MTN Group — 1 operation(s) for query by transaction id.
  name: MTN Group Query By Transaction ID API
  slug: mtn-group-query-by-transaction-id-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Query logback by targetURL and country code API from MTN Group — 1 operation(s) for query logback by targeturl and country code.
  name: MTN Group Query logback by targetURL and country code API
  slug: mtn-group-query-logback-by-targeturl-and-country-code-api
- baseURL: https://za.api.mtn.com/insurance
  baseurl_source: contract
  description: The Quotation API from MTN Group — 1 operation(s) for quotation.
  name: MTN Group Quotation API
  slug: mtn-group-quotation-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Receiving SMS API from MTN Group — 1 operation(s) for receiving sms.
  name: MTN Group Receiving SMS API
  slug: mtn-group-receiving-sms-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Reference Data Operations API from MTN Group — 3 operation(s) for reference data operations.
  name: MTN Group Reference Data Operations API
  slug: mtn-group-reference-data-operations-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Refund API from MTN Group — 1 operation(s) for refund.
  name: MTN Group Refund API
  slug: mtn-group-refund-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Reporting API from MTN Group — 1 operation(s) for reporting.
  name: MTN Group Reporting API
  slug: mtn-group-reporting-api
- baseURL: https://serverRoot/tmf-api/resourceInventoryManagement/v4
  baseurl_source: contract
  description: The resource API from MTN Group — 2 operation(s) for resource.
  name: MTN Group Resource API
  slug: mtn-group-resource-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The ResourceFunction API from MTN Group — 1 operation(s) for resourcefunction.
  name: MTN Group Resource Function API
  slug: mtn-group-resourcefunction-api
- baseURL: https://api.mtn.com/tmf-api/resourceOrderingManagement/v4
  baseurl_source: contract
  description: The resourceOrder API from MTN Group — 2 operation(s) for resourceorder.
  name: MTN Group Resource Order API
  slug: mtn-group-resourceorder-api
- baseURL: https://za.api.mtn.com/sales/v1
  baseurl_source: contract
  description: The salesLead API from MTN Group — 1 operation(s) for saleslead.
  name: MTN Group Sales Lead API
  slug: mtn-group-saleslead-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Sending SMS API from MTN Group — 4 operation(s) for sending sms.
  name: MTN Group Sending SMS API
  slug: mtn-group-sending-sms-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The service-activation-controller API from MTN Group — 1 operation(s) for service-activation-controller.
  name: MTN Group Service Activation Controller API
  slug: mtn-group-service-activation-controller-api
- baseURL: http://api.mtn.com/v1
  baseurl_source: contract
  description: The service API from MTN Group — 2 operation(s) for service.
  name: MTN Group Service API
  slug: mtn-group-service-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The siebel API from MTN Group — 3 operation(s) for siebel.
  name: MTN Group Siebel API
  slug: mtn-group-siebel-api
- baseURL: https://api.mtn.com/v1/simVerification
  baseurl_source: contract
  description: The Sim Activation API from MTN Group — 2 operation(s) for sim activation.
  name: MTN Group Sim Activation API
  slug: mtn-group-sim-activation-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The SIM & MSISDN Availability APIs API from MTN Group — 3 operation(s) for sim & msisdn availability apis.
  name: MTN Group SIM & MSISDN Availability APIs API
  slug: mtn-group-sim-msisdn-availability-apis-api
- baseURL: https://api.mtn.com/v1/simVerification
  baseurl_source: contract
  description: The Sim Recycle API from MTN Group — 1 operation(s) for sim recycle.
  name: MTN Group Sim Recycle API
  slug: mtn-group-sim-recycle-api
- baseURL: https://api.mtn.com/v1/mobile/phoneNumbers
  baseurl_source: contract
  description: The SIM Swap API API from MTN Group — 1 operation(s) for sim swap api.
  name: MTN Group SIM Swap API
  slug: mtn-group-sim-swap-api-api
- baseURL: https://api.mtn.com/v1/simVerification
  baseurl_source: contract
  description: The Sim Swap API from MTN Group — 2 operation(s) for sim swap.
  name: MTN Group Sim Swap API
  slug: mtn-group-sim-swap-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The SimManagementService API from MTN Group — 11 operation(s) for simmanagementservice.
  name: MTN Group Sim Management Service API
  slug: mtn-group-simmanagementservice-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The Submit Withdrawal Request API from MTN Group — 1 operation(s) for submit withdrawal request.
  name: MTN Group Submit Withdrawal Request API
  slug: mtn-group-submit-withdrawal-request-api
- baseURL: https://za.api.mtn.com/subscriberdetails
  baseurl_source: contract
  description: Subscriber Attributes Controller
  name: MTN Group Subscriber Attributes Controller API
  slug: mtn-group-subscriber-attributes-controller-api
- baseURL: https://za.api.mtn.com/customermanagement
  baseurl_source: contract
  description: The Subscriber Type API from MTN Group — 1 operation(s) for subscriber type.
  name: MTN Group Subscriber Type API
  slug: mtn-group-subscriber-type-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The subscriberinfo API from MTN Group — 2 operation(s) for subscriberinfo.
  name: MTN Group Subscriberinfo API
  slug: mtn-group-subscriberinfo-api
- baseURL: https://api.mtn.com/v3/sms
  baseurl_source: contract
  description: The Subscribing for Mobile Originating and Delivery Receipts API from MTN Group — 2 operation(s) for subscribing for mobile originating and delivery receipts.
  name: MTN Group Subscribing for Mobile Originating and Delivery Receipts API
  slug: mtn-group-subscribing-for-mobile-originating-and-delivery-receipts-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Taxation API from MTN Group — 1 operation(s) for taxation.
  name: MTN Group Taxation API
  slug: mtn-group-taxation-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The TMF632 Party Management API from MTN Group — 5 operation(s) for tmf632 party management.
  name: MTN Group TMF632 Party Management API
  slug: mtn-group-tmf632-party-management-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The TMF676 Payment Management Aggregator API from MTN Group — 2 operation(s) for tmf676 payment management aggregator.
  name: MTN Group TMF676 Payment Management Aggregator API
  slug: mtn-group-tmf676-payment-management-aggregator-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The TMF908 IoT Device Management API from MTN Group — 3 operation(s) for tmf908 iot device management.
  name: MTN Group TMF908 IoT Device Management API
  slug: mtn-group-tmf908-iot-device-management-api
- baseURL: https://serverRoot/tmf-api/event/v4
  baseurl_source: contract
  description: The topic API from MTN Group — 2 operation(s) for topic.
  name: MTN Group Topic API
  slug: mtn-group-topic-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The Track ticket API from MTN Group — 2 operation(s) for track ticket.
  name: MTN Group Track ticket API
  slug: mtn-group-track-ticket-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The trouble-ticket-aggregator-controller API from MTN Group — 5 operation(s) for trouble-ticket-aggregator-controller.
  name: MTN Group Trouble Ticket Aggregator Controller API
  slug: mtn-group-trouble-ticket-aggregator-controller-api
- baseURL: https://za.api.mtn.com/v1
  baseurl_source: contract
  description: The Unified Balance Enquiry API from MTN Group — 1 operation(s) for unified balance enquiry.
  name: MTN Group Unified Balance Enquiry API
  slug: mtn-group-unified-balance-enquiry-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The urlCreate API from MTN Group — 1 operation(s) for urlcreate.
  name: MTN Group URL Create API
  slug: mtn-group-urlcreate-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Usage Limit Adjust API from MTN Group — 1 operation(s) for usage limit adjust.
  name: MTN Group Usage Limit Adjust API
  slug: mtn-group-usage-limit-adjust-api
- baseURL: https://api.mtn.com/usageConsumption/v1
  baseurl_source: contract
  description: The usageConsumptionReport API from MTN Group — 2 operation(s) for usageconsumptionreport.
  name: MTN Group Usage Consumption Report API
  slug: mtn-group-usageconsumptionreport-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The UsageManagement API from MTN Group — 12 operation(s) for usagemanagement.
  name: MTN Group Usage Management API
  slug: mtn-group-usagemanagement-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The UsageManagementsSSd API from MTN Group — 3 operation(s) for usagemanagementsssd.
  name: MTN Group Usage Managements S Sd API
  slug: mtn-group-usagemanagementsssd-api
- baseURL: https://serverRoot/tmf-api/digitalIdentityManagement/v4
  baseurl_source: contract
  description: The Users API from MTN Group — 3 operation(s) for users.
  name: MTN Group Users API
  slug: mtn-group-users-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Validate an Individual's Account Status API from MTN Group — 1 operation(s) for validate an individual's account status.
  name: MTN Group Validate an Individual's Account Status API
  slug: mtn-group-validate-an-individual-s-account-status-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Validate Customer API from MTN Group — 1 operation(s) for validate customer.
  name: MTN Group Validate Customer API
  slug: mtn-group-validate-customer-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Validate using QnA API from MTN Group — 2 operation(s) for validate using qna.
  name: MTN Group Validate using QnA API
  slug: mtn-group-validate-using-qna-api
- baseURL: https://za.api.mtn.com/VasServices
  baseurl_source: contract
  description: The VAS Services API from MTN Group — 5 operation(s) for vas services.
  name: MTN Group VAS Services API
  slug: mtn-group-vas-services-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Verify a Partner's FInancial Resources API from MTN Group — 1 operation(s) for verify a partner's financial resources.
  name: MTN Group Verify a Partner's FInancial Resources API
  slug: mtn-group-verify-a-partner-s-financial-resources-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: declared
  description: The Callback API from MTN Group, for callback.
  name: MTN Group Callback API
  slug: mtn-group-callback-api
- baseURL: https://api.mtn.com/tmf-api/productcatalog/v1
  baseurl_source: declared
  description: The Channel Service API from MTN Group, for channel service.
  name: MTN Group Channel Service API
  slug: mtn-group-channel-service-api
- baseURL: https://api.mtn.com/v1/datagifting
  baseurl_source: declared
  description: The Customer API from MTN Group, for customer.
  name: MTN Group Customer API
  slug: mtn-group-customer-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4/
  baseurl_source: declared
  description: The Customer Bill API from MTN Group, for customer bill.
  name: MTN Group Customer Bill API
  slug: mtn-group-customer-bill-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: declared
  description: The Customers API from MTN Group, for customers.
  name: MTN Group Customers API
  slug: mtn-group-customers-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4/
  baseurl_source: declared
  description: The events subscription API from MTN Group, for events subscription.
  name: MTN Group events subscription API
  slug: mtn-group-events-subscription-api
- baseURL: https://api.mtn.com/tmf-api/financialProfile/v1
  baseurl_source: declared
  description: The Financial Account API from MTN Group, for financial account.
  name: MTN Group Financial Account API
  slug: mtn-group-financial-account-api
- baseURL: https://za.api.mtn.com/v1/riskManagement
  baseurl_source: declared
  description: The Fraud Management API from MTN Group, for fraud management.
  name: MTN Group Fraud Management API
  slug: mtn-group-fraud-management-api
- baseURL: https://api.mtn.com/mtn-id
  baseurl_source: declared
  description: The Get Info API from MTN Group, for get info.
  name: MTN Group Get Info API
  slug: mtn-group-get-info-api
- baseURL: https://serverRoot/tmf-api/event/v4/
  baseurl_source: declared
  description: The notification listeners (client side) API from MTN Group, for notification listeners (client side).
  name: MTN Group notification listeners (client side) API
  slug: mtn-group-notification-listeners-client-side-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: declared
  description: The Order Fulfillment API from MTN Group, for order fulfillment.
  name: MTN Group Order Fulfillment API
  slug: mtn-group-order-fulfillment-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: declared
  description: The Registration API from MTN Group, for registration.
  name: MTN Group Registration API
  slug: mtn-group-registration-api
- baseURL: https://serverRoot/tmf-api/serviceOrdering/v4
  baseurl_source: declared
  description: The Service Order API from MTN Group, for service order.
  name: MTN Group Service Order API
  slug: mtn-group-service-order-api
- baseURL: https://api.mtn.com/tmf-api/shoppingCart/v1/
  baseurl_source: declared
  description: The Shopping Cart API from MTN Group, for shopping cart.
  name: MTN Group Shopping Cart API
  slug: mtn-group-shopping-cart-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: declared
  description: The Status API from MTN Group, for status.
  name: MTN Group Status API
  slug: mtn-group-status-api
artifact_total: 549
asyncapis:
- description: ''
  name: Mtn Group Webhooks
  slug: mtn-group-webhooks
collections:
- collection_type: open
  name: Account Decisioning API
  slug: open-mtn-group-account-decisioning
- collection_type: open
  name: TMF666 Account Management API
  slug: open-mtn-group-account-management-coe
- collection_type: open
  name: Mobile Advertisement
  slug: open-mtn-group-advertising-v2
- collection_type: open
  name: MTN Agent Profile API
  slug: open-mtn-group-agent-profile
- collection_type: open
  name: Consent Validation API
  slug: open-mtn-group-ayo-preapproval
- collection_type: open
  name: MTN Accountholders API
  slug: open-mtn-group-ayoaccountholderinfo
- collection_type: open
  name: Balance Management V1
  slug: open-mtn-group-balance-management-v1
- collection_type: open
  name: Authentication APIs
  slug: open-mtn-group-bss-tt-oauth-v1
- collection_type: open
  name: Callmeback V1
  slug: open-mtn-group-callmeback-v1
- collection_type: open
  name: Callmeback V2
  slug: open-mtn-group-callmeback-v2
- collection_type: open
  name: Communication Management API
  slug: open-mtn-group-communication-management-v1
- collection_type: open
  name: Content Push API
  slug: open-mtn-group-content-push
- collection_type: open
  name: MTN Customer Account Management API
  slug: open-mtn-group-customer-account-management-v1
- collection_type: open
  name: Customer Billing Token API
  slug: open-mtn-group-customer-billing-token-v1
- collection_type: open
  name: Customer Transfer
  slug: open-mtn-group-customer-data-transfer-ng-prod
- collection_type: open
  name: Customer Delivery Booking API
  slug: open-mtn-group-customer-delivery-booking
- collection_type: open
  name: Customer Identification API
  slug: open-mtn-group-customer-identification-v1
- collection_type: open
  name: MTN Customer KYC Verification API
  slug: open-mtn-group-customer-kyc-verification
- collection_type: open
  name: Customer Loyalty Management API
  slug: open-mtn-group-customer-loyalty-management
- collection_type: open
  name: Customer Management - COE
  slug: open-mtn-group-customer-management-coe-za-preprod
- collection_type: open
  name: MTN Customer Management API
  slug: open-mtn-group-customer-management
- collection_type: open
  name: Customer PIN Management API
  slug: open-mtn-group-customer-pin-management-v2
- collection_type: open
  name: Customer Promotion Placeholder
  slug: open-mtn-group-customer-promotion
- collection_type: open
  name: Device Swap API
  slug: open-mtn-group-device-swap-v1
- collection_type: open
  name: Digital Partners Management API
  slug: open-mtn-group-digital-partner-management
- collection_type: open
  name: Document
  slug: open-mtn-group-document-managment
- collection_type: open
  name: GENEYSIS - EEC TOKENS MANAGEMENT API-mtn
  slug: open-mtn-group-eec-token-management
- collection_type: open
  name: MTN G2M Product Offering API
  slug: open-mtn-group-g2m
- collection_type: open
  name: Leave Balance
  slug: open-mtn-group-hcm-v1
- collection_type: open
  name: Insurance API
  slug: open-mtn-group-insurance
- collection_type: open
  name: IoT Device Management
  slug: open-mtn-group-iot-device-management
- collection_type: open
  name: ServiceNow - Remedy Incident synchronisation
  slug: open-mtn-group-job-card-management
- collection_type: open
  name: Customer Kyc Consent
  slug: open-mtn-group-kyc-consent
- collection_type: open
  name: MTN Customer Loan API
  slug: open-mtn-group-loans-v2
- collection_type: open
  name: Logback Failure Service
  slug: open-mtn-group-logback-v1
- collection_type: open
  name: Medallia SMS Experience API
  slug: open-mtn-group-medallia-sms-v2
- collection_type: open
  name: MTN Merchant Provisioning API
  slug: open-mtn-group-merchant-provisioning-v1
- collection_type: open
  name: Mobile Customer Information API
  slug: open-mtn-group-mobile-customer-information
- collection_type: open
  name: MoMo Verification API
  slug: open-mtn-group-momo-verification
- collection_type: open
  name: Mobile Advertisement API
  slug: open-mtn-group-mtn-advertising-api-v1
- collection_type: open
  name: Customer Bill Management API
  slug: open-mtn-group-mtn-customer-bill-management
- collection_type: open
  name: Customer Transfer
  slug: open-mtn-group-mtn-customer-datatransfer
- collection_type: open
  name: Api Documentation
  slug: open-mtn-group-mtn-customer-loans-api-v1
- collection_type: open
  name: MTN Customer Plans API
  slug: open-mtn-group-mtn-customer-plans-api-v2
- collection_type: open
  name: MTN Customer Score API
  slug: open-mtn-group-mtn-customer-score
- collection_type: open
  name: Customer Data Share API
  slug: open-mtn-group-mtn-nigeria-customer-datashare
- collection_type: open
  name: Customer Data Gifting API
  slug: open-mtn-group-mtn-nigeria-data-gifting-v1
- collection_type: open
  name: Party Management API
  slug: open-mtn-group-mtn-party-management
- collection_type: open
  name: MTN Product API
  slug: open-mtn-group-mtn-product-offering-api-v2
- collection_type: open
  name: MTN Product API
  slug: open-mtn-group-mtn-product-offering-api-v3
- collection_type: open
  name: MTN Messaging API
  slug: open-mtn-group-mtn-sms-api-v1
- collection_type: open
  name: MTNID-getInfo
  slug: open-mtn-group-mtnid-getinfo
- collection_type: open
  name: Notifications API
  slug: open-mtn-group-notification-production
- collection_type: open
  name: Notifications API
  slug: open-mtn-group-notification-v2
- collection_type: open
  name: MTN MADAPI OAuth2
  slug: open-mtn-group-oauth-v1
- collection_type: open
  name: Order Fulfillment API
  slug: open-mtn-group-order-fulfillment
- collection_type: open
  name: Payment Methods Management
  slug: open-mtn-group-payment-methods-management-sa
- collection_type: open
  name: Payments v1
  slug: open-mtn-group-payments-v1
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-product-catalog-coe
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-product-catalog-management-v1
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-product-catalogue-management
- collection_type: open
  name: Product Ordering
  slug: open-mtn-group-product-ordering-coe
- collection_type: open
  name: Api Documentation Unified Balance
  slug: open-mtn-group-provisioning
- collection_type: open
  name: Madapi-MTN-RCS API
  slug: open-mtn-group-rcs-capability
- collection_type: open
  name: Communication Management
  slug: open-mtn-group-rcs-communication
- collection_type: open
  name: Resource Configuration API
  slug: open-mtn-group-resource-config-v1
- collection_type: open
  name: TMF685 - Resource Pool Management - BSS
  slug: open-mtn-group-resource-pool-management
- collection_type: open
  name: MTN Customer Risk Management API
  slug: open-mtn-group-risk-management
- collection_type: open
  name: Party Management API
  slug: open-mtn-group-rwanda-party-management
- collection_type: open
  name: API Sales
  slug: open-mtn-group-sales-management
- collection_type: open
  name: API Service Activation and Configuration
  slug: open-mtn-group-service-activation-and-configuration
- collection_type: open
  name: API ServiceOrdering
  slug: open-mtn-group-service-ordering
- collection_type: open
  name: MTN Siebel API
  slug: open-mtn-group-siebel
- collection_type: open
  name: Sim Management
  slug: open-mtn-group-sim-management-staging
- collection_type: open
  name: SIM Swap Verification API
  slug: open-mtn-group-sim-swap-verification-v1
- collection_type: open
  name: MTN Customer SIM Verification API
  slug: open-mtn-group-simverification
- collection_type: open
  name: Short Message Service (SMS) API
  slug: open-mtn-group-sms-v3-api
- collection_type: open
  name: Api Documentation
  slug: open-mtn-group-subscriber-details
- collection_type: open
  name: Subscriber Management API
  slug: open-mtn-group-subscriber-management
- collection_type: open
  name: Api Documentation
  slug: open-mtn-group-subscriber-type
- collection_type: open
  name: Taxation
  slug: open-mtn-group-taxation-v1
- collection_type: open
  name: ServiceNow - Remedy Incident synchronisation
  slug: open-mtn-group-ticket
- collection_type: open
  name: Digital Identity Management
  slug: open-mtn-group-tmf-720-digital-identity-management
- collection_type: open
  name: API CustomerBill
  slug: open-mtn-group-tmf-customer-bill-management
- collection_type: open
  name: Document Management
  slug: open-mtn-group-tmf-document-management-tmf667
- collection_type: open
  name: LoyaltySwagger
  slug: open-mtn-group-tmf-loyalty-management-tmf658
- collection_type: open
  name: Party Interaction
  slug: open-mtn-group-tmf-party-interaction-tmf683
- collection_type: open
  name: MTN TMF632 Party Management Aggregator Service
  slug: open-mtn-group-tmf-party-management
- collection_type: open
  name: TMF676 Payment Management
  slug: open-mtn-group-tmf-payment-management-tmf676
- collection_type: open
  name: Prepay Balance Management
  slug: open-mtn-group-tmf-prepay-balance-management-tmf654
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-tmf-product-catalog-tmf620
- collection_type: open
  name: Product Ordering
  slug: open-mtn-group-tmf-product-ordering-tmf622
- collection_type: open
  name: Resource Ordering Management
  slug: open-mtn-group-tmf-resource-ordering-tmf652
- collection_type: open
  name: API Resource Inventory Management
  slug: open-mtn-group-tmf-resourceinventorymanagement-tmf639
- collection_type: open
  name: service-activation-aggregator
  slug: open-mtn-group-tmf-service-activation-tmf678
- collection_type: open
  name: TMF621 Trouble Ticket Management  Aggregator
  slug: open-mtn-group-tmf-trouble-ticket-tmf621
- collection_type: open
  name: Usage Consumption API
  slug: open-mtn-group-tmf-usage-consumption-tmf677
- collection_type: open
  name: MTN Usage Management
  slug: open-mtn-group-tmf-usage-management-tmf635
- collection_type: open
  name: TMF629- Customer Management
  slug: open-mtn-group-tmf629-customer-management
- collection_type: open
  name: MTN Shopping Cart Management API
  slug: open-mtn-group-tmf633-shopping-cart-management
- collection_type: open
  name: Communication Management API TMF-681
  slug: open-mtn-group-tmf681-communication-management
- collection_type: open
  name: Event Streaming API
  slug: open-mtn-group-tmf688-event-management
- collection_type: open
  name: Api Documentation Unified Balance
  slug: open-mtn-group-unified-balance-v1
- collection_type: open
  name: Usage Consumption API
  slug: open-mtn-group-usage-consumption
- collection_type: open
  name: MTN Usage Management
  slug: open-mtn-group-usage-management
- collection_type: open
  name: MTN Messaging USSD API
  slug: open-mtn-group-ussd
- collection_type: open
  name: Mobile Money Withdrawals v1
  slug: open-mtn-group-withdrawals-v1
common:
- group: design
  href: https://artifacts.apis.io/mtn-group/rules/mtn-group-rules.yml
  title: ''
  type: Spectral
  url: rules/mtn-group-rules.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/json-ld/mtn-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mtn-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/mtn-group/vocabulary/mtn-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mtn-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/errors/mtn-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mtn-group-problem-types.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/hosts/mtn-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mtn-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/vendors/mtn-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mtn-group-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.mtn.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.mtn.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.mtn.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.mtn.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mtn.com/feed/
- group: other
  href: https://artifacts.apis.io/mtn-group/capabilities/mtn-group-capability-edges.yml
  title: MTN Group Business Capability Map
  type: CapabilityMap
  url: capabilities/mtn-group-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-account-decisioning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-account-decisioning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-customer-bill-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-customer-bill-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-loans-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-loans-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-subscriber-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-subscriber-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-subscriber-type-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-subscriber-type-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-provisioning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-provisioning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-unified-balance-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-unified-balance-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-resourceinventorymanagement-tmf639-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-resourceinventorymanagement-tmf639-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sales-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sales-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-service-activation-and-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-service-activation-and-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-service-ordering-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-service-ordering-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-bss-tt-oauth-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-bss-tt-oauth-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-balance-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-balance-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-callmeback-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-callmeback-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-callmeback-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-callmeback-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-rcs-communication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-rcs-communication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-communication-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-communication-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf681-communication-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf681-communication-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ayo-preapproval-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ayo-preapproval-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-content-push-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-content-push-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-bill-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-bill-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-billing-token-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-billing-token-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-nigeria-data-gifting-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-nigeria-data-gifting-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-nigeria-customer-datashare-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-nigeria-customer-datashare-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-delivery-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-delivery-booking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-identification-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-identification-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-kyc-consent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-kyc-consent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-loyalty-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-loyalty-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-management-coe-za-preprod-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-management-coe-za-preprod-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-pin-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-pin-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-promotion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-promotion-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-survey-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-survey-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-data-transfer-ng-prod-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-data-transfer-ng-prod-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-datatransfer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-datatransfer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-device-swap-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-device-swap-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-720-digital-identity-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-720-digital-identity-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-digital-partner-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-digital-partner-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-document-managment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-document-managment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-document-management-tmf667-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-document-management-tmf667-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf688-event-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf688-event-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-eec-token-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-eec-token-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-insurance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-insurance-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-iot-device-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-iot-device-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-hcm-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-hcm-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-logback-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-logback-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-loyalty-management-tmf658-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-loyalty-management-tmf658-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-rcs-capability-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-rcs-capability-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-medallia-sms-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-medallia-sms-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-advertising-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-advertising-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-advertising-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-advertising-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mobile-customer-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mobile-customer-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-withdrawals-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-withdrawals-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-momo-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-momo-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ayoaccountholderinfo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ayoaccountholderinfo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-agent-profile-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-agent-profile-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-account-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-account-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-kyc-api-v1-product-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-kyc-api-v1-product-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-kyc-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-kyc-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-loans-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-loans-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-locations-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-locations-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-plans-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-plans-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-profiles-api-v2-product-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-profiles-api-v2-product-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-risk-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-risk-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-score-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-score-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-simverification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-simverification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-subscription-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-subscription-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-g2m-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-g2m-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-oauth-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-oauth-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-merchant-provisioning-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-merchant-provisioning-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-sms-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-sms-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ussd-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ussd-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-product-offering-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-product-offering-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-product-offering-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-product-offering-api-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-ng-retailer-productivity-tracking-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-ng-retailer-productivity-tracking-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf633-shopping-cart-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf633-shopping-cart-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-siebel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-siebel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-party-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-party-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-usage-management-tmf635-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-usage-management-tmf635-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-usage-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-usage-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtnid-getinfo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtnid-getinfo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-notification-production-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-notification-production-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-notification-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-notification-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-order-fulfillment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-order-fulfillment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-party-interaction-tmf683-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-party-interaction-tmf683-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-party-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-party-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-rwanda-party-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-rwanda-party-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-payment-methods-management-sa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-payment-methods-management-sa-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-payments-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-payments-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-prepay-balance-management-tmf654-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-prepay-balance-management-tmf654-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-catalog-coe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-catalog-coe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-catalog-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-catalog-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-catalogue-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-catalogue-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-product-catalog-tmf620-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-product-catalog-tmf620-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-ordering-coe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-ordering-coe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-product-ordering-tmf622-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-product-ordering-tmf622-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-resource-config-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-resource-config-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-resource-ordering-tmf652-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-resource-ordering-tmf652-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-service-activation-tmf678-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-service-activation-tmf678-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-job-card-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-job-card-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ticket-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ticket-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-sms-interface-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-sms-interface-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sms-v3-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sms-v3-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sim-management-staging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sim-management-staging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sim-swap-verification-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sim-swap-verification-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-subscriber-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-subscriber-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-taxation-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-taxation-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-trouble-ticket-tmf621-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-trouble-ticket-tmf621-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf629-customer-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf629-customer-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf637-product-inventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf637-product-inventory-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-account-management-coe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-account-management-coe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-payment-management-tmf676-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-payment-management-tmf676-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-resource-pool-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-resource-pool-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-usage-consumption-tmf677-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-usage-consumption-tmf677-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-usage-consumption-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-usage-consumption-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mtn-group/agentic-access/mtn-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mtn-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mtn-group/security/mtn-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtn-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mtn-group/scopes/mtn-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mtn-group-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mtn-group/authentication/mtn-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mtn-group-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mtn.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mtn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.mtn.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mtn.com/products
- group: start
  title: ''
  type: DeveloperPortal
  url: https://momodeveloper.mtn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://momodeveloper.mtn.com/api-documentation
- group: start
  title: ''
  type: SignUp
  url: https://developers.mtn.com/register
- group: start
  title: ''
  type: SignUp
  url: https://momodeveloper.mtn.com/signup
- group: auth
  title: ''
  type: Authentication
  url: https://developers.mtn.com/getting-started
- group: operate
  title: ''
  type: FAQ
  url: https://developers.mtn.com/faq
- group: operate
  title: ''
  type: Support
  url: https://developers.mtn.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.mtn.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.mtn.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MTN-Group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mtn/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MTNGroup
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/TheMTNGroup
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.mtn.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.mtn.com/news/
- group: operate
  title: ''
  type: Community
  url: https://momodevelopercommunity.mtn.com/
- group: operate
  title: ''
  type: Support
  url: https://momodeveloper.mtn.com/contact-support
- group: start
  title: ''
  type: Login
  url: https://developers.mtn.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://momodeveloper.mtn.com/API-collections
- group: other
  title: ''
  type: BestPractices
  url: https://momodeveloper.mtn.com/best-practices
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.mtn.com/getting-started/response-and-error-codes
- group: agent
  href: https://artifacts.apis.io/mtn-group/mcp/mtn-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mtn-group-mcp.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/conformance/mtn-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mtn-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/errors/mtn-group-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mtn-group-error-codes.yml
- group: build
  href: https://artifacts.apis.io/mtn-group/errors/mtn-group-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/mtn-group-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/lifecycle/mtn-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mtn-group-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.mtn.com/getting-started/things-every-developer-should-know
- group: start
  href: https://artifacts.apis.io/mtn-group/sandbox/mtn-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mtn-group-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/conventions/mtn-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mtn-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/conventions/mtn-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mtn-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/components/mtn-group-components.yml
  title: ''
  type: Components
  url: components/mtn-group-components.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/data-model/mtn-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mtn-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/asyncapi/mtn-group-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mtn-group-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-send-sms.md
  title: Send an SMS and track delivery
  type: AgentSkill
  url: skills/mtn-group-send-sms.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-collect-a-payment.md
  title: Collect and reconcile a payment
  type: AgentSkill
  url: skills/mtn-group-collect-a-payment.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-momo-request-to-pay.md
  title: Request a MoMo payment and handle the callback
  type: AgentSkill
  url: skills/mtn-group-momo-request-to-pay.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-place-a-product-order.md
  title: Place a TM Forum product order
  type: AgentSkill
  url: skills/mtn-group-place-a-product-order.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-manage-subscriptions.md
  title: Subscribe a customer to a value-added service
  type: AgentSkill
  url: skills/mtn-group-manage-subscriptions.md
- group: commercial
  href: https://artifacts.apis.io/mtn-group/terms/mtn-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mtn-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/privacy/mtn-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mtn-group-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/mtn-group/deprecation/mtn-group-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/mtn-group-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/eligibility/mtn-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mtn-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mtn-group/ai-preferences/mtn-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mtn-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mtn-group/data-license/mtn-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mtn-group-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec downloads require login, blocking unauthenticated access.
  evidence:
  - status: 302
    url: https://developers.mtn.com/products/mtn-advertising-api-v1/download/swagger
  reason: auth-required
  state: gated
created: '2026-07-25'
description: 'MTN Group is Africa''s largest mobile network operator, headquartered in Johannesburg, South Africa, serving roughly 290 million subscribers across around 16 markets in Africa. Beyond mobile voice, data and enterprise connectivity it runs MoMo, one of the continent''s largest mobile-money platforms. Unusually for a carrier, MTN publishes a genuinely open developer surface: the MTN Developer Platform (MADAPI) at developers.mtn.com lists 221 API products across 15 African markets and lets anyone download the OpenAPI/Swagger definition for a product without an account, and momodeveloper.mtn.com is a self-serve Azure API Management portal with a sandbox for the MoMo Collection, Disbursements and Remittance APIs. Its catalogue is heavily TM Forum Open API shaped (TMF620, TMF621, TMF622, TMF629, TMF632, TMF633, TMF635, TMF637, TMF639, TMF652, TMF654, TMF658, TMF666, TMF667, TMF676, TMF677, TMF678, TMF681, TMF683, TMF685, TMF688, TMF720). MTN South Africa is a GSMA Open Gateway participant
  — it announced Number Verification and SIM Swap with Cell C and Telkom in February 2024 — but nothing in its published catalogue is CAMARA-shaped: its SIM Swap and Device Swap APIs are MTN-proprietary designs secured with OAuth2 client-credentials rather than the CAMARA OIDC/CIBA profile, and no CAMARA API is callable from either portal. MTN is not an Aduna shareholder. Sandbox access is self-serve; production access is vetted and commercially negotiated.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountDecisioningDetails
  property_count: 3
  slug: mtn-group-account-decisioning-details
- name: AccountStatusResponse
  property_count: 3
  slug: mtn-group-account-status-response
- name: AccountholderStatus
  property_count: 6
  slug: mtn-group-accountholder-status
- name: ActHLRfresh
  property_count: 2
  slug: mtn-group-act-hlrfresh
- name: ActivateTokenRequest
  property_count: 2
  slug: mtn-group-activate-token-request
- name: Add_User_Response
  property_count: 6
  slug: mtn-group-add-user-response
- name: Add_User
  property_count: 6
  slug: mtn-group-add-user
- name: Admin_Suspend_Response
  property_count: 1
  slug: mtn-group-admin-suspend-response
- name: Admin_Suspend
  property_count: 1
  slug: mtn-group-admin-suspend
- name: AffordabilityRequest
  property_count: 4
  slug: mtn-group-affordability-request
- name: agentFLAG
  property_count: 6
  slug: mtn-group-agent-flag
- name: AgentLinks
  property_count: 1
  slug: mtn-group-agent-links
- name: Agent
  property_count: 6
  slug: mtn-group-agent
- name: ApiResponse
  property_count: 6
  slug: mtn-group-api-response
- name: APIResponse
  property_count: 1
  slug: mtn-group-apiresponse
- name: ApplicationRequest
  property_count: 6
  slug: mtn-group-application-request
- name: ApplicationResponse
  property_count: 4
  slug: mtn-group-application-response
- name: AppliedCustomerBillingRate
  property_count: 18
  slug: mtn-group-applied-customer-billing-rate
- name: assetDetailsResponse
  property_count: 4
  slug: mtn-group-asset-details-response
- name: AuthResponse
  property_count: 6
  slug: mtn-group-auth-response
- name: ayoSummaryResponse
  property_count: 6
  slug: mtn-group-ayo-summary-response
- name: BalanceTopUpRequest
  property_count: 5
  slug: mtn-group-balance-top-up-request
- name: BalanceTopUpResponse
  property_count: 3
  slug: mtn-group-balance-top-up-response
- name: BalanceTransferBody
  property_count: 6
  slug: mtn-group-balance-transfer-body
- name: bankDetails
  property_count: 5
  slug: mtn-group-bank-details
- name: BasicKYCRequestData
  property_count: 14
  slug: mtn-group-basic-kycrequest-data
- name: BokuCallbackResponse
  property_count: 5
  slug: mtn-group-boku-callback-response
- name: BokuCallback
  property_count: 9
  slug: mtn-group-boku-callback
- name: bookingAvailabilityResponse
  property_count: 5
  slug: mtn-group-booking-availability-response
- name: BucketBalance
  property_count: 13
  slug: mtn-group-bucket-balance
- name: CallMeBackRequest
  property_count: 3
  slug: mtn-group-call-me-back-request
- name: CallbackInfo
  property_count: 3
  slug: mtn-group-callback-info
- name: CallbackResponse
  property_count: 4
  slug: mtn-group-callback-response
- name: callmeback_response
  property_count: 4
  slug: mtn-group-callmeback-response
- name: cancelBookingRequest
  property_count: 5
  slug: mtn-group-cancel-booking-request
- name: cancelPreapprovalRequest
  property_count: 3
  slug: mtn-group-cancel-preapproval-request
- name: cancelPreapprovalResponse
  property_count: 2
  slug: mtn-group-cancel-preapproval-response
- name: CancelProductOrderResponse
  property_count: 6
  slug: mtn-group-cancel-product-order-response
- name: ChangePinResponse
  property_count: 5
  slug: mtn-group-change-pin-response
- name: checkResponse
  property_count: 4
  slug: mtn-group-check-response
- name: CommunicationMessage_2
  property_count: 5
  slug: mtn-group-communication-message-2
- name: CommunicationMessage_Create2
  property_count: 9
  slug: mtn-group-communication-message-create2
- name: CommunicationMessage_outboundMessageWithMedia
  property_count: 5
  slug: mtn-group-communication-message-outbound-message-with-media
- name: CommunicationMessage
  property_count: 4
  slug: mtn-group-communication-message
- name: ConsentRequest
  property_count: 4
  slug: mtn-group-consent-request
- name: ConsumerInformation
  property_count: 8
  slug: mtn-group-consumer-information
- name: ConsumersListResponse
  property_count: 5
  slug: mtn-group-consumers-list-response
- name: createCaseRequest
  property_count: 4
  slug: mtn-group-create-case-request
- name: createCaseResponse
  property_count: 3
  slug: mtn-group-create-case-response
- name: CreateLoyaltyBurn
  property_count: 2
  slug: mtn-group-create-loyalty-burn
- name: CreateLoyaltyMember
  property_count: 6
  slug: mtn-group-create-loyalty-member-ref
- name: CreateOrderResponse
  property_count: 4
  slug: mtn-group-create-order-response
- name: CreatePinResponse
  property_count: 4
  slug: mtn-group-create-pin-response
- name: CreateRequest
  property_count: 13
  slug: mtn-group-create-request
- name: createSalesLeadResponse
  property_count: 5
  slug: mtn-group-create-sales-lead-response
- name: createUrlRequest
  property_count: 3
  slug: mtn-group-create-url-request
- name: createUrlResponse
  property_count: 4
  slug: mtn-group-create-url-response
- name: createVASRequestV4
  property_count: 16
  slug: mtn-group-create-vasrequest-v4
- name: createVASRequestV5
  property_count: 17
  slug: mtn-group-create-vasrequest-v5
- name: createVASRequestV6
  property_count: 19
  slug: mtn-group-create-vasrequest-v6
- name: Credential
  property_count: 2
  slug: mtn-group-credential
- name: CreditInfoRequest
  property_count: 1
  slug: mtn-group-credit-info-request
- name: CustomerBillOnDemand_Create
  property_count: 10
  slug: mtn-group-customer-bill-on-demand-create
- name: CustomerBillOnDemand
  property_count: 12
  slug: mtn-group-customer-bill-on-demand
- name: CustomerBill
  property_count: 25
  slug: mtn-group-customer-bill
- name: CustomerBill_Update
  property_count: 4
  slug: mtn-group-customer-bill-update
- name: Customer_Create_Response
  property_count: 5
  slug: mtn-group-customer-create-response
- name: Customer_Create
  property_count: 8
  slug: mtn-group-customer-create
- name: customerDetails_Request
  property_count: 11
  slug: mtn-group-customer-details-request
- name: CustomerPremium
  property_count: 3
  slug: mtn-group-customer-premium
- name: Customer
  property_count: 18
  slug: mtn-group-customer
- name: CustomerSetLangResponse
  property_count: 7
  slug: mtn-group-customer-set-lang-response
- name: Customer_Update_Response
  property_count: 2
  slug: mtn-group-customer-update-response
- name: Customer_Update
  property_count: 15
  slug: mtn-group-customer-update
- name: CustomerVerificationResponse
  property_count: 7
  slug: mtn-group-customer-verification-response
- name: DataGiftingResponse
  property_count: 5
  slug: mtn-group-data-gifting-response
- name: DataResponse
  property_count: 6
  slug: mtn-group-data-response
- name: DeactivateTokenRequest
  property_count: 10
  slug: mtn-group-deactivate-token-request
- name: debitRequest
  property_count: 11
  slug: mtn-group-debit-request
- name: debitResponse
  property_count: 5
  slug: mtn-group-debit-response
- name: deliveryStatusResponse
  property_count: 5
  slug: mtn-group-delivery-status-response
- name: deviceSwapRequest
  property_count: 3
  slug: mtn-group-device-swap-request
- name: deviceSwapResponse
  property_count: 5
  slug: mtn-group-device-swap-response
- name: Devices
  property_count: 1
  slug: mtn-group-devices
- name: Document_Create
  property_count: 16
  slug: mtn-group-document-create
- name: Document
  property_count: 19
  slug: mtn-group-document
- name: Document_Update
  property_count: 5
  slug: mtn-group-document-update
- name: Document2
  property_count: 18
  slug: mtn-group-document2
- name: DynamicProductOffering
  property_count: 4
  slug: mtn-group-dynamic-product-offering
- name: EecTokenResponse
  property_count: 5
  slug: mtn-group-eec-token-response
- name: eligibilityCheckResponse
  property_count: 10
  slug: mtn-group-eligibility-check-response
- name: Eligibility
  property_count: 3
  slug: mtn-group-eligibility
- name: Error
  property_count: 5
  slug: mtn-group-error
- name: Event_Create
  property_count: 17
  slug: mtn-group-event-create
- name: Event
  property_count: 17
  slug: mtn-group-event
- name: EventSubscriptionInput
  property_count: 2
  slug: mtn-group-event-subscription-input
- name: EventSubscription
  property_count: 3
  slug: mtn-group-event-subscription
- name: externalBookingRequest
  property_count: 38
  slug: mtn-group-external-booking-request
- name: FaceMatchingRequest
  property_count: 7
  slug: mtn-group-face-matching-request
- name: FinancialTransactionList
  property_count: 1
  slug: mtn-group-financial-transaction-list
- name: FinancialTransaction
  property_count: 35
  slug: mtn-group-financial-transaction
- name: findBookingResponse
  property_count: 5
  slug: mtn-group-find-booking-response
- name: fraudRiskAssessment
  property_count: 5
  slug: mtn-group-fraud-risk-assessment
- name: fullVetAssessmentResponse
  property_count: 5
  slug: mtn-group-full-vet-assessment-response
- name: GenerateOTPResponse
  property_count: 5
  slug: mtn-group-generate-otpresponse
- name: generateQAResponse
  property_count: 6
  slug: mtn-group-generate-qaresponse
- name: geoTagging
  property_count: 4
  slug: mtn-group-geo-tagging
- name: getBalancesResponse
  property_count: 12
  slug: mtn-group-get-balances-response
- name: getBookingResponse
  property_count: 5
  slug: mtn-group-get-booking-response
- name: GetDealsResponse
  property_count: 4
  slug: mtn-group-get-deals-response
- name: GetProfileDetailsResponse
  property_count: 4
  slug: mtn-group-get-profile-details-response
- name: getUserResponse
  property_count: 5
  slug: mtn-group-get-user-response
- name: Hub_Create
  property_count: 5
  slug: mtn-group-hub-create
- name: Hub
  property_count: 6
  slug: mtn-group-hub
- name: identityStatusResponse
  property_count: 5
  slug: mtn-group-identity-status-response
- name: InboundRequest
  property_count: 8
  slug: mtn-group-inbound-request
- name: InboundResponse
  property_count: 5
  slug: mtn-group-inbound-response
- name: inboundSMSMessageResponse
  property_count: 5
  slug: mtn-group-inbound-smsmessage-response
- name: Individual
  property_count: 36
  slug: mtn-group-individual
- name: installationConfirmationDetailsRequest
  property_count: 7
  slug: mtn-group-installation-confirmation-details-request
- name: InvitationReqObject
  property_count: 9
  slug: mtn-group-invitation-req-object
- name: InvitationRespObject
  property_count: 5
  slug: mtn-group-invitation-resp-object
- name: KYCRequestDataScore
  property_count: 9
  slug: mtn-group-kycrequest-data-score
- name: KYCVerificationResponse
  property_count: 7
  slug: mtn-group-kycverification-response
- name: lastChangeDateResponse
  property_count: 5
  slug: mtn-group-last-change-date-response
- name: leaveBalanceResponse
  property_count: 5
  slug: mtn-group-leave-balance-response
- name: LicenseRequest
  property_count: 16
  slug: mtn-group-license-request
- name: LinkAccountData
  property_count: 5
  slug: mtn-group-link-account-data
- name: Loan
  property_count: 3
  slug: mtn-group-loan
- name: LoyaltyBurn
  property_count: 9
  slug: mtn-group-loyalty-burn-create-ref
- name: LoyaltyBalanceTransferResponse
  property_count: 3
  slug: mtn-group-loyalty-success-response
- name: LoyaltyTransaction
  property_count: 13
  slug: mtn-group-loyalty-transaction-ref
- name: MediaResponse
  property_count: 3
  slug: mtn-group-media-response
- name: MessageMediaResponse
  property_count: 4
  slug: mtn-group-message-media-response
- name: MessageSentResponse
  property_count: 1
  slug: mtn-group-message-sent-response-sms
- name: MomoRegistrationResponse
  property_count: 4
  slug: mtn-group-momo-registration-response
- name: MonitorAttributeValueChangeEvent
  property_count: 11
  slug: mtn-group-monitor-attribute-value-change-event
- name: Monitor
  property_count: 9
  slug: mtn-group-monitor
- name: newTicket
  property_count: 21
  slug: mtn-group-new-ticket
- name: OfferCategoryResponse
  property_count: 6
  slug: mtn-group-offer-category-response
- name: OfferResponse
  property_count: 6
  slug: mtn-group-offer-response
- name: openOrdersResponse
  property_count: 4
  slug: mtn-group-open-orders-response
- name: optinRequest
  property_count: 3
  slug: mtn-group-optin-request
- name: optinResponse
  property_count: 4
  slug: mtn-group-optin-response
- name: orderVetAssessmentResponse
  property_count: 5
  slug: mtn-group-order-vet-assessment-response
- name: Organization_Create
  property_count: 16
  slug: mtn-group-organization-create
- name: Organization
  property_count: 25
  slug: mtn-group-organization
- name: Organization_Update
  property_count: 21
  slug: mtn-group-organization-update
- name: OutboundPollResponse
  property_count: 4
  slug: mtn-group-outbound-poll-response
- name: OutboundRequest
  property_count: 5
  slug: mtn-group-outbound-request
- name: OutboundResponse
  property_count: 5
  slug: mtn-group-outbound-response
- name: outboundSMSMessageRequest
  property_count: 4
  slug: mtn-group-outbound-smsmessage-request
- name: outboundSubscriptionDeleteResponse
  property_count: 5
  slug: mtn-group-outbound-subscription-delete-response
- name: OutstandingAmount
  property_count: 5
  slug: mtn-group-outstanding-amount
- name: PartyAccount
  property_count: 5
  slug: mtn-group-party-account
- name: PartyInteraction_Create
  property_count: 18
  slug: mtn-group-party-interaction-create
- name: PartyInteraction
  property_count: 21
  slug: mtn-group-party-interaction
- name: PartyRoleRiskAssessment_Create
  property_count: 7
  slug: mtn-group-party-role-risk-assessment-create
- name: PaymentMethodType
  property_count: 3
  slug: mtn-group-payment-method-type
- name: PCMData
  property_count: 1
  slug: mtn-group-pcmdata
- name: PostVASRequestV3
  property_count: 8
  slug: mtn-group-post-vasrequest-v3
- name: PostVASResponseV2
  property_count: 4
  slug: mtn-group-post-vasresponse-v2
- name: preapprovalRequest
  property_count: 8
  slug: mtn-group-preapproval-request
- name: preapprovalResponse
  property_count: 4
  slug: mtn-group-preapproval-response
- name: PremiumRequest
  property_count: 8
  slug: mtn-group-premium-request
- name: ProductEligibilityResponse
  property_count: 11
  slug: mtn-group-product-eligibility-response
- name: ProductOrder_Create2
  property_count: 9
  slug: mtn-group-product-order-create2
- name: productOrderDelete
  property_count: 5
  slug: mtn-group-product-order-delete
- name: ProductProgramUpdate
  property_count: 5
  slug: mtn-group-product-program-categories-response-data
- name: ProductProgram
  property_count: 10
  slug: mtn-group-product-program-ref
- name: Product
  property_count: 2
  slug: mtn-group-product
- name: ProviderEligibilityResponse
  property_count: 4
  slug: mtn-group-provider-eligibility-response
- name: ProviderShareResponse
  property_count: 5
  slug: mtn-group-provider-share-response
- name: provinceResponse
  property_count: 5
  slug: mtn-group-province-response
- name: provisionResponse
  property_count: 6
  slug: mtn-group-provision-response
- name: PurchaseCustomerRequest
  property_count: 22
  slug: mtn-group-purchase-customer-request
- name: QnABody
  property_count: 1
  slug: mtn-group-qn-abody
- name: queryData
  property_count: 3
  slug: mtn-group-query-data
- name: queryResponse
  property_count: 4
  slug: mtn-group-query-response
- name: QuotationRequest
  property_count: 3
  slug: mtn-group-quotation-request
- name: QuotationResponse
  property_count: 4
  slug: mtn-group-quotation-response
- name: ReceivePollResponse
  property_count: 2
  slug: mtn-group-receive-poll-response
- name: ReconRequest
  property_count: 3
  slug: mtn-group-recon-request
- name: ReconResponse
  property_count: 4
  slug: mtn-group-recon-response
- name: refundRequest
  property_count: 9
  slug: mtn-group-refund-request
- name: refundResponse
  property_count: 5
  slug: mtn-group-refund-response
- name: RegistrationRequestBody
  property_count: 4
  slug: mtn-group-registration-request-body
- name: reportWrapper
  property_count: 2
  slug: mtn-group-report-wrapper
- name: resetPinResponse
  property_count: 4
  slug: mtn-group-reset-pin-response
- name: ResourceAttributeValueChangeEvent
  property_count: 11
  slug: mtn-group-resource-attribute-value-change-event
- name: Resource_Create
  property_count: 21
  slug: mtn-group-resource-create
- name: ResourceFunction
  property_count: 21
  slug: mtn-group-resource-function
- name: ResourceOrder_Create
  property_count: 20
  slug: mtn-group-resource-order-create
- name: ResourceOrder
  property_count: 22
  slug: mtn-group-resource-order
- name: resourceReference
  property_count: 5
  slug: mtn-group-resource-reference
- name: resourceReferencev3
  property_count: 4
  slug: mtn-group-resource-referencev3
- name: Resource
  property_count: 23
  slug: mtn-group-resource
- name: Resource_Update
  property_count: 21
  slug: mtn-group-resource-update
- name: Response_Catalog
  property_count: 4
  slug: mtn-group-response-catalog
- name: Response_Catalog2
  property_count: 4
  slug: mtn-group-response-catalog2
- name: Response_Category_ID
  property_count: 4
  slug: mtn-group-response-category-id
- name: Response_LinkedNumber
  property_count: 4
  slug: mtn-group-response-linked-number
- name: Response_ProductCatalogue
  property_count: 6
  slug: mtn-group-response-product-catalogue
- name: Response_ProductOffering
  property_count: 9
  slug: mtn-group-response-product-offering
- name: response
  property_count: 3
  slug: mtn-group-response
- name: Response_Subscriber
  property_count: 4
  slug: mtn-group-response-subscriber
- name: ResponseUsageConsumptionDetailedReport
  property_count: 4
  slug: mtn-group-response-usage-consumption-detailed-report
- name: ResponseUsageConsumptionSummary
  property_count: 4
  slug: mtn-group-response-usage-consumption-summary
- name: Result
  property_count: 3
  slug: mtn-group-result
- name: returnToSender_Response
  property_count: 5
  slug: mtn-group-return-to-sender-response
- name: RevisionPatchResponse
  property_count: 9
  slug: mtn-group-revision-patch-response
- name: RevisionRequest
  property_count: 3
  slug: mtn-group-revision-request
- name: RevisionResponse
  property_count: 7
  slug: mtn-group-revision-response
- name: roamingProductOffering
  property_count: 6
  slug: mtn-group-roaming-product-offering
- name: RoleRequest
  property_count: 1
  slug: mtn-group-role-request
- name: Header
  property_count: 6
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-header
- name: PersonalProfile
  property_count: 10
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-personal-profile
- name: ScoreOutput
  property_count: 7
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-score-output
- name: Summary
  property_count: 7
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-summary
- name: UsageDataResponse
  property_count: 69
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-data-usage-data-response
- name: MomoTransactionResponse
  property_count: 12
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-momo-transaction-response
- name: RechargeResponse
  property_count: 13
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-recharge-response
- name: UsageChargeResponse
  property_count: 11
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-usage-charge-response
- name: UsageResponse
  property_count: 23
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-usage-response
- name: SalesLead_Create
  property_count: 4
  slug: mtn-group-sales-lead-create
- name: ScoreReportResponse
  property_count: 5
  slug: mtn-group-score-report-response
- name: SendInvitaionResponse
  property_count: 4
  slug: mtn-group-send-invitaion-response
- name: SendSMS
  property_count: 5
  slug: mtn-group-send-sms
- name: ServiceAttributeValueChangeEvent
  property_count: 11
  slug: mtn-group-service-attribute-value-change-event
- name: Service_Create
  property_count: 27
  slug: mtn-group-service-create
- name: Service
  property_count: 14
  slug: mtn-group-service
- name: Service_Update
  property_count: 26
  slug: mtn-group-service-update
- name: ShortCodeSubscription
  property_count: 4
  slug: mtn-group-short-code-subscription
- name: SIMActivationStatus
  property_count: 6
  slug: mtn-group-simactivation-status
- name: SIMRecycleStatus
  property_count: 6
  slug: mtn-group-simrecycle-status
- name: simswapIndicatorResponse
  property_count: 5
  slug: mtn-group-simswap-indicator-response
- name: simswapResponse
  property_count: 5
  slug: mtn-group-simswap-response
- name: SIMSwapStatus
  property_count: 6
  slug: mtn-group-simswap-status
- name: SMSData
  property_count: 1
  slug: mtn-group-smsdata
- name: SubscriberAttributeV2Response
  property_count: 22
  slug: mtn-group-subscriber-attribute-v2-response
- name: SubscriberAttributeV3Response
  property_count: 7
  slug: mtn-group-subscriber-attribute-v3-response
- name: subscriberTypeResponse
  property_count: 6
  slug: mtn-group-subscriber-type-response
- name: SubscriptionRequest
  property_count: 3
  slug: mtn-group-subscription-request
- name: SubscriptionResponse
  property_count: 5
  slug: mtn-group-subscription-response
- name: subscription
  property_count: 15
  slug: mtn-group-subscription
- name: suburbResponse
  property_count: 5
  slug: mtn-group-suburb-response
- name: SuccessConsentResponse
  property_count: 4
  slug: mtn-group-success-consent-response
- name: SuccessResponse
  property_count: 6
  slug: mtn-group-success-response
- name: Success
  property_count: 4
  slug: mtn-group-success
- name: SuccessToken
  property_count: 14
  slug: mtn-group-success-token
- name: surveyInvitationResponse
  property_count: 5
  slug: mtn-group-survey-invitation-response
- name: ticketResponse
  property_count: 6
  slug: mtn-group-ticket-response
- name: TicketTrackResponse
  property_count: 4
  slug: mtn-group-ticket-track-response
- name: TopicChangeEvent
  property_count: 14
  slug: mtn-group-topic-change-event
- name: TopicCreateEvent
  property_count: 12
  slug: mtn-group-topic-create-event
- name: Topic_Create
  property_count: 6
  slug: mtn-group-topic-create
- name: TopicDeleteEvent
  property_count: 12
  slug: mtn-group-topic-delete-event
- name: Topic
  property_count: 8
  slug: mtn-group-topic
- name: townResponse
  property_count: 5
  slug: mtn-group-town-response
- name: TransferBalance
  property_count: 27
  slug: mtn-group-transfer-balance
- name: TroubleTicketResponse
  property_count: 51
  slug: mtn-group-trouble-ticket-response
- name: unsubscribe
  property_count: 5
  slug: mtn-group-unsubscribe
- name: updateBookingRequest
  property_count: 39
  slug: mtn-group-update-booking-request
- name: UpdateFRIResponse
  property_count: 4
  slug: mtn-group-update-friresponse
- name: UpdateIncidentRequest
  property_count: 6
  slug: mtn-group-update-incident-request
- name: UpdateSubscriptionRequest
  property_count: 5
  slug: mtn-group-update-subscription-request
- name: UpdateTicketRequest
  property_count: 9
  slug: mtn-group-update-ticket-request
- name: updateTicket
  property_count: 26
  slug: mtn-group-update-ticket
- name: usageLimitRequest
  property_count: 7
  slug: mtn-group-usage-limit-request
- name: usageLimitResponse
  property_count: 4
  slug: mtn-group-usage-limit-response
- name: userIdentityResponse
  property_count: 5
  slug: mtn-group-user-identity-response
- name: UserReqObject
  property_count: 2
  slug: mtn-group-user-req-object
- name: ValidateCustomerRequest
  property_count: 8
  slug: mtn-group-validate-customer-request
- name: ValidateCustomerResponse
  property_count: 4
  slug: mtn-group-validate-customer-response
- name: ValidatePinResponse
  property_count: 4
  slug: mtn-group-validate-pin-response
- name: ValidateQnAResponse
  property_count: 4
  slug: mtn-group-validate-qn-aresponse
- name: ValidateSecurityAnswerResponse
  property_count: 4
  slug: mtn-group-validate-security-answer-response
- name: VASResponseV9
  property_count: 8
  slug: mtn-group-vasresponse-v9
- name: VerifyOTPResponse
  property_count: 5
  slug: mtn-group-verify-otpresponse
- name: VerifyRequest
  property_count: 3
  slug: mtn-group-verify-request
- name: ViewActiveVAS
  property_count: 4
  slug: mtn-group-view-active-vas
- name: WebData
  property_count: 1
  slug: mtn-group-web-data
- name: wigPushResponse
  property_count: 5
  slug: mtn-group-wig-push-response
- name: WithdrawalRequest
  property_count: 12
  slug: mtn-group-withdrawal-request
- name: WithdrawalResponse
  property_count: 3
  slug: mtn-group-withdrawal-response
jsonld:
- class_count: 120
  name: Mtn Group Context
  property_count: 154
  slug: mtn-group-context
layout: provider
modified: '2026-10-06'
name: MTN Group
nav: Providers
network: true
overview: 'MTN Group publishes 111 API contracts, indexed on the [APIs.io](https://apis.io/) network as 145 APIs, including Accessible to 3PP API, Accessible to USSD Gateway API, Activation API, and 142 more. Tagged areas include Telecommunications, South Africa, Africa, Mobile Network Operator, and Network APIs.


  The MTN Group catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MTN Group''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, FAQ, support, and 173 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: MTN Group API Rules
  rule_count: 63
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 24
  slug: mtn-group-rules
scopes:
- name: MTN Group Scopes
  scope_count: 2
  slug: mtn-group-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 20.4
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.4
  coverage:
    artifact_dirs: 44
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 62.9
    developer_ergonomics: 64.5
    discoverability: 82.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 89.3
      derived: 0
      marker_coverage: 0.0
      total: 141
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 37.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/mtn-group/mtn-group-2026-08-07T184423.png
security:
- kind: authentication
  name: MTN Group Authentication
  slug: mtn-group-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: MTN Group Domain Security
  slug: mtn-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Collect and reconcile a payment
  slug: mtn-group-collect-a-payment
- name: Subscribe a customer to a value-added service
  slug: mtn-group-manage-subscriptions
- name: Request a MoMo payment and handle the callback
  slug: mtn-group-momo-request-to-pay
- name: Place a TM Forum product order
  slug: mtn-group-place-a-product-order
- name: Send an SMS and track delivery
  slug: mtn-group-send-sms
slug: mtn-group
tags:
- Telecommunications
- South Africa
- Africa
- Mobile Network Operator
- Network APIs
- Open Gateway
- TM Forum
- BSS
- Mobile Money
- Messaging
- SMS
- USSD
- IoT
- SIM Swap
- Identity Verification
- Payments
website: https://www.mtn.com
---
