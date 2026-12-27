---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: SAP Sales and Distribution (SD) Agentic Access
  operation_count: 118
  slug: sap-sales-and-distribution-sd-agentic-access
  summary_line: 118 operations · 52 acting
api_count: 17
apis:
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on billing document header (A_BillingDocument)
  name: SAP Sales and Distribution (SD) Billing Document API
  phrasing_intents:
  - id: listBillingDocuments
    intent: List billing documents
    question: Which invoices and credit memos have been issued this month?
  - id: getBillingDocument
    intent: Get a billing document
    question: What are the items, partners and pricing on a specific billing document?
  - id: cancelBillingDocument
    intent: Cancel a billing document
    question: How do I reverse an invoice that was issued by mistake?
  - id: getBillingDocumentPDF
    intent: Download a billing document as PDF
    question: Can I download an invoice as a PDF for the customer?
  phrasing_ops: 4
  slug: sap-sales-and-distribution-sd-billing-document-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on billing document items (A_BillingDocumentItem)
  name: SAP Sales and Distribution (SD) Billing Document Item API
  phrasing_intents:
  - id: listBillingDocumentItems
    intent: List items on a billing document
    question: What line items make up a billing document?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-billing-document-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on billing document partners (A_BillingDocumentPartner)
  name: SAP Sales and Distribution (SD) Billing Document Partner API
  phrasing_intents:
  - id: listBillingDocumentPartners
    intent: List partners on a billing document
    question: Who are the business partners on a billing document?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-billing-document-partner-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on business partner addresses (A_BusinessPartnerAddress)
  name: SAP Sales and Distribution (SD) Business Partner Address API
  phrasing_intents:
  - id: listBusinessPartnerAddresses
    intent: List addresses for a business partner
    question: What addresses are on file for a customer?
  - id: createBusinessPartnerAddress
    intent: Add an address to a business partner
    question: How do I add a new address to a customer?
  phrasing_ops: 2
  slug: sap-sales-and-distribution-sd-business-partner-address-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on business partner header entity (A_BusinessPartner)
  name: SAP Sales and Distribution (SD) Business Partner API
  phrasing_intents:
  - id: listBusinessPartners
    intent: List business partners
    question: Which customers are set up as business partners in S/4HANA?
  - id: createBusinessPartner
    intent: Create a business partner
    question: How do I add a new customer as a business partner?
  - id: getBusinessPartner
    intent: Get a business partner
    question: What are the details of one business partner?
  - id: updateBusinessPartner
    intent: Update a business partner
    question: How do I change a customer's name or block them?
  phrasing_ops: 4
  slug: sap-sales-and-distribution-sd-business-partner-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on condition record validity (A_SlsPrcgCndnRecdValidity)
  name: SAP Sales and Distribution (SD) Condition Record Validity API
  phrasing_intents:
  - id: listConditionRecordValidities
    intent: List validity periods of pricing condition records
    question: Which time ranges and key combinations are set on my pricing condition records?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-condition-record-validity-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on credit management accounts
  name: SAP Sales and Distribution (SD) Credit Account API
  phrasing_intents:
  - id: listCreditAccounts
    intent: List credit management accounts
    question: Which customers have credit management accounts set up?
  - id: getCreditAccount
    intent: Get a credit management account
    question: What credit rating and risk class does a customer have?
  - id: updateCreditAccount
    intent: Update a credit management account
    question: How do I raise a customer's credit risk class?
  phrasing_ops: 3
  slug: sap-sales-and-distribution-sd-credit-account-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on credit exposure data
  name: SAP Sales and Distribution (SD) Credit Exposure API
  phrasing_intents:
  - id: getCreditExposure
    intent: Get a business partner's credit exposure
    question: How much credit is a customer currently using?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-credit-exposure-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer credit limits
  name: SAP Sales and Distribution (SD) Credit Limit API
  phrasing_intents:
  - id: listCreditLimits
    intent: List credit limits across credit control areas
    question: What credit limits are set for my customers across credit segments?
  - id: getCreditLimit
    intent: Get one customer's credit limit
    question: What is the credit limit for a specific business partner and credit segment?
  - id: updateCreditLimit
    intent: Change a customer's credit limit
    question: How do I raise a customer's credit limit?
  phrasing_ops: 3
  slug: sap-sales-and-distribution-sd-credit-limit-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on credit memo request header (A_CreditMemoRequest)
  name: SAP Sales and Distribution (SD) Credit Memo Request API
  phrasing_intents:
  - id: listCreditMemoRequests
    intent: List credit memo requests
    question: Which credit memo requests have been raised for returns or pricing adjustments?
  - id: createCreditMemoRequest
    intent: Create a credit memo request
    question: How do I raise a credit memo request for a customer return?
  - id: getCreditMemoRequest
    intent: Get a credit memo request
    question: What items and partners are on a specific credit memo request?
  - id: updateCreditMemoRequest
    intent: Update a credit memo request
    question: Can I change the billing block reason on an existing credit memo request?
  - id: deleteCreditMemoRequest
    intent: Delete a credit memo request
    question: How do I delete a credit memo request I raised by mistake?
  - id: acceptCreditMemoApprovalRequest
    intent: Approve a credit memo request
    question: How do I approve a credit memo request that needs authorization?
  - id: rejectCreditMemoApprovalRequest
    intent: Reject a credit memo request approval
    question: Can I decline an authorization request for a credit memo request?
  phrasing_ops: 7
  slug: sap-sales-and-distribution-sd-credit-memo-request-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on credit memo request items (A_CreditMemoReqItem)
  name: SAP Sales and Distribution (SD) Credit Memo Request Item API
  phrasing_intents:
  - id: listCreditMemoRequestItems
    intent: List items of a credit memo request
    question: What line items are on a credit memo request?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-credit-memo-request-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer-specific data (A_Customer)
  name: SAP Sales and Distribution (SD) Customer API
  phrasing_intents:
  - id: getCustomer
    intent: Get a customer's master data
    question: What payment terms and delivery priority does a customer have?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-customer-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer material info records (A_CustomerMaterial)
  name: SAP Sales and Distribution (SD) Customer Material API
  phrasing_intents:
  - id: listCustomerMaterials
    intent: List customer material records
    question: Which customer material records exist for a customer?
  - id: createCustomerMaterial
    intent: Link a customer part number to an internal material
    question: How do I map a customer's part number to an SAP material?
  - id: getCustomerMaterial
    intent: Get one customer material record
    question: What customer material record exists for a customer and material?
  - id: updateCustomerMaterial
    intent: Update a customer material record
    question: Can I change the delivery priority on an existing customer material record?
  - id: deleteCustomerMaterial
    intent: Delete a customer material record
    question: How do I remove a customer material link?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-customer-material-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer return header (A_CustomerReturn)
  name: SAP Sales and Distribution (SD) Customer Return API
  phrasing_intents:
  - id: listCustomerReturns
    intent: List customer returns
    question: Which customer returns have been processed?
  - id: createCustomerReturn
    intent: Create a customer return
    question: How do I create a return for goods a customer sent back?
  - id: getCustomerReturn
    intent: Get a customer return
    question: What are the details of one customer return?
  - id: updateCustomerReturn
    intent: Update a customer return
    question: Can I change the reason on an existing customer return?
  - id: deleteCustomerReturn
    intent: Delete a customer return
    question: How do I delete a customer return I created by mistake?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-customer-return-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer return items (A_CustomerReturnItem)
  name: SAP Sales and Distribution (SD) Customer Return Item API
  phrasing_intents:
  - id: listCustomerReturnItems
    intent: List items on a customer return
    question: What line items are on a customer return?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-customer-return-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer sales area data (A_CustomerSalesArea)
  name: SAP Sales and Distribution (SD) Customer Sales Area API
  phrasing_intents:
  - id: getCustomerSalesArea
    intent: Get a customer's sales area data
    question: What pricing and shipping info does a customer have in a sales organization?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-customer-sales-area-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on debit memo request header (A_DebitMemoRequest)
  name: SAP Sales and Distribution (SD) Debit Memo Request API
  phrasing_intents:
  - id: listDebitMemoRequests
    intent: List debit memo requests
    question: Which debit memo requests have been issued to a customer?
  - id: createDebitMemoRequest
    intent: Create a debit memo request
    question: How do I bill a customer for an undercharge with a debit memo request?
  - id: getDebitMemoRequest
    intent: Get a debit memo request
    question: What items and pricing are on a specific debit memo request?
  - id: updateDebitMemoRequest
    intent: Update a debit memo request
    question: Can I change the billing block reason on an existing debit memo request?
  - id: deleteDebitMemoRequest
    intent: Delete a debit memo request
    question: How do I cancel a debit memo request before it is sent?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-debit-memo-request-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on debit memo request items (A_DebitMemoReqItem)
  name: SAP Sales and Distribution (SD) Debit Memo Request Item API
  phrasing_intents:
  - id: listDebitMemoRequestItems
    intent: List items of a debit memo request
    question: What line items make up a debit memo request?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-debit-memo-request-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on inbound delivery header (A_InbDeliveryHeader)
  name: SAP Sales and Distribution (SD) Inbound Delivery Header API
  phrasing_intents:
  - id: listInboundDeliveries
    intent: List inbound deliveries
    question: Which inbound deliveries have been received in the warehouse?
  - id: createInboundDelivery
    intent: Create an inbound delivery
    question: How do I record goods received from a vendor as an inbound delivery?
  - id: getInboundDelivery
    intent: Get an inbound delivery
    question: What are the details of one inbound delivery?
  - id: updateInboundDelivery
    intent: Update an inbound delivery
    question: Can I change the delivery date on an inbound delivery?
  - id: deleteInboundDelivery
    intent: Delete an inbound delivery
    question: How do I cancel an inbound delivery that was created by mistake?
  - id: postGoodsReceipt
    intent: Post a goods receipt for an inbound delivery
    question: How do I record that goods were actually received against an inbound delivery?
  phrasing_ops: 6
  slug: sap-sales-and-distribution-sd-inbound-delivery-header-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on inbound delivery items (A_InbDeliveryItem)
  name: SAP Sales and Distribution (SD) Inbound Delivery Item API
  phrasing_intents:
  - id: listInboundDeliveryItems
    intent: List items of an inbound delivery
    question: Which goods were received in a particular inbound delivery?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-inbound-delivery-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on outbound delivery header (A_OutbDeliveryHeader)
  name: SAP Sales and Distribution (SD) Outbound Delivery Header API
  phrasing_intents:
  - id: listOutboundDeliveries
    intent: List outbound deliveries
    question: Which outbound deliveries have been created for a sales order?
  - id: createOutboundDelivery
    intent: Create an outbound delivery
    question: How do I create an outbound delivery from a sales order?
  - id: getOutboundDelivery
    intent: Get an outbound delivery
    question: What are the details of a specific outbound delivery?
  - id: updateOutboundDelivery
    intent: Update an outbound delivery
    question: Can I change the delivery date or priority on an existing delivery?
  - id: deleteOutboundDelivery
    intent: Delete an outbound delivery
    question: How do I delete an outbound delivery document?
  - id: postGoodsIssue
    intent: Post a goods issue for a delivery
    question: How do I post a goods issue for an outbound delivery?
  - id: reverseGoodsIssue
    intent: Reverse a goods issue
    question: Can I undo a goods issue I posted by mistake?
  phrasing_ops: 7
  slug: sap-sales-and-distribution-sd-outbound-delivery-header-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on outbound delivery items (A_OutbDeliveryItem)
  name: SAP Sales and Distribution (SD) Outbound Delivery Item API
  phrasing_intents:
  - id: listOutboundDeliveryItems
    intent: List items of an outbound delivery
    question: Which line items are on a particular outbound delivery?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-outbound-delivery-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on outbound delivery partners (A_OutbDeliveryPartner)
  name: SAP Sales and Distribution (SD) Outbound Delivery Partner API
  phrasing_intents:
  - id: listOutboundDeliveryPartners
    intent: List partners on an outbound delivery
    question: Which business partners are attached to a delivery?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-outbound-delivery-partner-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on pricing condition records (A_SlsPrcgConditionRecord)
  name: SAP Sales and Distribution (SD) Pricing Condition Record API
  phrasing_intents:
  - id: listPricingConditionRecords
    intent: List pricing condition records
    question: Which price lists, discounts or freight conditions are set up for a material?
  - id: createPricingConditionRecord
    intent: Create a pricing condition record
    question: How do I add a discount or surcharge to a material for a customer?
  - id: getPricingConditionRecord
    intent: Get a pricing condition record
    question: What rate and validity does a specific pricing condition record have?
  - id: updatePricingConditionRecord
    intent: Update a pricing condition record
    question: Can I change the rate on an existing pricing condition record?
  - id: deletePricingConditionRecord
    intent: Delete a pricing condition record
    question: How do I remove an outdated pricing condition record?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-pricing-condition-record-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on product/material master header (A_Product)
  name: SAP Sales and Distribution (SD) Product API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: Which materials are in the material master?
  - id: createProduct
    intent: Create a product
    question: How do I add a new material to the master data?
  - id: getProduct
    intent: Get a product
    question: What is the description and sales data for a material?
  - id: updateProduct
    intent: Update a product
    question: How do I change the weight of an existing material?
  phrasing_ops: 4
  slug: sap-sales-and-distribution-sd-product-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on product descriptions (A_ProductDescription)
  name: SAP Sales and Distribution (SD) Product Description API
  phrasing_intents:
  - id: listProductDescriptions
    intent: Get a product's descriptions
    question: What descriptions exist for a material?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-product-description-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on product plant data (A_ProductPlant)
  name: SAP Sales and Distribution (SD) Product Plant API
  phrasing_intents:
  - id: listProductPlants
    intent: Get plant data for a product
    question: Which plants does a product exist in, and what are their MRP settings?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-product-plant-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on product sales and delivery data
  name: SAP Sales and Distribution (SD) Product Sales Delivery API
  phrasing_intents:
  - id: getProductSalesDelivery
    intent: Get a product's sales and delivery data
    question: Which plant delivers a material to a sales organization?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-product-sales-delivery-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer returns delivery header
  name: SAP Sales and Distribution (SD) Returns Delivery Header API
  phrasing_intents:
  - id: listReturnsDeliveries
    intent: List customer returns deliveries
    question: Which customer returns deliveries have been posted?
  - id: getReturnsDelivery
    intent: Get a customer returns delivery
    question: What are the details of one customer returns delivery?
  - id: updateReturnsDelivery
    intent: Update a customer returns delivery
    question: Can I change the delivery date on a customer returns delivery?
  - id: postGoodsReceipt
    intent: Post goods receipt for a returns delivery
    question: How do I record returned goods as received in inventory?
  phrasing_ops: 4
  slug: sap-sales-and-distribution-sd-returns-delivery-header-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on customer returns delivery items
  name: SAP Sales and Distribution (SD) Returns Delivery Item API
  phrasing_intents:
  - id: listReturnsDeliveryItems
    intent: List items of a returns delivery
    question: Which items are on a customer returns delivery?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-returns-delivery-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales contract header (A_SalesContract)
  name: SAP Sales and Distribution (SD) Sales Contract API
  phrasing_intents:
  - id: listSalesContracts
    intent: List sales contracts
    question: Which sales contracts exist in my S/4HANA system?
  - id: createSalesContract
    intent: Create a sales contract
    question: How do I create a quantity or value contract for a customer?
  - id: getSalesContract
    intent: Get a sales contract
    question: What are the details of one sales contract?
  - id: updateSalesContract
    intent: Update a sales contract
    question: Can I change the validity end date of an existing contract?
  - id: deleteSalesContract
    intent: Delete a sales contract
    question: How do I delete a sales contract?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-sales-contract-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales contract items (A_SalesContractItem)
  name: SAP Sales and Distribution (SD) Sales Contract Item API
  phrasing_intents:
  - id: listSalesContractItems
    intent: List items of a sales contract
    question: What line items are on a sales contract?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-contract-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales inquiry header (A_SalesInquiry)
  name: SAP Sales and Distribution (SD) Sales Inquiry API
  phrasing_intents:
  - id: listSalesInquiries
    intent: List sales inquiries
    question: Which sales inquiries have been created for a customer?
  - id: createSalesInquiry
    intent: Create a sales inquiry
    question: How do I record a customer's interest in a product before a quotation?
  - id: getSalesInquiry
    intent: Get a sales inquiry
    question: What are the details of one sales inquiry?
  - id: updateSalesInquiry
    intent: Update a sales inquiry
    question: Can I change the purchase order reference on an inquiry?
  - id: deleteSalesInquiry
    intent: Delete a sales inquiry
    question: How do I remove a sales inquiry?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-sales-inquiry-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales inquiry items (A_SalesInquiryItem)
  name: SAP Sales and Distribution (SD) Sales Inquiry Item API
  phrasing_intents:
  - id: listSalesInquiryItems
    intent: List items of a sales inquiry
    question: What products are included in a customer's sales inquiry?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-inquiry-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales order header entity (A_SalesOrder)
  name: SAP Sales and Distribution (SD) Sales Order Header API
  phrasing_intents:
  - id: listSalesOrders
    intent: List sales orders
    question: Which sales orders have been created in S/4HANA?
  - id: createSalesOrder
    intent: Create a sales order
    question: How do I create a new sales order with items and partners in one request?
  - id: getSalesOrder
    intent: Get a sales order
    question: What are the items and partners on a specific sales order?
  - id: updateSalesOrder
    intent: Update a sales order
    question: Can I change the requested delivery date on an existing sales order?
  - id: deleteSalesOrder
    intent: Delete a sales order
    question: How do I delete a sales order that was created by mistake?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-sales-order-header-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales order item entity (A_SalesOrderItem)
  name: SAP Sales and Distribution (SD) Sales Order Item API
  phrasing_intents:
  - id: listSalesOrderItems
    intent: List items on a sales order
    question: What line items are on a particular sales order?
  - id: getSalesOrderItem
    intent: Get one sales order item
    question: How do I read a single line item on a sales order?
  - id: updateSalesOrderItem
    intent: Update a sales order item
    question: How do I change the quantity or plant on an order line?
  - id: deleteSalesOrderItem
    intent: Delete a sales order item
    question: How do I remove a line item from a sales order?
  phrasing_ops: 4
  slug: sap-sales-and-distribution-sd-sales-order-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales order header partner entity (A_SalesOrderHeaderPartner)
  name: SAP Sales and Distribution (SD) Sales Order Partner API
  phrasing_intents:
  - id: listSalesOrderPartners
    intent: List partners on a sales order
    question: Who are the sold-to, ship-to, bill-to and payer partners on a sales order?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-order-partner-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales order pricing elements (A_SalesOrderHeaderPrElement)
  name: SAP Sales and Distribution (SD) Sales Order Pricing Element API
  phrasing_intents:
  - id: listSalesOrderPricingElements
    intent: List pricing elements on a sales order
    question: What pricing conditions apply to a sales order?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-order-pricing-element-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales order schedule lines (A_SalesOrderScheduleLine)
  name: SAP Sales and Distribution (SD) Sales Order Schedule Line API
  phrasing_intents:
  - id: getSalesOrderScheduleLine
    intent: Get one schedule line on a sales order
    question: What is the delivery date and quantity for one schedule line on a sales order?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-order-schedule-line-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales order text elements (A_SalesOrderText)
  name: SAP Sales and Distribution (SD) Sales Order Text API
  phrasing_intents:
  - id: listSalesOrderTexts
    intent: Get texts attached to a sales order
    question: What notes or text lines are attached to a sales order?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-order-text-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales quotation header (A_SalesQuotation)
  name: SAP Sales and Distribution (SD) Sales Quotation API
  phrasing_intents:
  - id: listSalesQuotations
    intent: List sales quotations
    question: Which sales quotations exist in our S/4HANA system?
  - id: createSalesQuotation
    intent: Create a sales quotation
    question: How do I create a new sales quotation for a customer?
  - id: getSalesQuotation
    intent: Get a sales quotation
    question: What are the details of one sales quotation?
  - id: updateSalesQuotation
    intent: Update a sales quotation
    question: Can I change the requested delivery date on an existing quotation?
  - id: deleteSalesQuotation
    intent: Delete a sales quotation
    question: How do I delete a quotation that was sent by mistake?
  phrasing_ops: 5
  slug: sap-sales-and-distribution-sd-sales-quotation-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales quotation items (A_SalesQuotationItem)
  name: SAP Sales and Distribution (SD) Sales Quotation Item API
  phrasing_intents:
  - id: listSalesQuotationItems
    intent: List the items of a sales quotation
    question: What line items are on a sales quotation?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-quotation-item-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on sales quotation partners (A_SalesQuotationPartner)
  name: SAP Sales and Distribution (SD) Sales Quotation Partner API
  phrasing_intents:
  - id: listSalesQuotationPartners
    intent: List partners on a sales quotation
    question: Which business partners are attached to a sales quotation?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-sales-quotation-partner-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on delivery schedule lines
  name: SAP Sales and Distribution (SD) Schedule Line API
  phrasing_intents:
  - id: listScheduleLines
    intent: List delivery schedule lines
    question: What delivery schedule lines exist across my scheduling agreements?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-schedule-line-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on scheduling agreement header
  name: SAP Sales and Distribution (SD) Scheduling Agreement API
  phrasing_intents:
  - id: listSchedulingAgreements
    intent: List scheduling agreements
    question: Which scheduling agreements exist for a customer?
  - id: createSchedulingAgreement
    intent: Create a scheduling agreement
    question: How do I set up a recurring delivery schedule with a customer?
  - id: getSchedulingAgreement
    intent: Get a scheduling agreement
    question: What are the details of a scheduling agreement?
  - id: updateSchedulingAgreement
    intent: Change a scheduling agreement
    question: Can I extend the validity date of an existing scheduling agreement?
  phrasing_ops: 4
  slug: sap-sales-and-distribution-sd-scheduling-agreement-api
