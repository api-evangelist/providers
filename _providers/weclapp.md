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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: weclapp Agentic Access
  operation_count: 42
  slug: weclapp-agentic-access
  summary_line: 42 operations · 21 acting
api_count: 2
apis:
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Articles / products in the catalog.
  name: weclapp Article API
  slug: weclapp-article-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Customer master data (a party in the customer role).
  name: weclapp Customer API
  slug: weclapp-customer-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Purchase orders to suppliers.
  name: weclapp Purchase Order API
  slug: weclapp-purchase-order-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Sales quotations / quotes.
  name: weclapp Quotation API
  slug: weclapp-quotation-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Sales invoices.
  name: weclapp Sales Invoice API
  slug: weclapp-sales-invoice-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Sales orders.
  name: weclapp Sales Order API
  slug: weclapp-sales-order-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Outbound shipments / deliveries.
  name: weclapp Shipment API
  slug: weclapp-shipment-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The absenceType API from weclapp, for absencetype.
  name: weclapp Absence Type API
  slug: weclapp-absencetype-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The accountingTransaction API from weclapp, for accountingtransaction.
  name: weclapp Accounting Transaction API
  slug: weclapp-accountingtransaction-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The approval API from weclapp, for approval.
  name: weclapp Approval API
  slug: weclapp-approval-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The approvalGroup API from weclapp, for approvalgroup.
  name: weclapp Approval Group API
  slug: weclapp-approvalgroup-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The approvalRule API from weclapp, for approvalrule.
  name: weclapp Approval Rule API
  slug: weclapp-approvalrule-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The archivedEmail API from weclapp, for archivedemail.
  name: weclapp Archived Email API
  slug: weclapp-archivedemail-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleAccountingCode API from weclapp, for articleaccountingcode.
  name: weclapp Article Accounting Code API
  slug: weclapp-articleaccountingcode-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleCategory API from weclapp, for articlecategory.
  name: weclapp Article Category API
  slug: weclapp-articlecategory-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleCategoryClassification API from weclapp, for articlecategoryclassification.
  name: weclapp Article Category Classification API
  slug: weclapp-articlecategoryclassification-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleItemGroup API from weclapp, for articleitemgroup.
  name: weclapp Article Item Group API
  slug: weclapp-articleitemgroup-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articlePrice API from weclapp, for articleprice.
  name: weclapp Article Price API
  slug: weclapp-articleprice-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleRating API from weclapp, for articlerating.
  name: weclapp Article Rating API
  slug: weclapp-articlerating-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleStatus API from weclapp, for articlestatus.
  name: weclapp Article Status API
  slug: weclapp-articlestatus-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The articleSupplySource API from weclapp, for articlesupplysource.
  name: weclapp Article Supply Source API
  slug: weclapp-articlesupplysource-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The attendance API from weclapp, for attendance.
  name: weclapp Attendance API
  slug: weclapp-attendance-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The bankAccount API from weclapp, for bankaccount.
  name: weclapp Bank Account API
  slug: weclapp-bankaccount-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The bankTransaction API from weclapp, for banktransaction.
  name: weclapp Bank Transaction API
  slug: weclapp-banktransaction-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The batchNumber API from weclapp, for batchnumber.
  name: weclapp Batch Number API
  slug: weclapp-batchnumber-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The blanketPurchaseOrder API from weclapp, for blanketpurchaseorder.
  name: weclapp Blanket Purchase Order API
  slug: weclapp-blanketpurchaseorder-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The blanketSalesOrder API from weclapp, for blanketsalesorder.
  name: weclapp Blanket Sales Order API
  slug: weclapp-blanketsalesorder-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The businessHolidays API from weclapp, for businessholidays.
  name: weclapp Business Holidays API
  slug: weclapp-businessholidays-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The calendar API from weclapp, for calendar.
  name: weclapp Calendar API
  slug: weclapp-calendar-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The calendarEvent API from weclapp, for calendarevent.
  name: weclapp Calendar Event API
  slug: weclapp-calendarevent-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The campaign API from weclapp, for campaign.
  name: weclapp Campaign API
  slug: weclapp-campaign-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The campaignParticipant API from weclapp, for campaignparticipant.
  name: weclapp Campaign Participant API
  slug: weclapp-campaignparticipant-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The cashAccount API from weclapp, for cashaccount.
  name: weclapp Cash Account API
  slug: weclapp-cashaccount-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The cashAccountSheet API from weclapp, for cashaccountsheet.
  name: weclapp Cash Account Sheet API
  slug: weclapp-cashaccountsheet-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The cashAccountTransaction API from weclapp, for cashaccounttransaction.
  name: weclapp Cash Account Transaction API
  slug: weclapp-cashaccounttransaction-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The comment API from weclapp, for comment.
  name: weclapp Comment API
  slug: weclapp-comment-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The commercialLanguage API from weclapp, for commerciallanguage.
  name: weclapp Commercial Language API
  slug: weclapp-commerciallanguage-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The companySize API from weclapp, for companysize.
  name: weclapp Company Size API
  slug: weclapp-companysize-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The contract API from weclapp, for contract.
  name: weclapp Contract API
  slug: weclapp-contract-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The contractAuthorizationUnit API from weclapp, for contractauthorizationunit.
  name: weclapp Contract Authorization Unit API
  slug: weclapp-contractauthorizationunit-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The contractBillingGroup API from weclapp, for contractbillinggroup.
  name: weclapp Contract Billing Group API
  slug: weclapp-contractbillinggroup-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The contractTerminationReason API from weclapp, for contractterminationreason.
  name: weclapp Contract Termination Reason API
  slug: weclapp-contractterminationreason-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The contractType API from weclapp, for contracttype.
  name: weclapp Contract Type API
  slug: weclapp-contracttype-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The costCenter API from weclapp, for costcenter.
  name: weclapp Cost Center API
  slug: weclapp-costcenter-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The costCenterGroup API from weclapp, for costcentergroup.
  name: weclapp Cost Center Group API
  slug: weclapp-costcentergroup-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The costType API from weclapp, for costtype.
  name: weclapp Cost Type API
  slug: weclapp-costtype-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The crmCallCategory API from weclapp, for crmcallcategory.
  name: weclapp CRM Call Category API
  slug: weclapp-crmcallcategory-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The crmEvent API from weclapp, for crmevent.
  name: weclapp CRM Event API
  slug: weclapp-crmevent-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The crmEventCategory API from weclapp, for crmeventcategory.
  name: weclapp CRM Event Category API
  slug: weclapp-crmeventcategory-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The currency API from weclapp, for currency.
  name: weclapp Currency API
  slug: weclapp-currency-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: '# Endpoint managing custom attribute definitions ## Note about the `entities` and `legacyEntities` properties The `legacyEntities` property lists types of entities that are all variants of the "party"'
  name: weclapp Custom Attribute Definition API
  slug: weclapp-customattributedefinition-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The customerCategory API from weclapp, for customercategory.
  name: weclapp Customer Category API
  slug: weclapp-customercategory-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The customerLeadLossReason API from weclapp, for customerleadlossreason.
  name: weclapp Customer Lead Loss Reason API
  slug: weclapp-customerleadlossreason-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The customerTopic API from weclapp, for customertopic.
  name: weclapp Customer Topic API
  slug: weclapp-customertopic-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The customsTariffNumber API from weclapp, for customstariffnumber.
  name: weclapp Customs Tariff Number API
  slug: weclapp-customstariffnumber-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The document API from weclapp, for document.
  name: weclapp Document API
  slug: weclapp-document-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The employee API from weclapp, for employee.
  name: weclapp Employee API
  slug: weclapp-employee-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The externalConnection API from weclapp, for externalconnection.
  name: weclapp External Connection API
  slug: weclapp-externalconnection-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The financialYear API from weclapp, for financialyear.
  name: weclapp Financial Year API
  slug: weclapp-financialyear-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The fulfillmentProvider API from weclapp, for fulfillmentprovider.
  name: weclapp Fulfillment Provider API
  slug: weclapp-fulfillmentprovider-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The helpdeskCustomerPortal API from weclapp, for helpdeskcustomerportal.
  name: weclapp Helpdesk Customer Portal API
  slug: weclapp-helpdeskcustomerportal-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The incomingGoods API from weclapp, for incominggoods.
  name: weclapp Incoming Goods API
  slug: weclapp-incominggoods-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The internalTransportReference API from weclapp, for internaltransportreference.
  name: weclapp Internal Transport Reference API
  slug: weclapp-internaltransportreference-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: '# Endpoint managing inventories ## Creating an inventory You can create an inventory directly via `POST` on this endpoint, but there is also the additional `inventory/create` method that supports some'
  name: weclapp Inventory API
  slug: weclapp-inventory-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The inventoryGroup API from weclapp, for inventorygroup.
  name: weclapp Inventory Group API
  slug: weclapp-inventorygroup-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The inventoryItem API from weclapp, for inventoryitem.
  name: weclapp Inventory Item API
  slug: weclapp-inventoryitem-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The inventoryTransportReference API from weclapp, for inventorytransportreference.
  name: weclapp Inventory Transport Reference API
  slug: weclapp-inventorytransportreference-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The job API from weclapp, for job.
  name: weclapp Job API
  slug: weclapp-job-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The leadRating API from weclapp, for leadrating.
  name: weclapp Lead Rating API
  slug: weclapp-leadrating-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The leadSource API from weclapp, for leadsource.
  name: weclapp Lead Source API
  slug: weclapp-leadsource-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ledgerAccount API from weclapp, for ledgeraccount.
  name: weclapp Ledger Account API
  slug: weclapp-ledgeraccount-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The legalForm API from weclapp, for legalform.
  name: weclapp Legal Form API
  slug: weclapp-legalform-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The loadingEquipmentIdentifier API from weclapp, for loadingequipmentidentifier.
  name: weclapp Loading Equipment Identifier API
  slug: weclapp-loadingequipmentidentifier-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The mailTemplate API from weclapp, for mailtemplate.
  name: weclapp Mail Template API
  slug: weclapp-mailtemplate-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The manufacturer API from weclapp, for manufacturer.
  name: weclapp Manufacturer API
  slug: weclapp-manufacturer-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The meta API from weclapp, for meta.
  name: weclapp Meta API
  slug: weclapp-meta-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The notification API from weclapp, for notification.
  name: weclapp Notification API
  slug: weclapp-notification-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The numberRange API from weclapp, for numberrange.
  name: weclapp Number Range API
  slug: weclapp-numberrange-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The numberRangeValue API from weclapp, for numberrangevalue.
  name: weclapp Number Range Value API
  slug: weclapp-numberrangevalue-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The opportunity API from weclapp, for opportunity.
  name: weclapp Opportunity API
  slug: weclapp-opportunity-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The opportunityTopic API from weclapp, for opportunitytopic.
  name: weclapp Opportunity Topic API
  slug: weclapp-opportunitytopic-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The opportunityWinLossReason API from weclapp, for opportunitywinlossreason.
  name: weclapp Opportunity Win Loss Reason API
  slug: weclapp-opportunitywinlossreason-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The party API from weclapp, for party.
  name: weclapp Party API
  slug: weclapp-party-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The partyRating API from weclapp, for partyrating.
  name: weclapp Party Rating API
  slug: weclapp-partyrating-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The paymentRun API from weclapp, for paymentrun.
  name: weclapp Payment Run API
  slug: weclapp-paymentrun-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The paymentRunItem API from weclapp, for paymentrunitem.
  name: weclapp Payment Run Item API
  slug: weclapp-paymentrunitem-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The performanceRecord API from weclapp, for performancerecord.
  name: weclapp Performance Record API
  slug: weclapp-performancerecord-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The personalAccountingCode API from weclapp, for personalaccountingcode.
  name: weclapp Personal Accounting Code API
  slug: weclapp-personalaccountingcode-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The personDepartment API from weclapp, for persondepartment.
  name: weclapp Person Department API
  slug: weclapp-persondepartment-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The personRole API from weclapp, for personrole.
  name: weclapp Person Role API
  slug: weclapp-personrole-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The pick API from weclapp, for pick.
  name: weclapp Pick API
  slug: weclapp-pick-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The pickCheckReason API from weclapp, for pickcheckreason.
  name: weclapp Pick Check Reason API
  slug: weclapp-pickcheckreason-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The placeOfService API from weclapp, for placeofservice.
  name: weclapp Place Of Service API
  slug: weclapp-placeofservice-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The priceCalculationParameter API from weclapp, for pricecalculationparameter.
  name: weclapp Price Calculation Parameter API
  slug: weclapp-pricecalculationparameter-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The productionOrder API from weclapp, for productionorder.
  name: weclapp Production Order API
  slug: weclapp-productionorder-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The productionWorkSchedule API from weclapp, for productionworkschedule.
  name: weclapp Production Work Schedule API
  slug: weclapp-productionworkschedule-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The productionWorkScheduleAssignment API from weclapp, for productionworkscheduleassignment.
  name: weclapp Production Work Schedule Assignment API
  slug: weclapp-productionworkscheduleassignment-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The projectOrderStatusPage API from weclapp, for projectorderstatuspage.
  name: weclapp Project Order Status Page API
  slug: weclapp-projectorderstatuspage-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The propertyTranslation API from weclapp, for propertytranslation.
  name: weclapp Property Translation API
  slug: weclapp-propertytranslation-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The purchaseInvoice API from weclapp, for purchaseinvoice.
  name: weclapp Purchase Invoice API
  slug: weclapp-purchaseinvoice-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The purchaseOpenItem API from weclapp, for purchaseopenitem.
  name: weclapp Purchase Open Item API
  slug: weclapp-purchaseopenitem-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The purchaseOrderRequest API from weclapp, for purchaseorderrequest.
  name: weclapp Purchase Order Request API
  slug: weclapp-purchaseorderrequest-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The purchaseRequisition API from weclapp, for purchaserequisition.
  name: weclapp Purchase Requisition API
  slug: weclapp-purchaserequisition-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The rebate API from weclapp, for rebate.
  name: weclapp Rebate API
  slug: weclapp-rebate-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The recordEmailingRule API from weclapp, for recordemailingrule.
  name: weclapp Record Emailing Rule API
  slug: weclapp-recordemailingrule-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The region API from weclapp, for region.
  name: weclapp Region API
  slug: weclapp-region-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The reminder API from weclapp, for reminder.
  name: weclapp Reminder API
  slug: weclapp-reminder-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The remotePrintJob API from weclapp, for remoteprintjob.
  name: weclapp Remote Print Job API
  slug: weclapp-remoteprintjob-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesChannel API from weclapp, for saleschannel.
  name: weclapp Sales Channel API
  slug: weclapp-saleschannel-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesChannelAccountingData API from weclapp, for saleschannelaccountingdata.
  name: weclapp Sales Channel Accounting Data API
  slug: weclapp-saleschannelaccountingdata-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesInvoice API from weclapp, for salesinvoice.
  name: weclapp Sales Invoice API
  slug: weclapp-salesinvoice-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesOpenItem API from weclapp, for salesopenitem.
  name: weclapp Sales Open Item API
  slug: weclapp-salesopenitem-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesOrder API from weclapp, for salesorder.
  name: weclapp Sales Order API
  slug: weclapp-salesorder-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesStage API from weclapp, for salesstage.
  name: weclapp Sales Stage API
  slug: weclapp-salesstage-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The salesTeam API from weclapp, for salesteam.
  name: weclapp Sales Team API
  slug: weclapp-salesteam-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The sector API from weclapp, for sector.
  name: weclapp Sector API
  slug: weclapp-sector-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The sepaDirectDebitMandate API from weclapp, for sepadirectdebitmandate.
  name: weclapp Sepa Direct Debit Mandate API
  slug: weclapp-sepadirectdebitmandate-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The serialNumber API from weclapp, for serialnumber.
  name: weclapp Serial Number API
  slug: weclapp-serialnumber-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The serviceQuota API from weclapp, for servicequota.
  name: weclapp Service Quota API
  slug: weclapp-servicequota-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shelf API from weclapp, for shelf.
  name: weclapp Shelf API
  slug: weclapp-shelf-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shipmentMethod API from weclapp, for shipmentmethod.
  name: weclapp Shipment Method API
  slug: weclapp-shipmentmethod-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shipmentReturnAssessment API from weclapp, for shipmentreturnassessment.
  name: weclapp Shipment Return Assessment API
  slug: weclapp-shipmentreturnassessment-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shipmentReturnError API from weclapp, for shipmentreturnerror.
  name: weclapp Shipment Return Error API
  slug: weclapp-shipmentreturnerror-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shipmentReturnReason API from weclapp, for shipmentreturnreason.
  name: weclapp Shipment Return Reason API
  slug: weclapp-shipmentreturnreason-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shipmentReturnRectification API from weclapp, for shipmentreturnrectification.
  name: weclapp Shipment Return Rectification API
  slug: weclapp-shipmentreturnrectification-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The shippingCarrier API from weclapp, for shippingcarrier.
  name: weclapp Shipping Carrier API
  slug: weclapp-shippingcarrier-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The storageLocation API from weclapp, for storagelocation.
  name: weclapp Storage Location API
  slug: weclapp-storagelocation-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The storagePlace API from weclapp, for storageplace.
  name: weclapp Storage Place API
  slug: weclapp-storageplace-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The storagePlaceBlockingReason API from weclapp, for storageplaceblockingreason.
  name: weclapp Storage Place Blocking Reason API
  slug: weclapp-storageplaceblockingreason-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The storagePlaceSize API from weclapp, for storageplacesize.
  name: weclapp Storage Place Size API
  slug: weclapp-storageplacesize-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The system API from weclapp, for system.
  name: weclapp System API
  slug: weclapp-system-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The tag API from weclapp, for tag.
  name: weclapp Tag API
  slug: weclapp-tag-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The task API from weclapp, for task.
  name: weclapp Task API
  slug: weclapp-task-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The taskList API from weclapp, for tasklist.
  name: weclapp Task List API
  slug: weclapp-tasklist-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The taskTemplate API from weclapp, for tasktemplate.
  name: weclapp Task Template API
  slug: weclapp-tasktemplate-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The tax API from weclapp, for tax.
  name: weclapp Tax API
  slug: weclapp-tax-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The taxDeterminationRule API from weclapp, for taxdeterminationrule.
  name: weclapp Tax Determination Rule API
  slug: weclapp-taxdeterminationrule-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The termOfPayment API from weclapp, for termofpayment.
  name: weclapp Term Of Payment API
  slug: weclapp-termofpayment-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticket API from weclapp, for ticket.
  name: weclapp Ticket API
  slug: weclapp-ticket-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketAssignmentRule API from weclapp, for ticketassignmentrule.
  name: weclapp Ticket Assignment Rule API
  slug: weclapp-ticketassignmentrule-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketCategory API from weclapp, for ticketcategory.
  name: weclapp Ticket Category API
  slug: weclapp-ticketcategory-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketChannel API from weclapp, for ticketchannel.
  name: weclapp Ticket Channel API
  slug: weclapp-ticketchannel-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketFaq API from weclapp, for ticketfaq.
  name: weclapp Ticket Faq API
  slug: weclapp-ticketfaq-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketPoolingGroup API from weclapp, for ticketpoolinggroup.
  name: weclapp Ticket Pooling Group API
  slug: weclapp-ticketpoolinggroup-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketPriority API from weclapp, for ticketpriority.
  name: weclapp Ticket Priority API
  slug: weclapp-ticketpriority-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketServiceLevelAgreement API from weclapp, for ticketservicelevelagreement.
  name: weclapp Ticket Service Level Agreement API
  slug: weclapp-ticketservicelevelagreement-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketStatus API from weclapp, for ticketstatus.
  name: weclapp Ticket Status API
  slug: weclapp-ticketstatus-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The ticketType API from weclapp, for tickettype.
  name: weclapp Ticket Type API
  slug: weclapp-tickettype-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The timeRecord API from weclapp, for timerecord.
  name: weclapp Time Record API
  slug: weclapp-timerecord-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The title API from weclapp, for title.
  name: weclapp Title API
  slug: weclapp-title-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The translation API from weclapp, for translation.
  name: weclapp Translation API
  slug: weclapp-translation-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The transportationOrder API from weclapp, for transportationorder.
  name: weclapp Transportation Order API
  slug: weclapp-transportationorder-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The unit API from weclapp, for unit.
  name: weclapp Unit API
  slug: weclapp-unit-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: '# Endpoint managing application users This endpoint provides access to application users. ## Property semantics - `superUser`: Reserved for automated processes and internal weclapp staff accounts. If '
  name: weclapp User API
  slug: weclapp-user-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The variantArticle API from weclapp, for variantarticle.
  name: weclapp Variant Article API
  slug: weclapp-variantarticle-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The variantArticleAttribute API from weclapp, for variantarticleattribute.
  name: weclapp Variant Article Attribute API
  slug: weclapp-variantarticleattribute-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The variantArticleVariant API from weclapp, for variantarticlevariant.
  name: weclapp Variant Article Variant API
  slug: weclapp-variantarticlevariant-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The warehouse API from weclapp, for warehouse.
  name: weclapp Warehouse API
  slug: weclapp-warehouse-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The warehouseStock API from weclapp, for warehousestock.
  name: weclapp Warehouse Stock API
  slug: weclapp-warehousestock-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The warehouseStockMovement API from weclapp, for warehousestockmovement.
  name: weclapp Warehouse Stock Movement API
  slug: weclapp-warehousestockmovement-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The webhook API from weclapp, for webhook.
  name: weclapp Webhook API
  slug: weclapp-webhook-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The weclappOs API from weclapp, for weclappos.
  name: weclapp Weclapp Os API
  slug: weclapp-weclappos-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The workingTimeRule API from weclapp, for workingtimerule.
  name: weclapp Working Time Rule API
  slug: weclapp-workingtimerule-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The workScheduleProfile API from weclapp, for workscheduleprofile.
  name: weclapp Work Schedule Profile API
  slug: weclapp-workscheduleprofile-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The Payment Method API from weclapp, for payment method.
  name: weclapp Payment Method API
  slug: weclapp-payment-method-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: The User Role API from weclapp, for user role.
  name: weclapp User Role API
  slug: weclapp-user-role-api