- baseURL: https://sandbox.api.sap.com/s4hanacloud/sap/opu/odata/sap/API_SALES_ORDER_SRV
  baseurl_source: declared
  description: Operations on scheduling agreement items
  name: SAP Sales and Distribution (SD) Scheduling Agreement Item API
  phrasing_intents:
  - id: listSchedulingAgreementItems
    intent: List items of a scheduling agreement
    question: What materials and quantities are on a scheduling agreement?
  phrasing_ops: 1
  slug: sap-sales-and-distribution-sd-scheduling-agreement-item-api
arazzos:
- description: Read a billing document, list its items and partners, then optionally cancel it.
  name: SAP SD Billing Review and Cancel
  slug: sap-sales-and-distribution-sd-billing-review-and-cancel-workflow
- description: Create a sales contract, read it, list its items, then release a sales order from it.
  name: SAP SD Contract Release Order
  slug: sap-sales-and-distribution-sd-contract-release-order-workflow
- description: Read a customer's credit account, then its credit limit and credit exposure.
  name: SAP SD Credit Check
  slug: sap-sales-and-distribution-sd-credit-check-workflow
- description: Create a credit memo request, read it, then accept or reject its approval by amount.
  name: SAP SD Credit Memo Approval
  slug: sap-sales-and-distribution-sd-credit-memo-approval-workflow
- description: Verify a customer and its sales area, then create a sales order for it.
  name: SAP SD Customer Lookup to Order
  slug: sap-sales-and-distribution-sd-customer-lookup-to-order-workflow
- description: Create a customer-material info record, read it back, then list customer materials.
  name: SAP SD Customer Material Setup
  slug: sap-sales-and-distribution-sd-customer-material-setup-workflow
- description: Create a business partner, read it, add an address, then list its addresses.
  name: SAP SD Customer Onboarding
  slug: sap-sales-and-distribution-sd-customer-onboarding-workflow
- description: Create a customer return referencing an order, read it, and list its items.
  name: SAP SD Customer Return Intake
  slug: sap-sales-and-distribution-sd-customer-return-intake-workflow
- description: Create a debit memo request, read it back, then list its items.
  name: SAP SD Debit Memo Intake
  slug: sap-sales-and-distribution-sd-debit-memo-intake-workflow
- description: Create an outbound delivery, verify it, list its items, then post goods issue.
  name: SAP SD Deliver and Post Goods Issue
  slug: sap-sales-and-distribution-sd-deliver-and-post-goods-issue-workflow
- description: Create an inbound delivery, read it, list its items, then post goods receipt.
  name: SAP SD Inbound Delivery Receipt
  slug: sap-sales-and-distribution-sd-inbound-delivery-receipt-workflow