artifact_total: 314
asyncapis:
- description: ''
  name: Weclapp Webhooks
  slug: weclapp-webhooks
collections:
- collection_type: open
  name: weclapp REST Article API
  slug: open-weclapp-article-api
- collection_type: open
  name: weclapp REST Article Customer API
  slug: open-weclapp-customer-api
- collection_type: open
  name: weclapp REST Article Purchase Order API
  slug: open-weclapp-purchase-order-api
- collection_type: open
  name: weclapp REST Article Quotation API
  slug: open-weclapp-quotation-api
- collection_type: open
  name: weclapp REST Article Sales Invoice API
  slug: open-weclapp-sales-invoice-api
- collection_type: open
  name: weclapp REST Article Sales Order API
  slug: open-weclapp-sales-order-api
- collection_type: open
  name: weclapp REST Article Shipment API
  slug: open-weclapp-shipment-api
- collection_type: open
  name: weclapp REST API
  slug: open-weclapp
common:
- group: design
  href: https://artifacts.apis.io/weclapp/rules/weclapp-rules.yml
  title: ''
  type: Spectral
  url: rules/weclapp-rules.yml
- group: design
  href: https://artifacts.apis.io/weclapp/json-ld/weclapp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weclapp-context.jsonld
- group: design
  href: https://artifacts.apis.io/weclapp/vocabulary/weclapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weclapp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/weclapp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weclapp/asyncapi/weclapp-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/weclapp-webhooks.yml