- description: Create a sales inquiry, read it, list its items, then create a quotation from it.
  name: SAP SD Inquiry to Quotation
  slug: sap-sales-and-distribution-sd-inquiry-to-quotation-workflow
- description: Create a product, read it back, list its plants, and read its sales/delivery view.
  name: SAP SD Material Onboarding
  slug: sap-sales-and-distribution-sd-material-onboarding-workflow
- description: Create a sales order, confirm it, then create an outbound delivery for it.
  name: SAP SD Order to Delivery
  slug: sap-sales-and-distribution-sd-order-to-delivery-workflow
- description: Create a pricing condition record, read it back, then list its validity periods.
  name: SAP SD Pricing Setup
  slug: sap-sales-and-distribution-sd-pricing-setup-workflow
- description: Create a sales quotation, read it, list its items, then create a sales order from it.
  name: SAP SD Quotation to Order
  slug: sap-sales-and-distribution-sd-quotation-to-order-workflow
- description: Read a returns delivery, list its items, then post goods receipt for it.
  name: SAP SD Returns Goods Receipt
  slug: sap-sales-and-distribution-sd-returns-goods-receipt-workflow
artifact_total: 259
collections:
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Billing Document API
  slug: postman-sap-sd-billing-document
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Credit Management API
  slug: postman-sap-sd-credit-management
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Credit Memo Request API
  slug: postman-sap-sd-credit-memo-request
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Customer Master Data (Business Partner) API
  slug: postman-sap-sd-customer-master-data
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Customer Material API
  slug: postman-sap-sd-customer-material
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Customer Return API
  slug: postman-sap-sd-customer-return
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Customer Returns Delivery API
  slug: postman-sap-sd-customer-returns-delivery
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Debit Memo Request API
  slug: postman-sap-sd-debit-memo-request
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Inbound Delivery API
  slug: postman-sap-sd-inbound-delivery
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Material Master (Product) API
  slug: postman-sap-sd-material-master
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Outbound Delivery API
  slug: postman-sap-sd-outbound-delivery
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Pricing Condition Record API
  slug: postman-sap-sd-pricing
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Sales Contract API
  slug: postman-sap-sd-sales-contract
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Sales Inquiry API
  slug: postman-sap-sd-sales-inquiry
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Sales Order API
  slug: postman-sap-sd-sales-order
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Sales Quotation API
  slug: postman-sap-sd-sales-quotation
- collection_type: postman
  name: SAP Sales and Distribution (SD) SAP Sales Scheduling Agreement API
  slug: postman-sap-sd-sales-scheduling-agreement
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document API
  slug: open-sap-sales-and-distribution-sd-billing-document-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Billing Document Item API
  slug: open-sap-sales-and-distribution-sd-billing-document-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Billing Document Partner API
  slug: open-sap-sales-and-distribution-sd-billing-document-partner-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Business Partner Address API
  slug: open-sap-sales-and-distribution-sd-business-partner-address-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Business Partner API
  slug: open-sap-sales-and-distribution-sd-business-partner-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Condition Record Validity API
  slug: open-sap-sales-and-distribution-sd-condition-record-validity-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Credit Account API
  slug: open-sap-sales-and-distribution-sd-credit-account-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Credit Exposure API
  slug: open-sap-sales-and-distribution-sd-credit-exposure-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Credit Limit API
  slug: open-sap-sales-and-distribution-sd-credit-limit-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Credit Memo Request API
  slug: open-sap-sales-and-distribution-sd-credit-memo-request-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Credit Memo Request Item API
  slug: open-sap-sales-and-distribution-sd-credit-memo-request-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Customer API
  slug: open-sap-sales-and-distribution-sd-customer-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Customer Material API
  slug: open-sap-sales-and-distribution-sd-customer-material-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Customer Return API
  slug: open-sap-sales-and-distribution-sd-customer-return-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Customer Return Item API
  slug: open-sap-sales-and-distribution-sd-customer-return-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Customer Sales Area API
  slug: open-sap-sales-and-distribution-sd-customer-sales-area-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Debit Memo Request API
  slug: open-sap-sales-and-distribution-sd-debit-memo-request-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Debit Memo Request Item API
  slug: open-sap-sales-and-distribution-sd-debit-memo-request-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Inbound Delivery Header API
  slug: open-sap-sales-and-distribution-sd-inbound-delivery-header-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Inbound Delivery Item API
  slug: open-sap-sales-and-distribution-sd-inbound-delivery-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Outbound Delivery Header API
  slug: open-sap-sales-and-distribution-sd-outbound-delivery-header-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Outbound Delivery Item API
  slug: open-sap-sales-and-distribution-sd-outbound-delivery-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Outbound Delivery Partner API
  slug: open-sap-sales-and-distribution-sd-outbound-delivery-partner-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Pricing Condition Record API
  slug: open-sap-sales-and-distribution-sd-pricing-condition-record-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Product API
  slug: open-sap-sales-and-distribution-sd-product-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Product Description API
  slug: open-sap-sales-and-distribution-sd-product-description-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Product Plant API
  slug: open-sap-sales-and-distribution-sd-product-plant-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Product Sales Delivery API
  slug: open-sap-sales-and-distribution-sd-product-sales-delivery-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Returns Delivery Header API
  slug: open-sap-sales-and-distribution-sd-returns-delivery-header-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Returns Delivery Item API
  slug: open-sap-sales-and-distribution-sd-returns-delivery-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Contract API
  slug: open-sap-sales-and-distribution-sd-sales-contract-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Contract Item API
  slug: open-sap-sales-and-distribution-sd-sales-contract-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Inquiry API
  slug: open-sap-sales-and-distribution-sd-sales-inquiry-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Inquiry Item API
  slug: open-sap-sales-and-distribution-sd-sales-inquiry-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Order Header API
  slug: open-sap-sales-and-distribution-sd-sales-order-header-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Order Item API
  slug: open-sap-sales-and-distribution-sd-sales-order-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Order Partner API
  slug: open-sap-sales-and-distribution-sd-sales-order-partner-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Order Pricing Element API
  slug: open-sap-sales-and-distribution-sd-sales-order-pricing-element-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Order Schedule Line API
  slug: open-sap-sales-and-distribution-sd-sales-order-schedule-line-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Order Text API
  slug: open-sap-sales-and-distribution-sd-sales-order-text-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Quotation API
  slug: open-sap-sales-and-distribution-sd-sales-quotation-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Quotation Item API
  slug: open-sap-sales-and-distribution-sd-sales-quotation-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Sales Quotation Partner API
  slug: open-sap-sales-and-distribution-sd-sales-quotation-partner-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Schedule Line API
  slug: open-sap-sales-and-distribution-sd-schedule-line-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Scheduling Agreement API
  slug: open-sap-sales-and-distribution-sd-scheduling-agreement-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document Scheduling Agreement Item API
  slug: open-sap-sales-and-distribution-sd-scheduling-agreement-item-api
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Billing Document API
  slug: open-sap-sd-billing-document
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Credit Management API
  slug: open-sap-sd-credit-management
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Credit Memo Request API
  slug: open-sap-sd-credit-memo-request
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Customer Master Data (Business Partner) API
  slug: open-sap-sd-customer-master-data
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Customer Material API
  slug: open-sap-sd-customer-material
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Customer Return API
  slug: open-sap-sd-customer-return
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Customer Returns Delivery API
  slug: open-sap-sd-customer-returns-delivery
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Debit Memo Request API
  slug: open-sap-sd-debit-memo-request
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Inbound Delivery API
  slug: open-sap-sd-inbound-delivery
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Material Master (Product) API
  slug: open-sap-sd-material-master
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Outbound Delivery API
  slug: open-sap-sd-outbound-delivery
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Pricing Condition Record API
  slug: open-sap-sd-pricing
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Sales Contract API
  slug: open-sap-sd-sales-contract
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Sales Inquiry API
  slug: open-sap-sd-sales-inquiry
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Sales Order API
  slug: open-sap-sd-sales-order
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Sales Quotation API
  slug: open-sap-sd-sales-quotation