- group: design
  href: https://artifacts.apis.io/weclapp/data-model/weclapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weclapp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/weclapp/changelog/weclapp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/weclapp-changelog.yml
- group: design
  href: https://artifacts.apis.io/weclapp/errors/weclapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weclapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weclapp/conformance/weclapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weclapp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weclapp/well-known/weclapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weclapp-well-known.yml
- group: other
  href: https://artifacts.apis.io/weclapp/hosts/weclapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weclapp-hosts.yml
- group: build
  href: https://artifacts.apis.io/weclapp/integrations/weclapp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/weclapp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/weclapp/vendors/weclapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weclapp-vendors.yml
- group: build
  href: https://artifacts.apis.io/weclapp/packages/weclapp-packages.yml
  title: ''
  type: SDKs
  url: packages/weclapp-packages.yml
- group: build
  href: https://artifacts.apis.io/weclapp/packages/weclapp-packages.yml
  title: ''
  type: Packages
  url: packages/weclapp-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.weclapp.com/de/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weclapp.com/de/datenschutz/
- group: start
  title: ''
  type: Login
  url: https://www.weclapp.com/de/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://doc.weclapp.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weclapp
- group: company
  title: ''
  type: Blog
  url: https://www.weclapp.com/de/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weclapp.com/en/pricing/