- collection_type: open
  name: SAP Sales and Distribution (SD) SAP Sales Scheduling Agreement API
  slug: open-sap-sd-sales-scheduling-agreement
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/f77dde055ecb4541b57787d362c46a36/2962fce53eef47b4b3a8e6c945adafbe.html?locale=en-US&state=PRODUCTION&version=1.0
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/rules/sap-sd-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-sd-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/rules/sap-sales-and-distribution-sd-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-sales-and-distribution-sd-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/rules/sap-sales-and-distribution-sd-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-sales-and-distribution-sd-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/json-ld/sap-sales-and-distribution-sd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-sales-and-distribution-sd-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/vocabulary/sap-sales-and-distribution-sd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-sales-and-distribution-sd-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/data-model/sap-sales-and-distribution-sd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-sales-and-distribution-sd-data-model.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/conventions/sap-sales-and-distribution-sd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sap-sales-and-distribution-sd-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/security/sap-sales-and-distribution-sd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-sales-and-distribution-sd-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/errors/sap-sales-and-distribution-sd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-sales-and-distribution-sd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/conformance/sap-sales-and-distribution-sd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-sales-and-distribution-sd-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/llms/sap-sales-and-distribution-sd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-sales-and-distribution-sd-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/a2a/sap-sales-and-distribution-sd-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-sales-and-distribution-sd-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-accounts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sales-and-distribution-sd-accounts-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/well-known/sap-sales-and-distribution-sd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-sales-and-distribution-sd-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/hosts/sap-sales-and-distribution-sd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-sales-and-distribution-sd-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/vendors/sap-sales-and-distribution-sd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-sales-and-distribution-sd-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/plans/sap-sales-and-distribution-sd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-sales-and-distribution-sd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/rate-limits/sap-sales-and-distribution-sd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-sales-and-distribution-sd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/finops/sap-sales-and-distribution-sd-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-sales-and-distribution-sd-finops.yml
- group: other
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/capabilities/sap-sales-and-distribution-sd-capability-edges.yml
  title: SAP Sales and Distribution (SD) Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-sales-and-distribution-sd-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/agentic-access/sap-sales-and-distribution-sd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-sales-and-distribution-sd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/security/sap-sales-and-distribution-sd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-sales-and-distribution-sd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/security/sap-sales-and-distribution-sd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-sales-and-distribution-sd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/authentication/sap-sales-and-distribution-sd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-sales-and-distribution-sd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/scopes/sap-sales-and-distribution-sd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-sales-and-distribution-sd-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-sales-and-distribution-sd/overview
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-billing-review-and-cancel-workflow.yml
  title: SAP SD Billing Review and Cancel
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-billing-review-and-cancel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-contract-release-order-workflow.yml
  title: SAP SD Contract Release Order
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-contract-release-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-credit-check-workflow.yml
  title: SAP SD Credit Check
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-credit-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-credit-memo-approval-workflow.yml
  title: SAP SD Credit Memo Approval
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-credit-memo-approval-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-customer-lookup-to-order-workflow.yml
  title: SAP SD Customer Lookup to Order
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-customer-lookup-to-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-customer-material-setup-workflow.yml
  title: SAP SD Customer Material Setup
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-customer-material-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-customer-onboarding-workflow.yml
  title: SAP SD Customer Onboarding
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-customer-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-customer-return-intake-workflow.yml
  title: SAP SD Customer Return Intake
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-customer-return-intake-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-debit-memo-intake-workflow.yml
  title: SAP SD Debit Memo Intake
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-debit-memo-intake-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-deliver-and-post-goods-issue-workflow.yml
  title: SAP SD Deliver and Post Goods Issue
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-deliver-and-post-goods-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-inbound-delivery-receipt-workflow.yml
  title: SAP SD Inbound Delivery Receipt
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-inbound-delivery-receipt-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-inquiry-to-quotation-workflow.yml
  title: SAP SD Inquiry to Quotation
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-inquiry-to-quotation-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-material-onboarding-workflow.yml
  title: SAP SD Material Onboarding
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-material-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-order-to-delivery-workflow.yml
  title: SAP SD Order to Delivery
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-order-to-delivery-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-pricing-setup-workflow.yml
  title: SAP SD Pricing Setup
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-pricing-setup-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-quotation-to-order-workflow.yml
  title: SAP SD Quotation to Order
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-quotation-to-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/arazzo/sap-sales-and-distribution-sd-returns-goods-receipt-workflow.yml
  title: SAP SD Returns Goods Receipt
  type: Arazzo
  url: arazzo/sap-sales-and-distribution-sd-returns-goods-receipt-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD
- group: company
  title: ''
  type: Website
  url: https://www.sap.com
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/0f69f8fb28ac4bf48d2b57b9637e81fa/
- group: company
  title: ''
  type: Blog
  url: https://community.sap.com/t5/c-khhcw49343/SD+%28Sales+and+Distribution%29/pd-p/209057551571413566377230676804921
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/agreements/product-use-and-support-terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com
- group: start
  title: ''
  type: Login
  url: https://accounts.sap.com
- group: start
  title: ''
  type: Signup
  url: https://developers.sap.com
- group: build
  title: ''
  type: SDKs
  url: https://sap.github.io/cloud-sdk/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SAP/cloud-sdk-js
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/rules/sap-sd-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sap-sd-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/vocabulary/sap-sd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-sd-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/sap-sales-and-distribution-sd/privacy/sap-sales-and-distribution-sd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-sales-and-distribution-sd-privacy-policy.yml
created: '2024-01-01'
description: APIs for SAP Sales and Distribution module covering sales orders, pricing, delivery, billing, and customer management processes within SAP S/4HANA. These OData-based APIs enable integration with external applications for end-to-end order-to-cash operations including sales document management, logistics execution, billing, and credit management.
examples:
- key_count: 2
  name: Sap Sd Create Sales Order Example
  slug: sap-sd-create-sales-order-example
- key_count: 2
  name: Sap Sd List Sales Orders Example
  slug: sap-sd-list-sales-orders-example
finops:
- has_sources: true
  method: generated
  name: SAP Sales and Distribution (SD) Finops
  primary_unit: ''
  service_category: ERP Module
  slug: sap-sales-and-distribution-sd-finops
  template: false
json_schemas:
- name: BillingDocument
  property_count: 26
  slug: sap-sales-and-distribution-sd-billingdocument
- name: BillingDocumentItem
  property_count: 16
  slug: sap-sales-and-distribution-sd-billingdocumentitem
- name: BillingDocumentPartner
  property_count: 4
  slug: sap-sales-and-distribution-sd-billingdocumentpartner
- name: BusinessPartner
  property_count: 20
  slug: sap-sales-and-distribution-sd-businesspartner
- name: BusinessPartnerAddress
  property_count: 12
  slug: sap-sales-and-distribution-sd-businesspartneraddress
- name: BusinessPartnerAddressCreate
  property_count: 7
  slug: sap-sales-and-distribution-sd-businesspartneraddresscreate
- name: BusinessPartnerCreate
  property_count: 9
  slug: sap-sales-and-distribution-sd-businesspartnercreate
- name: BusinessPartnerUpdate
  property_count: 7
  slug: sap-sales-and-distribution-sd-businesspartnerupdate
- name: CrdtMgmtBusinessPartner
  property_count: 6
  slug: sap-sales-and-distribution-sd-crdtmgmtbusinesspartner
- name: CrdtMgmtBusinessPartnerUpdate
  property_count: 3
  slug: sap-sales-and-distribution-sd-crdtmgmtbusinesspartnerupdate
- name: CrdtMgmtCreditExposure
  property_count: 8
  slug: sap-sales-and-distribution-sd-crdtmgmtcreditexposure
- name: CrdtMgmtCreditLimit
  property_count: 6
  slug: sap-sales-and-distribution-sd-crdtmgmtcreditlimit
- name: CrdtMgmtCreditLimitUpdate
  property_count: 3
  slug: sap-sales-and-distribution-sd-crdtmgmtcreditlimitupdate
- name: CreditMemoRequest
  property_count: 18
  slug: sap-sales-and-distribution-sd-creditmemorequest
- name: CreditMemoRequestCreate
  property_count: 8
  slug: sap-sales-and-distribution-sd-creditmemorequestcreate
- name: CreditMemoRequestItem
  property_count: 11
  slug: sap-sales-and-distribution-sd-creditmemorequestitem
- name: CreditMemoRequestItemCreate
  property_count: 5
  slug: sap-sales-and-distribution-sd-creditmemorequestitemcreate
- name: CreditMemoRequestUpdate
  property_count: 3
  slug: sap-sales-and-distribution-sd-creditmemorequestupdate
- name: Customer
  property_count: 10
  slug: sap-sales-and-distribution-sd-customer
- name: CustomerMaterial
  property_count: 11
  slug: sap-sales-and-distribution-sd-customermaterial
- name: CustomerMaterialCreate
  property_count: 7
  slug: sap-sales-and-distribution-sd-customermaterialcreate
- name: CustomerMaterialUpdate
  property_count: 4
  slug: sap-sales-and-distribution-sd-customermaterialupdate
- name: CustomerReturn
  property_count: 15
  slug: sap-sales-and-distribution-sd-customerreturn
- name: CustomerReturnCreate
  property_count: 8
  slug: sap-sales-and-distribution-sd-customerreturncreate
- name: CustomerReturnItem
  property_count: 12
  slug: sap-sales-and-distribution-sd-customerreturnitem
- name: CustomerReturnItemCreate
  property_count: 6
  slug: sap-sales-and-distribution-sd-customerreturnitemcreate
- name: CustomerReturnUpdate
  property_count: 2
  slug: sap-sales-and-distribution-sd-customerreturnupdate
- name: CustomerSalesArea
  property_count: 13
  slug: sap-sales-and-distribution-sd-customersalesarea
- name: DebitMemoRequest
  property_count: 17
  slug: sap-sales-and-distribution-sd-debitmemorequest
- name: DebitMemoRequestCreate
  property_count: 8
  slug: sap-sales-and-distribution-sd-debitmemorequestcreate
- name: DebitMemoRequestItem
  property_count: 11
  slug: sap-sales-and-distribution-sd-debitmemorequestitem
- name: DebitMemoRequestItemCreate
  property_count: 5
  slug: sap-sales-and-distribution-sd-debitmemorequestitemcreate
- name: DebitMemoRequestUpdate
  property_count: 3
  slug: sap-sales-and-distribution-sd-debitmemorequestupdate
- name: Error
  property_count: 1
  slug: sap-sales-and-distribution-sd-error
- name: InbDeliveryHeader
  property_count: 10
  slug: sap-sales-and-distribution-sd-inbdeliveryheader
- name: InbDeliveryHeaderCreate
  property_count: 5
  slug: sap-sales-and-distribution-sd-inbdeliveryheadercreate
- name: InbDeliveryHeaderUpdate
  property_count: 2
  slug: sap-sales-and-distribution-sd-inbdeliveryheaderupdate
- name: InbDeliveryItem
  property_count: 11
  slug: sap-sales-and-distribution-sd-inbdeliveryitem
- name: InbDeliveryItemCreate
  property_count: 6
  slug: sap-sales-and-distribution-sd-inbdeliveryitemcreate
- name: OutbDeliveryHeader
  property_count: 25
  slug: sap-sales-and-distribution-sd-outbdeliveryheader
- name: OutbDeliveryHeaderCreate
  property_count: 5
  slug: sap-sales-and-distribution-sd-outbdeliveryheadercreate
- name: OutbDeliveryHeaderUpdate
  property_count: 4
  slug: sap-sales-and-distribution-sd-outbdeliveryheaderupdate
- name: OutbDeliveryItem
  property_count: 19
  slug: sap-sales-and-distribution-sd-outbdeliveryitem
- name: OutbDeliveryItemCreate
  property_count: 6
  slug: sap-sales-and-distribution-sd-outbdeliveryitemcreate
- name: OutbDeliveryPartner
  property_count: 4
  slug: sap-sales-and-distribution-sd-outbdeliverypartner
- name: Product
  property_count: 19
  slug: sap-sales-and-distribution-sd-product
- name: ProductCreate
  property_count: 9
  slug: sap-sales-and-distribution-sd-productcreate
- name: ProductDescription
  property_count: 3
  slug: sap-sales-and-distribution-sd-productdescription
- name: ProductDescriptionCreate
  property_count: 2
  slug: sap-sales-and-distribution-sd-productdescriptioncreate
- name: ProductPlant
  property_count: 7
  slug: sap-sales-and-distribution-sd-productplant
- name: ProductSalesDelivery
  property_count: 10
  slug: sap-sales-and-distribution-sd-productsalesdelivery
- name: ProductUpdate
  property_count: 5
  slug: sap-sales-and-distribution-sd-productupdate
- name: ReturnsDeliveryHeader
  property_count: 10
  slug: sap-sales-and-distribution-sd-returnsdeliveryheader
- name: ReturnsDeliveryHeaderUpdate
  property_count: 2
  slug: sap-sales-and-distribution-sd-returnsdeliveryheaderupdate
- name: ReturnsDeliveryItem
  property_count: 11
  slug: sap-sales-and-distribution-sd-returnsdeliveryitem
- name: SalesContract
  property_count: 15
  slug: sap-sales-and-distribution-sd-salescontract
- name: SalesContractCreate
  property_count: 9
  slug: sap-sales-and-distribution-sd-salescontractcreate
- name: SalesContractItem
  property_count: 10
  slug: sap-sales-and-distribution-sd-salescontractitem
- name: SalesContractItemCreate
  property_count: 4
  slug: sap-sales-and-distribution-sd-salescontractitemcreate
- name: SalesContractUpdate
  property_count: 3
  slug: sap-sales-and-distribution-sd-salescontractupdate
- name: SalesInquiry
  property_count: 15
  slug: sap-sales-and-distribution-sd-salesinquiry
- name: SalesInquiryCreate
  property_count: 7
  slug: sap-sales-and-distribution-sd-salesinquirycreate
- name: SalesInquiryItem
  property_count: 9
  slug: sap-sales-and-distribution-sd-salesinquiryitem
- name: SalesInquiryItemCreate
  property_count: 3
  slug: sap-sales-and-distribution-sd-salesinquiryitemcreate