- group: other
  href: https://artifacts.apis.io/weclapp/capabilities/weclapp-capability-edges.yml
  title: weclapp Business Capability Map
  type: CapabilityMap
  url: capabilities/weclapp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weclapp/agentic-access/weclapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weclapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weclapp/security/weclapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weclapp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weclapp/authentication/weclapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weclapp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weclapp
- group: company
  title: ''
  type: Website
  url: https://www.weclapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.weclapp.com/api/
- group: commercial
  href: https://artifacts.apis.io/weclapp/plans/weclapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weclapp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weclapp/rate-limits/weclapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weclapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weclapp/finops/weclapp-finops.yml
  title: ''
  type: FinOps
  url: finops/weclapp-finops.yml
created: '2026-07-12'
description: weclapp is a German cloud ERP / CRM / commerce platform for small and mid-sized businesses, combining CRM, sales, order management, accounting, inventory / warehouse management, purchasing, and e-commerce in one SaaS suite. Every weclapp tenant exposes a documented REST API at https://<tenant>.weclapp.com/webapp/api/v1/ with a live Swagger, covering 150+ business entities - parties (customers, suppliers, contacts, leads), articles, sales orders, quotations, sales invoices, shipments, purchase orders, warehouses, and more. Authentication is a per-user API token sent in the AuthenticationToken request header.
finops:
- has_sources: true
  method: generated
  name: weclapp Finops
  primary_unit: ''
  service_category: Business Applications
  slug: weclapp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weclapp.png
json_schemas:
- name: absenceType
  property_count: 12
  slug: weclapp-absence-type
- name: accountingTransaction
  property_count: 18
  slug: weclapp-accounting-transaction
- name: approvalGroup
  property_count: 7
  slug: weclapp-approval-group
- name: approvalRule
  property_count: 13
  slug: weclapp-approval-rule
- name: approval
  property_count: 13
  slug: weclapp-approval
- name: archivedEmail
  property_count: 13
  slug: weclapp-archived-email
- name: articleCategory
  property_count: 13
  slug: weclapp-article-category
- name: articleItemGroup
  property_count: 6
  slug: weclapp-article-item-group
- name: ArticleList
  property_count: 1
  slug: weclapp-article-list
- name: Article
  property_count: 9
  slug: weclapp-article
- name: articleSupplySource
  property_count: 24
  slug: weclapp-article-supply-source
- name: attendance
  property_count: 8
  slug: weclapp-attendance
- name: bankAccount
  property_count: 30
  slug: weclapp-bank-account
- name: bankTransaction
  property_count: 23
  slug: weclapp-bank-transaction
- name: batchBookingRecord
  property_count: 5
  slug: weclapp-batch-booking-record
- name: batchNumber
  property_count: 9
  slug: weclapp-batch-number
- name: blanketPurchaseOrder
  property_count: 55
  slug: weclapp-blanket-purchase-order