- name: SalesInquiryUpdate
  property_count: 2
  slug: sap-sales-and-distribution-sd-salesinquiryupdate
- name: SalesOrder
  property_count: 37
  slug: sap-sales-and-distribution-sd-salesorder
- name: SalesOrderCreate
  property_count: 13
  slug: sap-sales-and-distribution-sd-salesordercreate
- name: SalesOrderHeaderPartner
  property_count: 6
  slug: sap-sales-and-distribution-sd-salesorderheaderpartner
- name: SalesOrderItem
  property_count: 21
  slug: sap-sales-and-distribution-sd-salesorderitem
- name: SalesOrderItemCreate
  property_count: 5
  slug: sap-sales-and-distribution-sd-salesorderitemcreate
- name: SalesOrderItemUpdate
  property_count: 5
  slug: sap-sales-and-distribution-sd-salesorderitemupdate
- name: SalesOrderPricingElement
  property_count: 9
  slug: sap-sales-and-distribution-sd-salesorderpricingelement
- name: SalesOrderScheduleLine
  property_count: 9
  slug: sap-sales-and-distribution-sd-salesorderscheduleline
- name: SalesOrderText
  property_count: 4
  slug: sap-sales-and-distribution-sd-salesordertext
- name: SalesOrderUpdate
  property_count: 7
  slug: sap-sales-and-distribution-sd-salesorderupdate
- name: SalesQuotation
  property_count: 27
  slug: sap-sales-and-distribution-sd-salesquotation
- name: SalesQuotationCreate
  property_count: 11
  slug: sap-sales-and-distribution-sd-salesquotationcreate
- name: SalesQuotationItem
  property_count: 11
  slug: sap-sales-and-distribution-sd-salesquotationitem
- name: SalesQuotationItemCreate
  property_count: 4
  slug: sap-sales-and-distribution-sd-salesquotationitemcreate
- name: SalesQuotationPartner
  property_count: 4
  slug: sap-sales-and-distribution-sd-salesquotationpartner
- name: SalesQuotationUpdate
  property_count: 5
  slug: sap-sales-and-distribution-sd-salesquotationupdate
- name: SchAgrmtHeader
  property_count: 14
  slug: sap-sales-and-distribution-sd-schagrmtheader
- name: SchAgrmtHeaderCreate
  property_count: 8
  slug: sap-sales-and-distribution-sd-schagrmtheadercreate
- name: SchAgrmtHeaderUpdate
  property_count: 2
  slug: sap-sales-and-distribution-sd-schagrmtheaderupdate
- name: SchAgrmtItem
  property_count: 7
  slug: sap-sales-and-distribution-sd-schagrmtitem
- name: SchAgrmtScheduleLine
  property_count: 7
  slug: sap-sales-and-distribution-sd-schagrmtscheduleline
- name: SlsPrcgCndnRecdValidity
  property_count: 8
  slug: sap-sales-and-distribution-sd-slsprcgcndnrecdvalidity
- name: SlsPrcgConditionRecord
  property_count: 22
  slug: sap-sales-and-distribution-sd-slsprcgconditionrecord
- name: SlsPrcgConditionRecordCreate
  property_count: 12
  slug: sap-sales-and-distribution-sd-slsprcgconditionrecordcreate
- name: SlsPrcgConditionRecordUpdate
  property_count: 4
  slug: sap-sales-and-distribution-sd-slsprcgconditionrecordupdate
- name: SAP Billing Document
  property_count: 20
  slug: sap-sd-billing-document
- name: SAP Business Partner
  property_count: 16
  slug: sap-sd-business-partner
- name: SAP Customer Return
  property_count: 14
  slug: sap-sd-customer-return
- name: SAP Outbound Delivery
  property_count: 13
  slug: sap-sd-outbound-delivery
- name: SAP Pricing Condition Record
  property_count: 16
  slug: sap-sd-pricing-condition
- name: SAP Product (Material Master)
  property_count: 16
  slug: sap-sd-product
- name: SAP Sales Order Item
  property_count: 18
  slug: sap-sd-sales-order-item
- name: SAP Sales Order
  property_count: 34
  slug: sap-sd-sales-order
json_structures:
- name: SAP Sales and Distribution (SD) Structure
  property_count: 0
  slug: sap-sales-and-distribution-sd-structure
- name: Sap Sd Billing Document Structure
  property_count: 0
  slug: sap-sd-billing-document-structure
- name: Sap Sd Sales Order Structure
  property_count: 0
  slug: sap-sd-sales-order-structure
jsonld:
- class_count: 86
  name: Sap Sales And Distribution Sd Context
  property_count: 246
  slug: sap-sales-and-distribution-sd-context
- class_count: 0
  name: Sap Sd Context
  property_count: 65
  slug: sap-sd-context
layout: provider
modified: '2026-08-21'
name: SAP Sales and Distribution (SD)
nav: Providers
network: true
overview: 'SAP Sales and Distribution (SD) publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Billing Document API, Billing Document Item API, Billing Document Partner API, and 43 more. Tagged areas include Distribution, ERP, OData, S/4HANA, and Sales.


  The SAP Sales and Distribution (SD) catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  SAP Sales and Distribution (SD)''s developer surface includes getting-started guide, authentication, developer portal, documentation, engineering blog, support, signup flow, and 63 more developer resources.'
plans:
- name: SAP Sales and Distribution (SD) Plans Pricing
  plan_count: 1
  slug: sap-sales-and-distribution-sd-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: SAP Sales and Distribution (SD) Rate Limits
  slug: sap-sales-and-distribution-sd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SAP Sales and Distribution (SD) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sap-sales-and-distribution-sd-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SAP Sales and Distribution (SD) API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: sap-sales-and-distribution-sd-rules
- authorship: unmarked
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: SAP Sales and Distribution (SD) — sap sd rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 9
  slug: sap-sd-rules
scopes:
- name: SAP Sales and Distribution (SD) Scopes
  scope_count: 17
  slug: sap-sales-and-distribution-sd-scopes
  summary_line: 17 scopes · clientCredentials
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.97
  coverage:
    artifact_dirs: 42
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 24.4
    discoverability: 85.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-sales-and-distribution-sd/sap-sales-and-distribution-sd-2026-06-20T193430.png
security:
- kind: authentication
  name: SAP Sales and Distribution (SD) Authentication
  slug: sap-sales-and-distribution-sd-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SAP Sales and Distribution (SD) Domain Security
  slug: sap-sales-and-distribution-sd-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SAP Sales and Distribution (SD) Vulnerability Disclosure
  slug: sap-sales-and-distribution-sd-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-sales-and-distribution-sd
tags:
- Distribution
- ERP
- OData
- S/4HANA
- Sales
- SAP
website: https://www.sap.com
---