- name: blanketSalesOrder
  property_count: 59
  slug: weclapp-blanket-sales-order
- name: businessHolidays
  property_count: 7
  slug: weclapp-business-holidays
- name: calendarEvent
  property_count: 22
  slug: weclapp-calendar-event
- name: calendarImportResult
  property_count: 2
  slug: weclapp-calendar-import-result
- name: calendar
  property_count: 14
  slug: weclapp-calendar
- name: campaignParticipant
  property_count: 7
  slug: weclapp-campaign-participant
- name: campaign
  property_count: 17
  slug: weclapp-campaign
- name: cashAccount
  property_count: 12
  slug: weclapp-cash-account
- name: cashAccountSheet
  property_count: 12
  slug: weclapp-cash-account-sheet
- name: cashAccountTransaction
  property_count: 17
  slug: weclapp-cash-account-transaction
- name: comment
  property_count: 16
  slug: weclapp-comment
- name: commercialLanguage
  property_count: 6
  slug: weclapp-commercial-language
- name: contractAuthorizationUnit
  property_count: 7
  slug: weclapp-contract-authorization-unit
- name: contract
  property_count: 79
  slug: weclapp-contract
- name: contractType
  property_count: 8
  slug: weclapp-contract-type
- name: costCenter
  property_count: 8
  slug: weclapp-cost-center
- name: costType
  property_count: 5
  slug: weclapp-cost-type
- name: CountResult
  property_count: 1
  slug: weclapp-count-result
- name: crmEvent
  property_count: 19
  slug: weclapp-crm-event
- name: currency
  property_count: 6
  slug: weclapp-currency
- name: customAttributeDefinitionOrder
  property_count: 2
  slug: weclapp-custom-attribute-definition-order
- name: customAttributeDefinition
  property_count: 29
  slug: weclapp-custom-attribute-definition
- name: customAttribute
  property_count: 9
  slug: weclapp-custom-attribute
- name: customValue
  property_count: 8
  slug: weclapp-custom-value
- name: CustomerList
  property_count: 1
  slug: weclapp-customer-list
- name: Customer
  property_count: 10
  slug: weclapp-customer
- name: distributionChannelAccountingData
  property_count: 11
  slug: weclapp-distribution-channel-accounting-data
- name: document
  property_count: 11
  slug: weclapp-document
- name: employee
  property_count: 42
  slug: weclapp-employee
- name: entityReference
  property_count: 2
  slug: weclapp-entity-reference
- name: externalConnection
  property_count: 6
  slug: weclapp-external-connection
- name: fastProductionBookingResult
  property_count: 2
  slug: weclapp-fast-production-booking-result
- name: financialYear
  property_count: 9
  slug: weclapp-financial-year
- name: fulfillmentProvider
  property_count: 7
  slug: weclapp-fulfillment-provider
- name: helpdeskCustomerContactUser
  property_count: 12
  slug: weclapp-helpdesk-customer-contact-user
- name: helpdeskCustomerExternalUser
  property_count: 9
  slug: weclapp-helpdesk-customer-external-user
- name: helpdeskCustomerPortal
  property_count: 47
  slug: weclapp-helpdesk-customer-portal
- name: incomingBooking
  property_count: 18
  slug: weclapp-incoming-booking
- name: incomingGoods
  property_count: 40
  slug: weclapp-incoming-goods
- name: internalTransportReference
  property_count: 10
  slug: weclapp-internal-transport-reference
- name: inventoryGroup
  property_count: 5
  slug: weclapp-inventory-group
- name: inventoryItem
  property_count: 19
  slug: weclapp-inventory-item
- name: inventory
  property_count: 16
  slug: weclapp-inventory
- name: inventoryStatusHistory
  property_count: 3
  slug: weclapp-inventory-status-history
- name: inventoryStatusType
  property_count: 0
  slug: weclapp-inventory-status-type
- name: inventoryTransportReference
  property_count: 9
  slug: weclapp-inventory-transport-reference
- name: jobResult
  property_count: 3
  slug: weclapp-job-result
- name: ledgerAccount
  property_count: 10
  slug: weclapp-ledger-account
- name: loadingEquipmentIdentifier
  property_count: 7
  slug: weclapp-loading-equipment-identifier
- name: mailTemplate
  property_count: 13
  slug: weclapp-mail-template
- name: manufacturer
  property_count: 8
  slug: weclapp-manufacturer
- name: notification
  property_count: 10
  slug: weclapp-notification
- name: numberRange
  property_count: 5
  slug: weclapp-number-range
- name: numberRangeType
  property_count: 0
  slug: weclapp-number-range-type
- name: numberRangeValue
  property_count: 16
  slug: weclapp-number-range-value
- name: onlyId
  property_count: 1
  slug: weclapp-only-id
- name: opportunity
  property_count: 26
  slug: weclapp-opportunity
- name: party
  property_count: 138
  slug: weclapp-party
- name: paymentRunItem
  property_count: 17
  slug: weclapp-payment-run-item
- name: paymentRun
  property_count: 9
  slug: weclapp-payment-run
- name: performanceRecord
  property_count: 38
  slug: weclapp-performance-record
- name: pick
  property_count: 22
  slug: weclapp-pick
- name: priceCalculationParameter
  property_count: 13
  slug: weclapp-price-calculation-parameter
- name: productionOrder
  property_count: 23
  slug: weclapp-production-order
- name: productionWorkScheduleAssignment
  property_count: 10
  slug: weclapp-production-work-schedule-assignment
- name: productionWorkSchedule
  property_count: 9
  slug: weclapp-production-work-schedule
- name: projectOrderStatusPage
  property_count: 17
  slug: weclapp-project-order-status-page
- name: propertyTranslation
  property_count: 2
  slug: weclapp-property-translation
- name: propertyTranslationValue
  property_count: 2
  slug: weclapp-property-translation-value
- name: purchaseInvoice
  property_count: 75
  slug: weclapp-purchase-invoice
- name: purchaseOpenItem
  property_count: 14
  slug: weclapp-purchase-open-item
- name: PurchaseOrderList
  property_count: 1
  slug: weclapp-purchase-order-list
- name: purchaseOrderRequestPurchasePriceUpdateMode
  property_count: 0
  slug: weclapp-purchase-order-request-purchase-price-update-mode
- name: purchaseOrderRequest
  property_count: 31
  slug: weclapp-purchase-order-request
- name: PurchaseOrder
  property_count: 9
  slug: weclapp-purchase-order
- name: purchaseRequisition
  property_count: 22
  slug: weclapp-purchase-requisition
- name: QuotationList
  property_count: 1
  slug: weclapp-quotation-list
- name: Quotation
  property_count: 9
  slug: weclapp-quotation
- name: rebate
  property_count: 12
  slug: weclapp-rebate
- name: recordEmailingRule
  property_count: 25
  slug: weclapp-record-emailing-rule
- name: region
  property_count: 9
  slug: weclapp-region
- name: reminder
  property_count: 15
  slug: weclapp-reminder
- name: remotePrintJob
  property_count: 11
  slug: weclapp-remote-print-job
- name: salesChannel
  property_count: 2
  slug: weclapp-sales-channel
- name: salesChannelUsage
  property_count: 2
  slug: weclapp-sales-channel-usage
- name: SalesInvoiceList
  property_count: 1
  slug: weclapp-sales-invoice-list
- name: SalesInvoice
  property_count: 9
  slug: weclapp-sales-invoice
- name: salesOpenItem
  property_count: 14
  slug: weclapp-sales-open-item
- name: SalesOrderList
  property_count: 1
  slug: weclapp-sales-order-list
- name: SalesOrder
  property_count: 10
  slug: weclapp-sales-order
- name: salesStage
  property_count: 6
  slug: weclapp-sales-stage
- name: salesTeam
  property_count: 6
  slug: weclapp-sales-team
- name: sepaDirectDebitMandate
  property_count: 14
  slug: weclapp-sepa-direct-debit-mandate
- name: serialNumber
  property_count: 7
  slug: weclapp-serial-number
- name: serviceQuota
  property_count: 17
  slug: weclapp-service-quota
- name: shelf
  property_count: 8
  slug: weclapp-shelf
- name: ShipmentList
  property_count: 1
  slug: weclapp-shipment-list
- name: shipmentMethod
  property_count: 7
  slug: weclapp-shipment-method
- name: shipmentReturnDescription
  property_count: 8
  slug: weclapp-shipment-return-description
- name: Shipment
  property_count: 9
  slug: weclapp-shipment
- name: standaloneSalesPrice
  property_count: 16
  slug: weclapp-standalone-sales-price
- name: statusUpdateResult
  property_count: 2
  slug: weclapp-status-update-result
- name: successResponse
  property_count: 1
  slug: weclapp-success-response
- name: ticketShowActualWorkSetting
  property_count: 0
  slug: weclapp-ticket-show-actual-work-setting
- name: transportationOrder
  property_count: 17
  slug: weclapp-transportation-order
- name: validationErrorCodes
  property_count: 2
  slug: weclapp-validation-error-codes
- name: warehouseStockMovement
  property_count: 23
  slug: weclapp-warehouse-stock-movement
- name: warehouseStock
  property_count: 15
  slug: weclapp-warehouse-stock
jsonld:
- class_count: 120
  name: Weclapp Context
  property_count: 92
  slug: weclapp-context
layout: provider
modified: '2026-10-06'
name: weclapp
nav: Providers
network: true
overview: 'weclapp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 166 APIs, including Article API, Customer API, Purchase Order API, and 163 more. Tagged areas include ERP, CRM, Cloud ERP, Accounting, and Inventory.


  The weclapp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  weclapp''s developer surface includes changelog, engineering blog, pricing, authentication, documentation, and 27 more developer resources.'
plans:
- name: weclapp Plans Pricing
  plan_count: 15
  slug: weclapp-plans-pricing
- name: weclapp Price Estimates
  plan_count: 0
  slug: weclapp-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: weclapp Rate Limits
  slug: weclapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: weclapp API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 11
  slug: weclapp-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.29
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 40.1
    discoverability: 66.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 99.4
      total: 166
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weclapp/weclapp-2026-09-02T170543.png
security:
- kind: authentication
  name: weclapp Authentication
  slug: weclapp-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: weclapp Domain Security
  slug: weclapp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: weclapp-create-and-retrieve-customer
  slug: weclapp-create-and-retrieve-customer
  url: https://artifacts.apis.io/weclapp/skills/weclapp-create-and-retrieve-customer.md
- name: weclapp-create-and-retrieve-purchase-order
  slug: weclapp-create-and-retrieve-purchase-order
  url: https://artifacts.apis.io/weclapp/skills/weclapp-create-and-retrieve-purchase-order.md
- name: weclapp-create-and-retrieve-sales-invoice
  slug: weclapp-create-and-retrieve-sales-invoice
  url: https://artifacts.apis.io/weclapp/skills/weclapp-create-and-retrieve-sales-invoice.md
- name: weclapp-create-and-retrieve-sales-order
  slug: weclapp-create-and-retrieve-sales-order
  url: https://artifacts.apis.io/weclapp/skills/weclapp-create-and-retrieve-sales-order.md
- name: weclapp-create-and-retrieve-shipment
  slug: weclapp-create-and-retrieve-shipment
  url: https://artifacts.apis.io/weclapp/skills/weclapp-create-and-retrieve-shipment.md
slug: weclapp
tags:
- ERP
- CRM
- Cloud ERP
- Accounting
- Inventory
- Commerce
- Germany
- Order Management
- Business Software
- Software-as-a-Service
website: https://www.weclapp.com/
---
