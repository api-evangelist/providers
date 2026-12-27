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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.6
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The activity API from OpenGov — 1 operation(s) for activity.
  name: OpenGov Activity API
  phrasing_intents:
  - id: activity.listFeed
    intent: List a purchase order's activity feed
    question: What comments and attachments have been added to a purchase order?
  phrasing_ops: 1
  slug: opengov-activity-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Activity Log APIs allow you to retrieve historical changes and actions performed on entities in the system. Activity logs track create, update, soft delete, and hard delete operations. Employee access
  name: OpenGov Activity Logs API
  phrasing_intents:
  - id: listActivityLogs
    intent: List activity logs in a community
    question: Who changed what across the permitting community recently?
  - id: listEntityActivityLogs
    intent: List activity logs for an entity
    question: What has happened to a specific record or attachment?
  phrasing_ops: 2
  slug: opengov-activity-logs-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Approval Steps are one step type that can be found in a record's workflow.
  name: OpenGov Approval Steps API
  phrasing_intents:
  - id: listApprovalTasks
    intent: List approval steps for a permit record
    question: Which approval steps are left on a permit record?
  - id: getApprovalTask
    intent: Get one approval step
    question: How do I see the details of a single approval step?
  - id: updateApprovalTask
    intent: Update an approval step
    question: How do I mark an approval step as complete?
  phrasing_ops: 3
  slug: opengov-approval-steps-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The attachment API from OpenGov — 6 operation(s) for attachment.
  name: OpenGov Attachment API
  phrasing_intents:
  - id: attachment.initializeUpload
    intent: Get a presigned URL to upload a PO attachment
    question: How do I upload a file to a purchase order before attaching it?
  - id: attachment.completeUpload
    intent: Confirm a file upload to a PO
    question: How do I mark an uploaded file on a purchase order as complete?
  - id: attachment.downloadAttachment
    intent: Get a download URL for a PO attachment
    question: How do I download a file attached to a purchase order?
  - id: attachment.deleteAttachment
    intent: Delete an attachment from a PO
    question: How do I remove a file from a purchase order?
  - id: attachment.bulkDeleteAttachments
    intent: Bulk delete orphaned PO attachments
    question: How do I clean up several abandoned file uploads on a PO?
  - id: attachment.listAttachments
    intent: List attachments on a PO
    question: Which files are attached to a purchase order?
  phrasing_ops: 6
  slug: opengov-attachment-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The attachmentLimits API from OpenGov — 2 operation(s) for attachmentlimits.
  name: OpenGov Attachment Limits API
  phrasing_intents:
  - id: attachmentLimits.getAttachmentLimits
    intent: Get purchase order attachment limits
    question: What MIME types and file size limits apply to attachments on a purchase order?
  - id: getApiV1EntitiesByEntityIdAttachmentsLimits
    intent: Get entity attachment limits
    question: What is the maximum file size allowed for uploads on my entity?
  phrasing_ops: 2
  slug: opengov-attachmentlimits-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Attachments API from OpenGov — 5 operation(s) for attachments.
  name: OpenGov Attachments API
  phrasing_intents:
  - id: getApiV1AttachmentsByClassNameByOid
    intent: Get an asset class attachment
    question: How do I fetch a file attached to an asset class object?
  - id: deleteApiV1AttachmentsByClassNameByOid
    intent: Delete an asset class attachment
    question: How do I remove a file from an asset class object?
  - id: attachments.getAttachment
    intent: Get a vendor attachment
    question: How do I look up a file attached to a vendor?
  - id: attachments.getAttachmentContent
    intent: Download a vendor attachment's file
    question: How do I download the actual file a vendor attached?
  - id: attachments.createAttachment
    intent: Attach files to a vendor
    question: How do I upload files to a vendor's record?
  - id: attachments.deleteAttachments
    intent: Bulk delete vendor attachments
    question: How do I remove several files from a vendor at once?
  phrasing_ops: 6
  slug: opengov-attachments-api
- baseURL: https://api.bnp.opengov.com
  baseurl_source: contract
  description: Operations for retrieving budget data.
  name: OpenGov Budget API
  phrasing_intents:
  - id: listBudgetsByEntity
    intent: List budgets for an entity
    question: Which budgets exist for a city or school district?
  - id: getBudgetById
    intent: Get a budget by ID
    question: How do I look up one budget by its ID?
  - id: getBudgetAmountsSummary
    intent: Get a budget's amounts summary
    question: What are the total amounts allocated and spent for a budget?
  - id: getBudgetAmountsByBudget
    intent: List a budget's amounts
    question: How do I see every line-item amount in a budget?
  - id: listDataExportResources
    intent: List budget and workforce export resources
    question: What datasets can I export from the Budget and Workforce apps?
  - id: getDataExportResourceMetadata
    intent: Get metadata for an export resource
    question: What columns and type does a budget export resource have?
  - id: exportBudgetDataResource
    intent: Export a budget data resource as CSV
    question: How do I download a budget dataset as a CSV file?
  phrasing_ops: 7
  slug: opengov-budget-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: The Categories API from OpenGov — 2 operation(s) for categories.
  name: OpenGov Categories API
  phrasing_intents:
  - id: CategoriesV1Controller_listCategories
    intent: List procurement categories (v1)
    question: What NIGP, NAICS or UNSPSC categories exist in the v1 API?
  - id: CategoriesV2Controller_listCategories
    intent: List procurement categories for an entity (v2)
    question: Which categories apply to a specific agency's contracts in v2?
  phrasing_ops: 2
  slug: opengov-categories-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The changeOrderByPo API from OpenGov — 10 operation(s) for changeorderbypo.
  name: OpenGov Change Order By Po API
  phrasing_intents:
  - id: changeOrderByPo.createChangeOrder
    intent: Create a draft change order on a purchase order
    question: How do I start a change order on an approved purchase order?
  - id: changeOrderByPo.getChangeOrder
    intent: Get a change order with PO context
    question: What lines and splits does a change order include?
  - id: changeOrderByPo.updateChangeOrder
    intent: Update a draft change order
    question: Can I change the effective date or revised end date on a draft change order?
  - id: changeOrderByPo.deleteChangeOrder
    intent: Delete a draft change order
    question: Can I delete a draft change order I started?
  - id: changeOrderByPo.addChangeOrderLine
    intent: Add a line to a draft change order
    question: How do I add a new line to a draft change order?
  - id: changeOrderByPo.updateChangeOrderLine
    intent: Update a line on a draft change order
    question: Can I change the quantity or unit rate on a line inside a draft change order?
  - id: changeOrderByPo.removeChangeOrderLine
    intent: Remove a line from a draft change order
    question: Can I remove a line I added to a draft change order?
  - id: changeOrderByPo.clearCoTolerances
    intent: Clear tolerance fields on a draft change order
    question: Can I clear tolerance and over-invoicing fields on a draft change order?
  phrasing_ops: 13
  slug: opengov-changeorderbypo-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Inspection Results include Checklist Results for any checklist item that was inspected.
  name: OpenGov Checklist Results API
  phrasing_intents:
  - id: getChecklistResults
    intent: List checklist results for an inspection
    question: What did the inspector mark on each item of an inspection?
  - id: postChecklistResults
    intent: Add a checklist result to an inspection
    question: How do I record an inspector's pass or fail on a checklist item?
  - id: patchChecklistResults
    intent: Update a checklist result
    question: Can I correct an inspector's mark on a checklist item?
  phrasing_ops: 3
  slug: opengov-checklist-results-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Checklist Template is a single item in an Inspection Type Template's checklist.
  name: OpenGov Checklist Templates API
  phrasing_intents:
  - id: getChecklistTemplates
    intent: List checklist templates for an inspection type
    question: What checklist templates exist for an inspection type template?
  - id: getChecklistTemplate
    intent: Get one checklist template
    question: How do I read a single checklist template by ID?
  phrasing_ops: 2
  slug: opengov-checklist-templates-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The claims API from OpenGov — 2 operation(s) for claims.
  name: OpenGov Claims API
  phrasing_intents:
  - id: claims.getUserClaims
    intent: Get my PO and CO claims
    question: Which purchase order and contract claims do I hold?
  - id: getApiV1EntitiesByEntityIdClaims
    intent: Get all claims for the current entity
    question: What claims does the current user have in this entity?
  phrasing_ops: 2
  slug: opengov-claims-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Classes API from OpenGov — 3 operation(s) for classes.
  name: OpenGov Classes API
  phrasing_intents:
  - id: getApiV1ClassesByClassNameByOid
    intent: Get an asset class by name
    question: How do I look up an asset class by its name?
  - id: putApiV1ClassesByClassNameByOid
    intent: Replace an asset class by name
    question: How do I overwrite an asset class by name?
  - id: deleteApiV1ClassesByClassNameByOid
    intent: Delete an asset class by name
    question: How do I delete an asset class by name?
  - id: getApiV1ClassesByClassName
    intent: Get an asset class
    question: What valuation classes exist for asset classes?
  - id: postApiV1ClassesByClassName
    intent: Create an asset class by name
    question: How do I create an asset class by name?
  - id: putApiV1ClassesByClassName
    intent: Replace an asset class definition
    question: Can I overwrite an existing valuation class definition?
  - id: deleteApiV1ClassesByClassName
    intent: Delete an asset class
    question: Can I delete a valuation class I no longer need?
  - id: getApiV1ClassesByClassNameByOidByChildClassName
    intent: Get a child class of an asset class
    question: How do I get a child class of an asset class?
  phrasing_ops: 9
  slug: opengov-classes-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coAttachment API from OpenGov — 4 operation(s) for coattachment.
  name: OpenGov Co Attachment API
  phrasing_intents:
  - id: coAttachment.initializeCoGeneralUpload
    intent: Start a file upload for a change order
    question: How do I upload a file to a purchase order change order?
  - id: coAttachment.completeCoGeneralUpload
    intent: Complete a file upload for a change order
    question: How do I finish a file upload scoped to a change order?
  - id: coAttachment.deleteCoAttachment
    intent: Delete a file attached to a change order
    question: How do I remove a file attached to a change order?
  - id: coAttachment.bulkDeleteCoAttachments
    intent: Delete several files attached to a change order
    question: Can I delete many files attached to a change order at once?
  phrasing_ops: 4
  slug: opengov-coattachment-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coComment API from OpenGov — 2 operation(s) for cocomment.
  name: OpenGov Co Comment API
  phrasing_intents:
  - id: coComment.createCoComment
    intent: Comment on a draft change order
    question: Can I comment on a specific line of a draft change order?
  - id: coComment.editCoComment
    intent: Edit a CO comment
    question: Can I edit the text of a comment on a change order?
  - id: coComment.deleteCoComment
    intent: Delete a CO comment
    question: Can I delete a comment on a change order?
  phrasing_ops: 3
  slug: opengov-cocomment-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Commands API from OpenGov — 1 operation(s) for commands.
  name: OpenGov Commands API
  phrasing_intents:
  - id: getApiV1CommandsScenariosRunscenarioasyncJobsByJobId
    intent: Check an async scenario run job
    question: Has my long-running scenario run finished?
  - id: deleteApiV1CommandsScenariosRunscenarioasyncJobsByJobId
    intent: Cancel an async scenario run job
    question: Can I cancel a scenario run that is still running?
  phrasing_ops: 2
  slug: opengov-commands-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The comment API from OpenGov — 2 operation(s) for comment.
  name: OpenGov Comment API
  phrasing_intents:
  - id: comment.createComment
    intent: Comment on a purchase order
    question: How do I comment on a purchase order line item?
  - id: comment.editComment
    intent: Edit a purchase order comment
    question: How do I edit an existing comment on a purchase order?
  - id: comment.deleteComment
    intent: Delete a purchase order comment
    question: Can I delete a comment on a purchase order?
  phrasing_ops: 3
  slug: opengov-comment-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: The Contracts API from OpenGov — 10 operation(s) for contracts.
  name: OpenGov Contracts API
  phrasing_intents:
  - id: importContractOrders
    intent: Import procurement contract orders (v1)
    question: How do I import procurement contract orders through the v1 gateway?
  - id: ListContractsV1Controller_listContracts
    intent: List contracts (v1)
    question: Which contracts were awarded by a given agency?
  - id: ListContractsV1Controller_getContractById
    intent: Get a contract (v1)
    question: What are the details of one contract?
  - id: ListContractsV1Controller_getContractAttachments
    intent: List a contract's attachments (v1)
    question: Where are the documents attached to a contract?
  - id: ListContractsV1Controller_getContractContacts
    intent: List a contract's contacts (v1)
    question: Who are the contacts on a contract?
  - id: importContractOrdersV2
    intent: Import procurement contract orders (v2)
    question: How do I import contract orders for a specific agency?
  - id: ListContractsV2Controller_listContracts
    intent: List contracts (v2)
    question: Which contracts exist for an agency in the v2 API?
  - id: ListContractsV2Controller_getContractById
    intent: Get a contract (v2)
    question: What are the details of one contract in the v2 API?
  phrasing_ops: 10
  slug: opengov-contracts-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coReason API from OpenGov — 2 operation(s) for coreason.
  name: OpenGov Co Reason API
  phrasing_intents:
  - id: coReason.listReasons
    intent: List change order reasons
    question: What change order reasons are available for my entity?
  - id: coReason.createReason
    intent: Create a change order reason
    question: How do I add a new reason for change orders?
  - id: coReason.updateReason
    intent: Update a change order reason
    question: Can I deactivate a change order reason?
  - id: coReason.deleteReason
    intent: Delete a change order reason
    question: What happens to active change orders when I delete a reason?
  phrasing_ops: 4
  slug: opengov-coreason-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coSurfaceVersions API from OpenGov — 1 operation(s) for cosurfaceversions.
  name: OpenGov Co Surface Versions API
  phrasing_intents:
  - id: coSurfaceVersions.listCoVersions
    intent: Get surface version status for a change order
    question: What is the latest entry ID for change order comments and attachments?
  - id: coSurfaceVersions.recordCoSurfaceViews
    intent: Record a user's view of CO-scoped surfaces
    question: How do I record that a user viewed the change order scope of a purchase order?
  phrasing_ops: 2
  slug: opengov-cosurfaceversions-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coTerms API from OpenGov — 1 operation(s) for coterms.
  name: OpenGov Co Terms API
  phrasing_intents:
  - id: coTerms.getCoTerms
    intent: Get a change order's terms and conditions
    question: What T&C body and attachments apply to a change order?
  - id: coTerms.upsertCoTerms
    intent: Update a change order's terms and conditions
    question: How do I change the T&C body on a change order?
  phrasing_ops: 2
  slug: opengov-coterms-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coTermsAttachment API from OpenGov — 2 operation(s) for cotermsattachment.
  name: OpenGov Co Terms Attachment API
  phrasing_intents:
  - id: coTermsAttachment.initializeCoTermsUpload
    intent: Start a change order terms upload
    question: How do I upload a terms and conditions file to a change order?
  - id: coTermsAttachment.completeCoTermsUpload
    intent: Complete a change order terms upload
    question: How do I finish a change order terms upload after the file is PUT?
  phrasing_ops: 2
  slug: opengov-cotermsattachment-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: '**Datasets** are collections of data that can be retrieved using the API. Datasets can be retrieved by using `GET` requests. The base url for datasets is `https://api.procurement.opengov.com/gateway/d'
  name: OpenGov Datasets API
  phrasing_intents:
  - id: getContractsDataset
    intent: Download a CSV of contracts
    question: Can I export all active contracts as a CSV?
  - id: getContractDocumentsDataset
    intent: Download a CSV of contract documents
    question: Can I get a CSV of contract document projects?
  - id: getContractsWithSpendDataset
    intent: Download a CSV of contracts with spend
    question: Can I export contracts along with their spend data?
  - id: getIntakesDataset
    intent: Download a CSV of intake projects
    question: Can I export intake projects as a CSV?
  - id: getSolicitationDataset
    intent: Download a CSV of solicitations
    question: Can I export solicitations as a CSV?
  - id: getVendorCompaniesDataset
    intent: Download a CSV of vendor companies
    question: Can I export a list of vendor companies as a CSV?
  - id: getVendorSubscribersDataset
    intent: Download a CSV of vendor subscribers
    question: Can I export vendor subscribers joined with vendor profile data?
  - id: getContractsDatasetV2
    intent: Download a CSV of contracts
    question: Can I export all procurement contracts as a CSV?
  phrasing_ops: 14
  slug: opengov-datasets-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Department is a group of Record Types.
  name: OpenGov Departments API
  phrasing_intents:
  - id: getDepartments
    intent: List permitting and licensing departments
    question: Which permitting and licensing departments exist in a community?
  - id: getDepartment
    intent: Get one permitting and licensing department
    question: How do I look up a single permitting department by ID?
  phrasing_ops: 2
  slug: opengov-departments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Document Steps are one step type that can be found in a record's workflow.
  name: OpenGov Document Steps API
  phrasing_intents:
  - id: listDocumentGenerationTasks
    intent: List document generation steps
    question: Which document generation steps are left for a permit application?
  - id: getDocumentGenerationTask
    intent: Get a document generation step
    question: What are the details of one document generation step?
  phrasing_ops: 2
  slug: opengov-document-steps-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The entity-custom-fields API from OpenGov — 2 operation(s) for entity-custom-fields.
  name: OpenGov Entity Custom Fields API
  phrasing_intents:
  - id: entity-custom-fields.listCustomFields
    intent: List an entity's custom fields
    question: What custom fields are defined on an entity?
  - id: entity-custom-fields.createCustomField
    intent: Create a custom field on an entity
    question: How do I add a custom field to an entity?
  - id: entity-custom-fields.getCustomField
    intent: Get a custom field on an entity
    question: What type and instructions does a custom field have?
  - id: entity-custom-fields.updateCustomField
    intent: Update a custom field on an entity
    question: How do I rename an existing custom field?
  - id: entity-custom-fields.deleteCustomField
    intent: Delete a custom field from an entity
    question: How do I remove a custom field from an entity?
  phrasing_ops: 5
  slug: opengov-entity-custom-fields-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The entity-settings API from OpenGov — 1 operation(s) for entity-settings.
  name: OpenGov Entity Settings API
  phrasing_intents:
  - id: entity-settings.getEntitySettings
    intent: Get an entity's settings
    question: What settings are configured for my entity?
  - id: entity-settings.updateEntitySettings
    intent: Update an entity's settings
    question: How do I change the vendor field requirements for an entity?
  phrasing_ops: 2
  slug: opengov-entity-settings-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The entity-users API from OpenGov — 1 operation(s) for entity-users.
  name: OpenGov Entity Users API
  phrasing_intents:
  - id: entity-users.getEntityUsers
    intent: List users in an entity
    question: Who are the users in my entity?
  phrasing_ops: 1
  slug: opengov-entity-users-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: This is a list of all the types of events we currently send. We may add more at any time, so in developing and maintaining your code, you should not assume that only these types exist.
  name: OpenGov Event Types API
  slug: opengov-event-types-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Payment Step can have one or more Fees.
  name: OpenGov Fees API
  phrasing_intents:
  - id: getPaymentFees
    intent: List fees on a payment step
    question: What fees are set on a payment step?
  - id: postPaymentFee
    intent: Create a fee on a payment step
    question: How do I add a new fee to a payment step?
  - id: getPaymentFee
    intent: Get a fee
    question: How do I look up one fee by ID?
  - id: patchPaymentFee
    intent: Update a fee
    question: How do I change an existing fee?
  phrasing_ops: 4
  slug: opengov-fees-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: 'Files in OpenGov Permitting & Licensing are managed in a two-step process: 1. **File Upload** - First, create a file entry to receive a pre-signed Azure Blob Storage URL - Use this URL to upload your '
  name: OpenGov Files API
  phrasing_intents:
  - id: createFileUpload
    intent: Upload a file and get a pre-signed upload URL
    question: How do I upload a new file to a community?
  - id: listFiles
    intent: List files in a community
    question: Which files have been uploaded to a community's permitting system?
  - id: getFile
    intent: Get a file and its download URL
    question: How do I download a file from a community?
  phrasing_ops: 3
  slug: opengov-files-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The glSuggestions API from OpenGov — 1 operation(s) for glsuggestions.
  name: OpenGov Gl Suggestions API
  phrasing_intents:
  - id: glSuggestions.search
    intent: Suggest GL accounts for PO line items
    question: Can I find historical line items that match keywords for a PO line item?
  phrasing_ops: 1
  slug: opengov-glsuggestions-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 0
  description: Groups are used to group datasets together in categories.
  name: OpenGov Group API
  phrasing_intents:
  - id: groupList
    intent: List the site's groups
    question: Which groups exist on the site?
  - id: groupShow
    intent: Get a group's details
    question: What are the details of a group?
  phrasing_ops: 2
  slug: opengov-group-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: An Inspection Event is a single inspection appointment, during which one or more Inspection Results are typically created.
  name: OpenGov Inspection Events API
  phrasing_intents:
  - id: getInspectionEvent
    intent: Get an inspection event
    question: What is the status of a specific inspection event?
  - id: getInspectionEvents
    intent: List inspection events
    question: Which inspections are scheduled for a given date range?
  - id: postInspectionEvent
    intent: Create an inspection event
    question: How do I schedule a new inspection event?
  phrasing_ops: 3
  slug: opengov-inspection-events-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: An Inspection Result is created for each Inspection Type inspected during an Inspection Event.
  name: OpenGov Inspection Results API
  phrasing_intents:
  - id: getInspectionResults
    intent: List inspection results
    question: What inspection results were issued for a permit in my community?
  - id: getInspectionResult
    intent: Get an inspection result
    question: How do I look up one inspection result by ID?
  - id: updateInspectionResult
    intent: Update an inspection result
    question: Can I correct an inspection result after it was issued?
  phrasing_ops: 3
  slug: opengov-inspection-results-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Inspection Steps are one step type that can be found in a record's workflow.
  name: OpenGov Inspection Steps API
  phrasing_intents:
  - id: listInspectionTasks
    intent: List inspection steps
    question: What inspection steps are assigned to a given inspector?
  - id: getInspectionTask
    intent: Get an inspection step
    question: What are the details of one inspection step?
  - id: updateInspectionTask
    intent: Update an inspection step
    question: How do I mark an inspection step as complete?
  phrasing_ops: 3
  slug: opengov-inspection-steps-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Inspection Type Templates can be added to Inspection Workflow Step Templates.
  name: OpenGov Inspection Type Templates API
  phrasing_intents:
  - id: getInspectionTypeTemplates
    intent: List inspection type templates
    question: What inspection type templates exist in my community?
  - id: getInspectionTypeTemplate
    intent: Get an inspection type template
    question: How do I look up one inspection type template by ID?
  phrasing_ops: 2
  slug: opengov-inspection-type-templates-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: An Inspection Record Workflow Step has one or more Inspection Types.
  name: OpenGov Inspection Types API
  phrasing_intents:
  - id: getInspectionTypes
    intent: List inspection types on a step
    question: What inspection types are required for a given inspection step?
  - id: postInspectionType
    intent: Add an inspection type to a step
    question: How do I add a new inspection type to an inspection step?
  phrasing_ops: 2
  slug: opengov-inspection-types-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The invoiceSync API from OpenGov — 1 operation(s) for invoicesync.
  name: OpenGov Invoice Sync API
  phrasing_intents:
  - id: invoiceSync.sync
    intent: Sync invoice allocations for a purchase order
    question: How do I push invoice line allocations and splits for a purchase order?
  phrasing_ops: 1
  slug: opengov-invoicesync-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Issued Documents API from OpenGov — 2 operation(s) for issued documents.
  name: OpenGov Issued Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents in a document step
    question: What documents are attached to a permit application step?
  - id: getDocument
    intent: Get one document in a document step
    question: How do I fetch a single document attached to a step?
  phrasing_ops: 2
  slug: opengov-issued-documents-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Leger Entry is created for each Fee paid or refunded in a Transaction.
  name: OpenGov Ledger Entries API
  phrasing_intents:
  - id: getLedgerEntries
    intent: List ledger entries
    question: How do I see the ledger entries for a permit or license payment?
  - id: getLedgerEntry
    intent: Get a ledger entry
    question: How do I look up one ledger entry by ID?
  phrasing_ops: 2
  slug: opengov-ledger-entries-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Location Flags can be added to individual Locations to tag them with certain characteristics.
  name: OpenGov Location Flags API
  phrasing_intents:
  - id: getLocationFlags
    intent: List flags on a location
    question: What flags are set on a property location?
  phrasing_ops: 1
  slug: opengov-location-flags-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Location can be added as the Primary Location or an Additional Location of a Record. A Location can be a Point, Segment, or Parcel.
  name: OpenGov Locations API
  phrasing_intents:
  - id: postLocation
    intent: Create a location
    question: How do I add a new location to a community?
  - id: getLocations
    intent: List locations in a community
    question: Which locations are in a given city in my community?
  - id: getLocation
    intent: Retrieve a location
    question: How do I look up one location by ID?
  - id: patchLocation
    intent: Update a location
    question: How do I change the details of an existing location?
  - id: deleteLocation
    intent: Delete a location
    question: How do I remove a location from a community?
  phrasing_ops: 5
  slug: opengov-locations-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The operationError API from OpenGov — 1 operation(s) for operationerror.
  name: OpenGov Operation Error API
  phrasing_intents:
  - id: operationError.listUnresolved
    intent: List unresolved operation errors on a purchase order
    question: Why is a purchase order still showing unresolved operation errors?
  phrasing_ops: 1
  slug: opengov-operationerror-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 0
  description: Organizations are used to create, manage and publish datasets.
  name: OpenGov Organization API
  phrasing_intents:
  - id: organizationList
    intent: List organizations on the site
    question: Which organizations exist on this OpenGov site?
  - id: organizationShow
    intent: Get an organization's details
    question: What are the details of a particular organization?
  - id: getOrganization
    intent: Retrieve an organization by community
    question: How do I look up an organization for a community?
  phrasing_ops: 3
  slug: opengov-organization-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 0
  description: On early CKAN versions, datasets were called packages and this name has stuck in some places, specially internally and on API calls. Package has exactly the same meaning as dataset.
  name: OpenGov Package API
  phrasing_intents:
  - id: packageList
    intent: List all datasets
    question: Which datasets are published on this CKAN instance?
  - id: packageSearch
    intent: Search datasets
    question: How do I find datasets about climate change?
  - id: packageShow
    intent: Get a dataset's metadata
    question: What are the title, author and license of a dataset?
  - id: packageCreate
    intent: Create a dataset
    question: How do I publish a new dataset?
  - id: packagePatch
    intent: Update fields of an existing dataset
    question: Can I change just the title of a dataset without resending everything?
  phrasing_ops: 5
  slug: opengov-package-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Payment Steps are one step type that can be found in a record's workflow.
  name: OpenGov Payment Steps API
  phrasing_intents:
  - id: listPaymentTasks
    intent: List payment steps for a permit record
    question: Which payment steps does a permit applicant need to complete?
  - id: getPaymentTask
    intent: Get a permit payment step
    question: What are the details of one payment step on a permit record?
  phrasing_ops: 2
  slug: opengov-payment-steps-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The print API from OpenGov — 5 operation(s) for print.
  name: OpenGov Print API
  phrasing_intents:
  - id: print.initiatePrint
    intent: Print a purchase order
    question: How do I print a purchase order with its attachments and comments?
  - id: print.pollPrintJob
    intent: Check a purchase order print job
    question: Has my purchase order print job finished?
  - id: print.recordPrintDownload
    intent: Record a purchase order print download
    question: How do I log that someone actually downloaded a printed purchase order?
  - id: print.getPreviewData
    intent: List attachments and comments for printing
    question: Which attachments and comments can I include when printing a purchase order?
  - id: print.renderPreview
    intent: Render a live purchase order PDF preview
    question: Can I see a live PDF preview of a purchase order before printing?
  phrasing_ops: 5
  slug: opengov-print-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Project APIs allow you to work with projects that group related records
  name: OpenGov Projects API
  phrasing_intents:
  - id: listProjects
    intent: List permitting and licensing projects
    question: What permitting and licensing projects exist in a community?
  - id: getProject
    intent: Retrieve a permitting and licensing project
    question: How do I look up one permitting project by ID?
  phrasing_ops: 2
  slug: opengov-projects-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The purchaseOrderType API from OpenGov — 1 operation(s) for purchaseordertype.
  name: OpenGov Purchase Order Type API
  phrasing_intents:
  - id: purchaseOrderType.list
    intent: List purchase order types
    question: What standard purchase order types exist for an entity?
  phrasing_ops: 1
  slug: opengov-purchaseordertype-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptActivity API from OpenGov — 1 operation(s) for receiptactivity.
  name: OpenGov Receipt Activity API
  phrasing_intents:
  - id: receiptActivity.listFeed
    intent: List a receipt's activity feed
    question: Who commented on a receipt and when?
  phrasing_ops: 1
  slug: opengov-receiptactivity-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptAttachments API from OpenGov — 6 operation(s) for receiptattachments.
  name: OpenGov Receipt Attachments API
  phrasing_intents:
  - id: receiptAttachments.initializeUpload
    intent: Start uploading a receipt attachment
    question: How do I upload a file to a receipt before it is submitted?
  - id: receiptAttachments.completeUpload
    intent: Confirm a receipt attachment upload
    question: How do I mark a receipt file upload as successful after uploading it to S3?
  - id: receiptAttachments.downloadAttachment
    intent: Download a receipt attachment
    question: How do I download a file that was attached to a receipt?
  - id: receiptAttachments.deleteAttachment
    intent: Delete a receipt attachment
    question: Can I remove an attachment from a receipt?
  - id: receiptAttachments.bulkDeleteAttachments
    intent: Delete several orphaned receipt attachments
    question: How do I clean up many receipt attachments that were never linked to a comment?
  - id: receiptAttachments.listAttachments
    intent: List attachments on a receipt
    question: Which files are attached to a receipt?
  phrasing_ops: 6
  slug: opengov-receiptattachments-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptComments API from OpenGov — 2 operation(s) for receiptcomments.
  name: OpenGov Receipt Comments API
  phrasing_intents:
  - id: receiptComments.createComment
    intent: Comment on a draft or submitted receipt
    question: How do I add a comment or attachment to a receipt that hasn't been paid yet?
  - id: receiptComments.editComment
    intent: Edit a receipt comment
    question: Can I change the text of a comment on a draft receipt?
  - id: receiptComments.deleteComment
    intent: Delete a receipt comment
    question: Can I delete a comment on a receipt that is still in draft?
  phrasing_ops: 3
  slug: opengov-receiptcomments-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receipts API from OpenGov — 9 operation(s) for receipts.
  name: OpenGov Receipts API
  phrasing_intents:
  - id: receipts.create
    intent: Create a receipt
    question: How do I record a new vendor receipt for a PO?
  - id: receipts.findById
    intent: Get a receipt by ID
    question: What vendor and PO number are on a specific receipt?
  - id: receipts.update
    intent: Patch a receipt's header fields
    question: Can I change just the reference number on a receipt?
  - id: receipts.delete
    intent: Delete a draft receipt
    question: Can I delete a receipt I created that's still a draft?
  - id: receipts.putReceipt
    intent: Replace a receipt with line items
    question: How do I fully replace a receipt's header and line items?
  - id: receipts.search
    intent: Search receipts
    question: Which receipts were submitted to a particular vendor?
  - id: receipts.copy
    intent: Copy a receipt
    question: How do I duplicate a receipt to create a new one?
  - id: receipts.cancel
    intent: Cancel a draft or submitted receipt
    question: Can a user with the Canceller claim cancel a receipt?
  phrasing_ops: 12
  slug: opengov-receipts-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptSurfaceVersions API from OpenGov — 1 operation(s) for receiptsurfaceversions.
  name: OpenGov Receipt Surface Versions API
  phrasing_intents:
  - id: receiptSurfaceVersions.listVersions
    intent: Check new content on a receipt's side panel
    question: Is there new activity or comments on a receipt?
  - id: receiptSurfaceVersions.recordSurfaceViews
    intent: Mark receipt surfaces as viewed
    question: How do I record that a user opened a receipt's side panel?
  phrasing_ops: 2
  slug: opengov-receiptsurfaceversions-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The receiptSync API from OpenGov — 1 operation(s) for receiptsync.
  name: OpenGov Receipt Sync API
  phrasing_intents:
  - id: receiptSync.sync
    intent: Sync receipt allocations for a purchase order
    question: How do I record the quantities received against a purchase order?
  phrasing_ops: 1
  slug: opengov-receiptsync-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can be associated with up to 99 Additional Locations. Record Locations reference Locations.
  name: OpenGov Record Additional Locations API
  phrasing_intents:
  - id: listAdditionalRecordLocations
    intent: List a record's additional locations
    question: What extra locations are attached to a business license record?
  - id: addRecordAdditionalLocation
    intent: Add an additional location to a record
    question: How do I add another address to a business license?
  - id: getRecordAdditionalLocation
    intent: Get one additional location on a record
    question: How do I look up a single additional location on a record?
  - id: removeAdditionalLocation
    intent: Remove an additional location from a record
    question: How do I remove an extra location from a license record?
  phrasing_ops: 4
  slug: opengov-record-additional-locations-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record represents a single permit or license application, code enforcement case, or business process in OpenGov Permitting & Licensing. Records are created in the Employee Portal and/or Citizen Port
  name: OpenGov Record API
  phrasing_intents:
  - id: listRecords
    intent: List permitting and licensing records
    question: How do I find all permits issued in a community?
  - id: createRecord
    intent: Create a permitting or licensing record
    question: How do I start a new permit application?
  - id: getRecord
    intent: Retrieve a permitting or licensing record
    question: What are the details of a specific permit?
  - id: updateRecord
    intent: Update a permitting or licensing record
    question: How do I edit an existing permit application?
  - id: archiveRecord
    intent: Archive a permitting or licensing record
    question: How do I archive a record instead of deleting it?
  - id: renewRecord
    intent: Renew a permitting or licensing record
    question: How do I renew an expiring permit?
  phrasing_ops: 6
  slug: opengov-record-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Applicant is the public user who submitted a Record and/or the primary public contact for the Record.
  name: OpenGov Record Applicant API
  phrasing_intents:
  - id: getRecordApplicant
    intent: Get the applicant on a record
    question: Who is listed as the applicant on a permit record?
  - id: updateRecordApplicant
    intent: Add or change the applicant on a record
    question: How do I add an applicant to a record?
  - id: removeRecordApplicant
    intent: Remove the applicant from a record
    question: How do I remove the applicant from a record?
  phrasing_ops: 3
  slug: opengov-record-applicant-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can have attachments which either reference a Record Type Attachment or are ad-hoc. Each attachment can have one or more versions.
  name: OpenGov Record Attachments API
  phrasing_intents:
  - id: listRecordAttachments
    intent: List attachments on a record
    question: What documents are attached to a permit record?
  - id: addRecordAttachment
    intent: Attach a file to a record
    question: How do I attach a document I already uploaded to a permit record?
  - id: getRecordAttachment
    intent: Get a record attachment
    question: How do I download one attachment from a record?
  - id: removeRecordAttachment
    intent: Remove an attachment from a record
    question: How do I detach a file from a permit record?
  - id: addRecordAttachmentVersion
    intent: Replace a record attachment with a new file
    question: How do I replace an existing attachment on a record with a new file?
  - id: removeRecordAttachmentVersion
    intent: Remove a file from a record attachment's version history
    question: How do I remove an old version from a record attachment?
  phrasing_ops: 6
  slug: opengov-record-attachments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record Change Request represents a request from an employee to the applicant for changes to the form or attachments.
  name: OpenGov Record Change Requests API
  phrasing_intents:
  - id: createRecordChangeRequests
    intent: File a change request on a record
    question: How do I submit a change request for a property record?
  - id: getMostRecentRecordChangeRequest
    intent: Get the most recent change request on a record
    question: What is the latest change request filed on a property record?
  - id: getRecordChangeRequests
    intent: Get a record change request
    question: How do I look up one change request on a record?
  - id: cancelRecordChangeRequests
    intent: Cancel a record change request
    question: How do I cancel a change request on a record?
  phrasing_ops: 4
  slug: opengov-record-change-requests-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can have one **Applicant** and up to 99 **Guests**. The Applicant is the public user who submitted a Record. The Applicant or any employee user can add Guests to a Record.
  name: OpenGov Record Contacts API
  phrasing_intents:
  - id: listRecordContacts
    intent: List contacts for a permitting record
    question: Who are the contacts on a building permit record?
  phrasing_ops: 1
  slug: opengov-record-contacts-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's **Form** is based on its **Record Type**. A Form is comprised of **Fields** which are contained within **Sections**. Each Field is of a specific data Type, and has a **Label** and a **Value
  name: OpenGov Record Form API
  phrasing_intents:
  - id: getRecordDetails
    intent: List a record form's fields
    question: What fields does a record form contain?
  phrasing_ops: 1
  slug: opengov-record-form-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's Form is based on its Record Type. A Form is comprised of Fields which are contained within Sections. Each Field is of a specific data Type, and has a Label and a Value.
  name: OpenGov Record Forms API
  phrasing_intents:
  - id: getRecordFormData
    intent: Get single-entry form data for a record
    question: How do I read the single-entry form data on a permit record?
  - id: updateRecordFormData
    intent: Update the form data on a permit record
    question: How do I change the form answers on a permit application record?
  - id: getRecordFormCollections
    intent: List multi-entry form collections on a record
    question: Which multi-entry form sections exist on a permit record?
  - id: getRecordFormCollection
    intent: Get a multi-entry form section on a record
    question: How do I read a repeated section of a permit application, like a list of equipment?
  - id: createRecordFormCollectionEntry
    intent: Add an entry to a multi-entry form collection
    question: How do I add a new entry to a multi-entry form section on a permit record?
  - id: getRecordFormCollectionEntries
    intent: List entries in a multi-entry form collection
    question: What entries are in a multi-entry form section on a permit record?
  - id: getRecordFormCollectionEntry
    intent: Get the fields of one entry in a record's collection
    question: How do I read a single row of a repeated section on a permit record?
  - id: updateRecordFormCollectionEntry
    intent: Update one entry in a multi-entry form collection
    question: How do I edit a single entry in a multi-entry form section?
  phrasing_ops: 8
  slug: opengov-record-forms-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Guests are additional users who need visibility into the permit/license process. This could include contractors, architects, property owners, or other stakeholders who need to track the applica
  name: OpenGov Record Guests API
  phrasing_intents:
  - id: listRecordGuests
    intent: List guests on a record
    question: Who are the guests on a permit record?
  - id: addRecordGuest
    intent: Add a guest to a record
    question: How do I add another guest to a permit record?
  - id: getRecordGuest
    intent: Get a guest on a record
    question: Can I look up one guest user on a record?
  - id: removeRecordGuest
    intent: Remove a guest from a record
    question: How do I take a guest off a permit record?
  phrasing_ops: 4
  slug: opengov-record-guests-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can be associated with one **Primary Location** and up to 99 **Additional Locations**. Record Locations reference **Locations**.
  name: OpenGov Record Locations API
  phrasing_intents:
  - id: listRecordLocations
    intent: List a record's location history
    question: Where is a permit record located over time?
  phrasing_ops: 1
  slug: opengov-record-locations-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can be associated with one Primary Location. Record Locations reference Locations.
  name: OpenGov Record Primary Location API
  phrasing_intents:
  - id: getRecordPrimaryLocation
    intent: Get a record's primary location
    question: What address is set as the primary location on a permitting record?
  - id: updateRecordPrimaryLocation
    intent: Update a record's primary location
    question: How do I change the primary location on a record?
  - id: removePrimaryLocation
    intent: Remove a record's primary location
    question: How do I clear the primary location on a record?
  phrasing_ops: 3
  slug: opengov-record-primary-location-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Type Attachments are templates that define the required and optional Attachments for a Record of a particular Record Type.
  name: OpenGov Record Type Attachments API
  phrasing_intents:
  - id: getAttachmentTemplates
    intent: List a record type's attachment templates
    question: Which documents must be attached to a permit application?
  - id: getAttachmentTemplate
    intent: Get a record type attachment template
    question: How do I fetch the template for an attachment on a record type?
  phrasing_ops: 2
  slug: opengov-record-type-attachments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Type Document Templates provide the format and content of a particular document that should be issued in a Document Step.
  name: OpenGov Record Type Document Templates API
  phrasing_intents:
  - id: getDocumentTemplates
    intent: List document templates for a record type
    question: What document templates are configured for a record type?
  - id: getDocumentTemplate
    intent: Get a record type document template
    question: How do I fetch one document template for a record type?
  phrasing_ops: 2
  slug: opengov-record-type-document-templates-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Type Fees define the calculation structure for individual fees charged on Payment Steps.
  name: OpenGov Record Type Fees API
  phrasing_intents:
  - id: getRecordTypeFees
    intent: List fees for a record type
    question: What fees are configured for a given record type?
  - id: getRecordTypeFee
    intent: Get a record type fee
    question: How do I look up one fee on a record type?
  phrasing_ops: 2
  slug: opengov-record-type-fees-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Record Type Form is the form template for records of that Record Type.
  name: OpenGov Record Type Form API
  phrasing_intents:
  - id: getRecordTypeForm
    intent: Get the form fields for a record type
    question: What fields does a permit application form need?
  phrasing_ops: 1
  slug: opengov-record-type-form-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Record Type Workflow is the workflow template for records of that Record Type.
  name: OpenGov Record Type Workflow API
  phrasing_intents:
  - id: getWorkflowTemplates
    intent: List a record type's workflow templates
    question: What workflow step templates are configured for a record type?
  - id: getWorkflowTemplate
    intent: Get one workflow step template
    question: How do I look up a single workflow step template by ID?
  phrasing_ops: 2
  slug: opengov-record-type-workflow-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record Type defines the configuration for individual Records of that Record Type.
  name: OpenGov Record Types API
  phrasing_intents:
  - id: getRecordTypes
    intent: List record types
    question: What record types exist for a community?
  - id: getRecordType
    intent: Get a record type
    question: What are the fields of a record type?
  phrasing_ops: 2
  slug: opengov-record-types-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Step Comments APIs allow you to retrieve, add or remove comments on workflow steps of a record.
  name: OpenGov Record Workflow Step Comments API
  phrasing_intents:
  - id: listRecordStepComments
    intent: List comments on a workflow step
    question: What comments have been left on a record's workflow step?
  - id: postStepComment
    intent: Comment on a workflow step
    question: How do I add a comment to a step in a record's workflow?
  - id: getStepComment
    intent: Retrieve a workflow step comment
    question: Can I read one comment left on a workflow step?
  - id: removeStepComment
    intent: Delete a workflow step comment
    question: How do I delete a comment from a workflow step?
  phrasing_ops: 4
  slug: opengov-record-workflow-step-comments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's Workflow is represented as a collection of **Steps**. Steps are automatically created on a Record at the time it is submitted, based on the Record Type Workflow defined for that Record's Ty
  name: OpenGov Record Workflow Steps API
  phrasing_intents:
  - id: listRecordSteps
    intent: List workflow steps on a record
    question: What steps has a permit application gone through?
  - id: addRecordWorkflowStep
    intent: Add a step to a record's workflow
    question: How do I add a new step to a permit record?
  - id: getStep
    intent: Get a step on a record
    question: What are the details of one workflow step?
  - id: deleteStep
    intent: Remove a step from a record
    question: How do I remove a step from a permit record?
  - id: updateStep
    intent: Update a step on a record
    question: How do I change a workflow step on a record?
  phrasing_ops: 5
  slug: opengov-record-workflow-steps-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: '**Records** are created in the OpenGov Permitting & Licensing Employee Portal and/or Citizen Portal. A **Record** can have a **Form**, a **Workflow**, one or more public **Contacts** (the applicant an'
  name: OpenGov Records API
  phrasing_intents:
  - id: getRecord
    intent: Get a permitting or licensing record
    question: How do I look up a building permit or license record by its ID?
  phrasing_ops: 1
  slug: opengov-records-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  description: A resource holds the data itself. A resource can be a CSV or Excel spreadsheet, XML file, PDF document, image file, linked data, etc. A dataset can contain any number of resources.
  name: OpenGov Resource API
  phrasing_intents:
  - id: resourceShow
    intent: Get a resource's metadata
    question: What format and size does a resource have?
  - id: resourceCreate
    intent: Add a file resource to a dataset
    question: How do I upload a file to a dataset as a new resource?
  - id: resourcePatch
    intent: Update a resource's fields
    question: Can I change just the description of an existing resource?
  phrasing_ops: 3
  slug: opengov-resource-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The revisions API from OpenGov — 1 operation(s) for revisions.
  name: OpenGov Revisions API
  phrasing_intents:
  - id: revisions.listRevisions
    intent: List a purchase order's revision history
    question: What changes were made to a purchase order over time?
  phrasing_ops: 1
  slug: opengov-revisions-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The saved-views API from OpenGov — 2 operation(s) for saved-views.
  name: OpenGov Saved Views API
  phrasing_intents:
  - id: saved-views.listSavedViews
    intent: List saved views for a domain
    question: Which saved views exist for a domain in my entity?
  - id: saved-views.createSavedView
    intent: Create a saved view
    question: How do I save a custom view of my vendors?
  - id: saved-views.updateSavedView
    intent: Update a saved view
    question: Can I rename a saved view?
  - id: saved-views.deleteSavedView
    intent: Delete a saved view
    question: How do I remove a saved view?
  phrasing_ops: 4
  slug: opengov-saved-views-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The spendSummary API from OpenGov — 1 operation(s) for spendsummary.
  name: OpenGov Spend Summary API
  phrasing_intents:
  - id: spendSummary.getSpendSummary
    intent: Get a purchase order's spend summary
    question: How much of a purchase order has been invoiced and paid?
  phrasing_ops: 1
  slug: opengov-spendsummary-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record Step can have **Comments**, which are visible to public Record Contacts, and **Internal Notes**, which are visible to employees only. Comments send Notifications to any employee assigned to a
  name: OpenGov Step Comments API
  phrasing_intents:
  - id: listRecordStepComments
    intent: List comments on a workflow step
    question: What comments have been left on a particular step of a record?
  - id: postStepComment
    intent: Comment on a workflow step
    question: How do I leave a comment on a step in a record's workflow?
  - id: removeStepComment
    intent: Delete a step comment
    question: How do I delete a comment left on a workflow step?
  phrasing_ops: 3
  slug: opengov-step-comments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's Workflow is represented as a collection of **Steps**. Steps are automatically created on a Record at the time it is submitted, based on the Workflow Template defined in the Record Type sett
  name: OpenGov Steps API
  phrasing_intents:
  - id: listRecordSteps
    intent: List workflow steps on a record
    question: What steps are in a permit application's workflow?
  - id: getStepDetails
    intent: Get one step of a record's workflow
    question: What is the status of a specific step on a record?
  - id: setStepState
    intent: Update a record's workflow step status
    question: How do I mark a step on a record as complete?
  phrasing_ops: 3
  slug: opengov-steps-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The surfaceVersions API from OpenGov — 1 operation(s) for surfaceversions.
  name: OpenGov Surface Versions API
  phrasing_intents:
  - id: surfaceVersions.listVersions
    intent: Get new dirty-content flags for a PO
    question: Does this purchase order have new comments or attachments since I last looked?
  - id: surfaceVersions.recordSurfaceViews
    intent: Mark surfaces on a PO as viewed
    question: How do I record that I've read a purchase order's comments?
  phrasing_ops: 2
  slug: opengov-surfaceversions-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 1
  description: The system API from OpenGov — 1 operation(s) for system.
  name: OpenGov System API
  phrasing_intents:
  - id: statusShow
    intent: Get CKAN version and installed extensions
    question: Which version of CKAN is my instance running?
  phrasing_ops: 1
  slug: opengov-system-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 1
  description: The tag API from OpenGov — 3 operation(s) for tag.
  name: OpenGov Tag API
  phrasing_intents:
  - id: tagList
    intent: List all site tags
    question: What tags are used across the data catalog?
  - id: tagSearch
    intent: Search tags by name
    question: Which tags contain a given word?
  - id: tagShow
    intent: Show a tag and its datasets
    question: How many datasets use a particular tag?
  phrasing_ops: 3
  slug: opengov-tag-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: The Tags API from OpenGov — 18 operation(s) for tags.
  name: OpenGov Tags API
  phrasing_intents:
  - id: TagsV1Controller_getContactTags
    intent: List contact tags (v1)
    question: What contact tags are used in my organization's contracts?
  - id: TagsV1Controller_getContractTags
    intent: List contract tags (v1)
    question: Which contract tags exist in my organization?
  - id: TagsV1Controller_getContractAttachmentTags
    intent: List contract attachment tags (v1)
    question: What tags are used on contract attachments?
  - id: TagsV1Controller_getContractInsuranceTags
    intent: List contract insurance tags (v1)
    question: Which insurance tags are used on contracts?
  - id: TagsV1Controller_getDeliveryCodeTags
    intent: List delivery code tags (v1)
    question: What delivery code tags exist in my organization?
  - id: TagsV1Controller_getFiscalYearTags
    intent: List fiscal year tags (v1)
    question: Which fiscal year tags are used on contracts?
  - id: TagsV1Controller_getFundingSourceTags
    intent: List funding source tags (v1)
    question: What funding source tags are used on contracts?
  - id: TagsV1Controller_getPaymentTermsTags
    intent: List payment terms tags (v1)
    question: Which payment terms tags exist in my organization?
  phrasing_ops: 18
  slug: opengov-tags-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The terms API from OpenGov — 1 operation(s) for terms.
  name: OpenGov Terms API
  phrasing_intents:
  - id: terms.getTerms
    intent: Get a purchase order's terms and conditions
    question: What terms and conditions are attached to a purchase order?
  - id: terms.upsertTerms
    intent: Set or update a purchase order's terms
    question: How do I attach terms and conditions to a purchase order?
  phrasing_ops: 2
  slug: opengov-terms-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The termsAttachment API from OpenGov — 2 operation(s) for termsattachment.
  name: OpenGov Terms Attachment API
  phrasing_intents:
  - id: termsAttachment.initializeTermsUpload
    intent: Start a Terms & Conditions upload
    question: How do I upload a T&C document for a purchase order?
  - id: termsAttachment.completeTermsUpload
    intent: Complete a Terms & Conditions upload
    question: How do I finish a T&C upload after the file is uploaded?
  phrasing_ops: 2
  slug: opengov-termsattachment-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Transaction represents an individual payment or refund transaction on a Record.
  name: OpenGov Transactions API
  phrasing_intents:
  - id: getPaymentTransactions
    intent: List payment transactions
    question: Which payments have been processed by a given user?
  - id: getTransaction
    intent: Get a payment transaction
    question: What are the details of one payment transaction?
  phrasing_ops: 2
  slug: opengov-transactions-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: User Flags can be added to individual Users to tag them with certain characteristics.
  name: OpenGov User Flags API
  phrasing_intents:
  - id: getUserFlags
    intent: List flags on a user
    question: What flags are set on a permit applicant?
  phrasing_ops: 1
  slug: opengov-user-flags-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Users can be attached to Records as the Applicant or as a Guest.
  name: OpenGov Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in a community
    question: Which users exist in my permitting community?
  - id: postUser
    intent: Create a user
    question: How do I add a new user to my permitting community?
  - id: getUser
    intent: Retrieve a user
    question: What are the details of one user in my community?
  phrasing_ops: 3
  slug: opengov-users-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-imports API from OpenGov — 7 operation(s) for vendor-imports.
  name: OpenGov Vendor Imports API
  phrasing_intents:
  - id: vendor-imports.requestPresignedUpload
    intent: Request a presigned upload for a vendor import
    question: How do I upload a vendor import file to OpenGov?
  - id: vendor-imports.processImport
    intent: Process a vendor import from an upload
    question: How do I process a vendor import file I've already uploaded?
  - id: vendor-imports.listImports
    intent: List vendor import jobs
    question: Which vendor import jobs have I run?
  - id: vendor-imports.triggerImport
    intent: Trigger a vendor import job
    question: How do I kick off a vendor import job once it's ready?
  - id: vendor-imports.getImportDetail
    intent: Get a vendor import job's detail
    question: What status is a particular vendor import job in?
  - id: vendor-imports.downloadTemplate
    intent: Download the vendor import template
    question: Where do I get the template for a vendor import?
  - id: vendor-imports.validateJob
    intent: Validate a vendor import job
    question: How do I check a vendor import job for errors before processing?
  - id: vendor-imports.remapColumns
    intent: Remap columns in a vendor import
    question: How do I map my spreadsheet columns to vendor fields before importing?
  phrasing_ops: 8
  slug: opengov-vendor-imports-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-notes API from OpenGov — 2 operation(s) for vendor-notes.
  name: OpenGov Vendor Notes API
  phrasing_intents:
  - id: vendor-notes.listVendorNotes
    intent: List notes on a vendor
    question: What notes have been left on a vendor?
  - id: vendor-notes.createVendorNote
    intent: Add a note to a vendor
    question: How do I leave a note on a vendor?
  - id: vendor-notes.updateVendorNote
    intent: Edit a vendor note
    question: Can I edit a note I already left on a vendor?
  - id: vendor-notes.deleteVendorNote
    intent: Delete a vendor note
    question: How do I remove a note from a vendor?
  phrasing_ops: 4
  slug: opengov-vendor-notes-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-search API from OpenGov — 4 operation(s) for vendor-search.
  name: OpenGov Vendor Search API
  phrasing_intents:
  - id: vendor-search.getVendorsStats
    intent: Get vendor search statistics
    question: What are the vendor search stats for my entity?
  - id: vendor-search.searchVendors
    intent: Search vendors
    question: How do I search vendors in my entity?
  - id: vendor-search.searchVendorsByVendorKeys
    intent: Look up vendors by vendor keys
    question: How do I find vendors using their vendor keys?
  - id: vendor-search.exportVendorsCsv
    intent: Export vendors to CSV
    question: How do I export vendor search results as CSV?
  phrasing_ops: 4
  slug: opengov-vendor-search-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-taskmaster API from OpenGov — 3 operation(s) for vendor-taskmaster.
  name: OpenGov Vendor Taskmaster API
  phrasing_intents:
  - id: vendor-taskmaster.getVendorTaskMasterActions
    intent: List a vendor's taskmaster actions
    question: What actions has a vendor's taskmaster taken on a vendor?
  - id: vendor-taskmaster.getVendorApprovalPending
    intent: Check pending vendor approvals
    question: Are there any pending vendor approvals for a vendor?
  - id: vendor-taskmaster.submitVendorTaskMasterOutcome
    intent: Submit a vendor taskmaster outcome
    question: How do I record a taskmaster decision on a vendor?
  phrasing_ops: 3
  slug: opengov-vendor-taskmaster-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendorRecommendations API from OpenGov — 1 operation(s) for vendorrecommendations.
  name: OpenGov Vendor Recommendations API
  phrasing_intents:
  - id: vendorRecommendations.getVendorRecommendations
    intent: Get vendor recommendations for an entity
    question: Which vendors are recommended for a city or school district?
  phrasing_ops: 1
  slug: opengov-vendorrecommendations-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendors API from OpenGov — 5 operation(s) for vendors.
  name: OpenGov Vendors API
  phrasing_intents:
  - id: vendors.getVendorById
    intent: Get a vendor
    question: How do I look up a vendor by its key?
  - id: vendors.updateVendor
    intent: Update a vendor
    question: How do I change a vendor's website or payment terms?
  - id: vendors.deleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor from my entity?
  - id: vendors.createVendor
    intent: Create a vendor
    question: How do I add a new vendor to my entity?
  - id: vendors.submitVendor
    intent: Submit a vendor for review
    question: How do I submit a vendor so it can be reviewed?
  - id: vendors.promoteVendor
    intent: Promote a vendor to active
    question: How do I promote a vendor so it can receive awards?
  - id: vendors.updateVendorAvailability
    intent: Update a vendor's availability
    question: How do I mark a vendor as available or unavailable?
  phrasing_ops: 7
  slug: opengov-vendors-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Admin Settings API from OpenGov — 1 operation(s) for admin settings.
  name: OpenGov Admin Settings API
  phrasing_intents:
  - id: adminSettings.getSettings
    intent: Get purchase order admin settings
    question: What admin settings are configured for a purchase order entity?
  - id: adminSettings.updateSettings
    intent: Update purchase order admin settings
    question: How do I stop an entity from allowing over-invoicing?
  phrasing_ops: 2
  slug: opengov-admin-settings-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Change Order API from OpenGov — 1 operation(s) for change order.
  name: OpenGov Change Order API
  phrasing_intents:
  - id: changeOrder.searchChangeOrders
    intent: Search purchase order change orders
    question: How do I find change orders for a purchase order?
  phrasing_ops: 1
  slug: opengov-change-order-api
- baseURL: https://api.bnp.opengov.com
  baseurl_source: contract
  description: Operations for retrieving Chart of Accounts data.
  name: OpenGov Chart Of Accounts API
  phrasing_intents:
  - id: listChartOfAccountsByEntity
    intent: List a city's chart of accounts
    question: Which chart of accounts does a city use for its budget?
  - id: getChartOfAccountsById
    intent: Describe a chart of accounts
    question: What is the name and type of a chart of accounts?
  - id: accountsByIds
    intent: Get accounts by account number
    question: Can I fetch several accounts by their account numbers?
  phrasing_ops: 3
  slug: opengov-chart-of-accounts-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Line Item API from OpenGov — 3 operation(s) for line item.
  name: OpenGov Line Item API
  phrasing_intents:
  - id: lineItem.create
    intent: Add a line item to a draft purchase order
    question: How do I add a line item to a purchase order that is still in draft?
  - id: lineItem.update
    intent: Update a line item on a draft purchase order
    question: Can I change the quantity or unit rate on a line item in a draft PO?
  - id: lineItem.delete
    intent: Remove a line item from a draft purchase order
    question: Can I delete a line item from a purchase order that is still in draft?
  - id: lineItem.close
    intent: Close line items on an issued purchase order
    question: How do I close several line items on an issued purchase order at once?
  phrasing_ops: 4
  slug: opengov-line-item-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Purchase Order API from OpenGov — 13 operation(s) for purchase order.
  name: OpenGov Purchase Order API
  phrasing_intents:
  - id: purchaseOrder.findById
    intent: Get a purchase order with its line items and splits
    question: Can I see the line items and account splits on a purchase order?
  - id: purchaseOrder.update
    intent: Update a draft purchase order's header
    question: Can I change the required date or payment terms on a draft PO?
  - id: purchaseOrder.delete
    intent: Delete a draft purchase order
    question: Can I delete a purchase order that is still in Draft status?
  - id: purchaseOrder.create
    intent: Create a draft purchase order
    question: How do I create a new purchase order in Draft status?
  - id: purchaseOrder.search
    intent: Search purchase orders
    question: Can I find purchase orders by status or vendor?
  - id: purchaseOrder.departmentPoCount
    intent: Count a department's non-draft purchase orders
    question: How many purchase orders does a department have that are not in Draft status?
  - id: purchaseOrder.submit
    intent: Submit a draft purchase order for approval
    question: How do I send a draft PO to approval?
  - id: purchaseOrder.approve
    intent: Approve a purchase order
    question: Can I approve a purchase order that is still pending approval?
  phrasing_ops: 15
  slug: opengov-purchase-order-api
artifact_total: 216
asyncapis:
- description: ''
  name: Opengov Permitting Licensing Webhooks
  slug: opengov-permitting-licensing-webhooks
collections:
- collection_type: open
  name: OpenGov Purchase Order Activity API
  slug: open-opengov-activity-api
- collection_type: open
  name: Permitting & Licensing Activity Logs API
  slug: open-opengov-activity-logs-api
- collection_type: open
  name: OpenGov Purchase Order Admin Settings API
  slug: open-opengov-adminsettings-api
- collection_type: open
  name: Permitting & Licensing Approval Steps API
  slug: open-opengov-approval-steps-api
- collection_type: open
  name: OpenGov Purchase Order Attachment API
  slug: open-opengov-attachment-api
- collection_type: open
  name: Opengov Attachment Limits API
  slug: open-opengov-attachmentlimits-api
- collection_type: open
  name: Opengov Attachments API
  slug: open-opengov-attachments-api
- collection_type: open
  name: Budgeting & Performance Budget API
  slug: open-opengov-budget-api
- collection_type: open
  name: Opengov Categories API
  slug: open-opengov-categories-api
- collection_type: open
  name: OpenGov Purchase Order Change Order API
  slug: open-opengov-changeorder-api
- collection_type: open
  name: OpenGov Purchase Order Change Order By Po API
  slug: open-opengov-changeorderbypo-api
- collection_type: open
  name: Budgeting & Performance Chart Of Accounts API
  slug: open-opengov-chartofaccounts-api
- collection_type: open
  name: Permitting & Licensing Checklist Results API
  slug: open-opengov-checklist-results-api
- collection_type: open
  name: Permitting & Licensing Checklist Templates API
  slug: open-opengov-checklist-templates-api
- collection_type: open
  name: Opengov Claims API
  slug: open-opengov-claims-api
- collection_type: open
  name: OpenGov Enterprise Asset Management Classes API
  slug: open-opengov-classes-api
- collection_type: open
  name: OpenGov Purchase Order Co Attachment API
  slug: open-opengov-coattachment-api
- collection_type: open
  name: OpenGov Purchase Order Co Comment API
  slug: open-opengov-cocomment-api
- collection_type: open
  name: OpenGov Enterprise Asset Management Commands API
  slug: open-opengov-commands-api
- collection_type: open
  name: OpenGov Purchase Order Comment API
  slug: open-opengov-comment-api
- collection_type: open
  name: Opengov Contracts API
  slug: open-opengov-contracts-api
- collection_type: open
  name: OpenGov Purchase Order Co Reason API
  slug: open-opengov-coreason-api
- collection_type: open
  name: OpenGov Purchase Order Co Surface Versions API
  slug: open-opengov-cosurfaceversions-api
- collection_type: open
  name: OpenGov Purchase Order Co Terms API
  slug: open-opengov-coterms-api
- collection_type: open
  name: OpenGov Purchase Order Co Terms Attachment API
  slug: open-opengov-cotermsattachment-api
- collection_type: open
  name: Opengov Datasets API
  slug: open-opengov-datasets-api
- collection_type: open
  name: Permitting & Licensing Departments API
  slug: open-opengov-departments-api
- collection_type: open
  name: Permitting & Licensing Document Steps API
  slug: open-opengov-document-steps-api
- collection_type: open
  name: Vendor Management Entity Custom Fields API
  slug: open-opengov-entity-custom-fields-api
- collection_type: open
  name: Vendor Management Entity Settings API
  slug: open-opengov-entity-settings-api
- collection_type: open
  name: Vendor Management Entity Users API
  slug: open-opengov-entity-users-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Event Types API
  slug: open-opengov-event-types-api
- collection_type: open
  name: Permitting & Licensing Fees API
  slug: open-opengov-fees-api
- collection_type: open
  name: Permitting & Licensing Files API
  slug: open-opengov-files-api
- collection_type: open
  name: OpenGov Purchase Order Gl Suggestions API
  slug: open-opengov-glsuggestions-api
- collection_type: open
  name: Open Data CKAN Action Group API
  slug: open-opengov-group-api
- collection_type: open
  name: Permitting & Licensing Inspection Events API
  slug: open-opengov-inspection-events-api
- collection_type: open
  name: Permitting & Licensing Inspection Results API
  slug: open-opengov-inspection-results-api
- collection_type: open
  name: Permitting & Licensing Inspection Steps API
  slug: open-opengov-inspection-steps-api
- collection_type: open
  name: Permitting & Licensing Inspection Type Templates API
  slug: open-opengov-inspection-type-templates-api
- collection_type: open
  name: Permitting & Licensing Inspection Types API
  slug: open-opengov-inspection-types-api
- collection_type: open
  name: OpenGov Purchase Order Invoice Sync API
  slug: open-opengov-invoicesync-api
- collection_type: open
  name: Permitting & Licensing Issued Documents API
  slug: open-opengov-issued-documents-api
- collection_type: open
  name: Permitting & Licensing Ledger Entries API
  slug: open-opengov-ledger-entries-api
- collection_type: open
  name: OpenGov Purchase Order Line Item API
  slug: open-opengov-lineitem-api
- collection_type: open
  name: Permitting & Licensing Location Flags API
  slug: open-opengov-location-flags-api
- collection_type: open
  name: Permitting & Licensing Locations API
  slug: open-opengov-locations-api
- collection_type: open
  name: OpenGov Purchase Order Operation Error API
  slug: open-opengov-operationerror-api
- collection_type: open
  name: Opengov Organization API
  slug: open-opengov-organization-api
- collection_type: open
  name: Open Data CKAN Action Package API
  slug: open-opengov-package-api
- collection_type: open
  name: Permitting & Licensing Payment Steps API
  slug: open-opengov-payment-steps-api
- collection_type: open
  name: OpenGov Purchase Order Print API
  slug: open-opengov-print-api
- collection_type: open
  name: Permitting & Licensing Projects API
  slug: open-opengov-projects-api
- collection_type: open
  name: OpenGov Purchase Order API
  slug: open-opengov-purchaseorder-api
- collection_type: open
  name: OpenGov Purchase Order Purchase Order Type API
  slug: open-opengov-purchaseordertype-api
- collection_type: open
  name: OpenGov Receipt Receipt Activity API
  slug: open-opengov-receiptactivity-api
- collection_type: open
  name: OpenGov Receipt Receipt Attachments API
  slug: open-opengov-receiptattachments-api
- collection_type: open
  name: OpenGov Receipt Receipt Comments API
  slug: open-opengov-receiptcomments-api
- collection_type: open
  name: OpenGov Receipt Receipts API
  slug: open-opengov-receipts-api
- collection_type: open
  name: OpenGov Receipt Receipt Surface Versions API
  slug: open-opengov-receiptsurfaceversions-api
- collection_type: open
  name: OpenGov Purchase Order Receipt Sync API
  slug: open-opengov-receiptsync-api
- collection_type: open
  name: Permitting & Licensing Record Additional Locations API
  slug: open-opengov-record-additional-locations-api
- collection_type: open
  name: Permitting & Licensing Record API
  slug: open-opengov-record-api
- collection_type: open
  name: Permitting & Licensing Record Applicant API
  slug: open-opengov-record-applicant-api
- collection_type: open
  name: Permitting & Licensing Record Attachments API
  slug: open-opengov-record-attachments-api
- collection_type: open
  name: Permitting & Licensing Record Change Requests API
  slug: open-opengov-record-change-requests-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Record Contacts API
  slug: open-opengov-record-contacts-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Record Form API
  slug: open-opengov-record-form-api
- collection_type: open
  name: Permitting & Licensing Record Forms API
  slug: open-opengov-record-forms-api
- collection_type: open
  name: Permitting & Licensing Record Guests API
  slug: open-opengov-record-guests-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Record Locations API
  slug: open-opengov-record-locations-api
- collection_type: open
  name: Permitting & Licensing Record Primary Location API
  slug: open-opengov-record-primary-location-api
- collection_type: open
  name: Permitting & Licensing Record Type Attachments API
  slug: open-opengov-record-type-attachments-api
- collection_type: open
  name: Permitting & Licensing Record Type Document Templates API
  slug: open-opengov-record-type-document-templates-api
- collection_type: open
  name: Permitting & Licensing Record Type Fees API
  slug: open-opengov-record-type-fees-api
- collection_type: open
  name: Permitting & Licensing Record Type Form API
  slug: open-opengov-record-type-form-api
- collection_type: open
  name: Permitting & Licensing Record Type Workflow API
  slug: open-opengov-record-type-workflow-api
- collection_type: open
  name: Permitting & Licensing Record Types API
  slug: open-opengov-record-types-api
- collection_type: open
  name: Permitting & Licensing Record Workflow Step Comments API
  slug: open-opengov-record-workflow-step-comments-api
- collection_type: open
  name: Permitting & Licensing Record Workflow Steps API
  slug: open-opengov-record-workflow-steps-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Records API
  slug: open-opengov-records-api
- collection_type: open
  name: Open Data CKAN Action Resource API
  slug: open-opengov-resource-api
- collection_type: open
  name: OpenGov Purchase Order Revisions API
  slug: open-opengov-revisions-api
- collection_type: open
  name: Vendor Management Saved Views API
  slug: open-opengov-saved-views-api
- collection_type: open
  name: OpenGov Purchase Order Spend Summary API
  slug: open-opengov-spendsummary-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Step Comments API
  slug: open-opengov-step-comments-api
- collection_type: open
  name: Permitting Licensing & Code Enforcement Steps API
  slug: open-opengov-steps-api
- collection_type: open
  name: OpenGov Purchase Order Surface Versions API
  slug: open-opengov-surfaceversions-api
- collection_type: open
  name: Open Data CKAN Action System API
  slug: open-opengov-system-api
- collection_type: open
  name: Open Data CKAN Action Tag API
  slug: open-opengov-tag-api
- collection_type: open
  name: Opengov Tags API
  slug: open-opengov-tags-api
- collection_type: open
  name: OpenGov Purchase Order Terms API
  slug: open-opengov-terms-api
- collection_type: open
  name: OpenGov Purchase Order Terms Attachment API
  slug: open-opengov-termsattachment-api
- collection_type: open
  name: Permitting & Licensing Transactions API
  slug: open-opengov-transactions-api
- collection_type: open
  name: Permitting & Licensing User Flags API
  slug: open-opengov-user-flags-api
- collection_type: open
  name: Permitting & Licensing Users API
  slug: open-opengov-users-api
- collection_type: open
  name: Vendor Management Vendor Imports API
  slug: open-opengov-vendor-imports-api
- collection_type: open
  name: Vendor Management Vendor Notes API
  slug: open-opengov-vendor-notes-api
- collection_type: open
  name: Vendor Management Vendor Search API
  slug: open-opengov-vendor-search-api
- collection_type: open
  name: Vendor Management Vendor Taskmaster API
  slug: open-opengov-vendor-taskmaster-api
- collection_type: open
  name: Vendor Management Vendor Recommendations API
  slug: open-opengov-vendorrecommendations-api
- collection_type: open
  name: Vendor Management Vendors API
  slug: open-opengov-vendors-api
common:
- group: company
  title: ''
  type: Blog
  url: https://opengov.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://opengov.com/feed/
- group: other
  href: https://artifacts.apis.io/opengov/capabilities/opengov-capability-edges.yml
  title: OpenGov Business Capability Map
  type: CapabilityMap
  url: capabilities/opengov-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/opengov/overlays/opengov-budgeting-performance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opengov-budgeting-performance-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/opengov/security/opengov-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opengov-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opengov/security/opengov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opengov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opengov/authentication/opengov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opengov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://opengov.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.opengov.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.opengov.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.opengov.com/catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.opengov.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.opengov.com
- group: company
  title: ''
  type: Blog
  url: https://opengov.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opengov
- group: start
  title: ''
  type: SignUp
  url: https://developer.opengov.com/applications
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.opengov.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opengov.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opengov.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.opengov.com/
- group: auth
  title: ''
  type: Security
  url: https://opengov.com/security/
- group: start
  href: https://artifacts.apis.io/opengov/sandbox/opengov-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opengov-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/opengov/changelog/opengov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opengov-changelog.yml
- group: design
  href: https://artifacts.apis.io/opengov/asyncapi/opengov-permitting-licensing-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opengov-permitting-licensing-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opengov/conventions/opengov-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opengov-conventions.yml
- group: design
  href: https://artifacts.apis.io/opengov/errors/opengov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opengov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opengov/lifecycle/opengov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opengov-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opengov/conformance/opengov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opengov-conformance.yml
- group: design
  href: https://artifacts.apis.io/opengov/data-model/opengov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opengov-data-model.yml
- group: build
  href: https://artifacts.apis.io/opengov/packages/opengov-packages.yml
  title: ''
  type: Packages
  url: packages/opengov-packages.yml
- group: agent
  href: https://artifacts.apis.io/opengov/well-known/opengov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opengov-well-known.yml
- group: agent
  href: https://artifacts.apis.io/opengov/llms/opengov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opengov-llms.txt
- group: agent
  href: https://artifacts.apis.io/opengov/mcp/opengov-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/opengov-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opengov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opengov/conventions/opengov-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opengov-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opengov/security/opengov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opengov-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opengov/scopes/opengov-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opengov-scopes.yml
- group: operate
  href: https://artifacts.apis.io/opengov/rate-limits/opengov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opengov-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/opengov/well-known/opengov-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/opengov-openid-configuration.json
- group: commercial
  href: https://artifacts.apis.io/opengov/terms/opengov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opengov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opengov/privacy/opengov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opengov-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opengov/eligibility/opengov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opengov-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/opengov/data-license/opengov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opengov-data-license.yml
created: '2026-08-04'
description: OpenGov builds cloud enterprise resource planning and public service software for state and local government, serving more than 2,000 communities across budgeting and performance, financial management, procurement and contract management, vendor management, permitting and licensing, enterprise asset management, tax and revenue, utility billing, grants management, 311 request management and open data. The OpenGov Public Service Platform exposes a public developer portal at developer.opengov.com with a catalog of ten OpenAPI 3.x definitions covering roughly 358 operations, an integration/app model with scoped permissions and per-integration API keys, a JSON:API-shaped Permitting & Licensing API, a webhook event catalog of 31 Permitting & Licensing events, SCIM 2.0 identity provisioning, and an in-browser API test console.
image: https://opengov.com/wp-content/uploads/2025/02/opengov-2025.svg
layout: provider
modified: '2026-10-06'
name: OpenGov
nav: Providers
network: true
overview: 'OpenGov publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 102 APIs, including Activity API, Activity Logs API, Approval Steps API, and 99 more. Tagged areas include Government, GovTech, Public Sector, Permitting, and Licensing.


  The OpenGov catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpenGov''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 36 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 0
  name: OpenGov Rate Limits
  slug: opengov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OpenGov API Rules
  rule_count: 58
  severity_counts:
    error: 32
    hint: 0
    info: 8
    warn: 18
  slug: opengov-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 13.3
      score: 43.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 41.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.37
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 60.9
    developer_ergonomics: 22.7
    discoverability: 78.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 102
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/opengov/opengov-2026-08-07T190607.png
security:
- kind: authentication
  name: OpenGov Authentication
  slug: opengov-authentication
  summary_line: apiKey/http/openIdConnect · 6 schemes
- kind: domain-security
  name: OpenGov Domain Security
  slug: opengov-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenGov Vulnerability Disclosure
  slug: opengov-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: OpenGov Trust Center
  slug: opengov-trust-center
  summary_line: SOC 2 Type 2, SOC 3, TX-RAMP, AZ RAMP, GovRAMP, GDPR, CCPA, CPRA, VPAT
skill_count: 5
skills:
- name: Look up a permit record by its public record number
  slug: opengov-lookup-permit-record
  url: https://artifacts.apis.io/opengov/skills/opengov-lookup-permit-record.md
- name: Onboard and promote a vendor
  slug: opengov-onboard-vendor
  url: https://artifacts.apis.io/opengov/skills/opengov-onboard-vendor.md
- name: Create, submit and issue a purchase order
  slug: opengov-purchase-order-approval
  url: https://artifacts.apis.io/opengov/skills/opengov-purchase-order-approval.md
- name: Schedule and record an inspection result
  slug: opengov-record-inspection-result
  url: https://artifacts.apis.io/opengov/skills/opengov-record-inspection-result.md
- name: Subscribe to OpenGov webhook events and verify signatures
  slug: opengov-subscribe-to-webhooks
  url: https://artifacts.apis.io/opengov/skills/opengov-subscribe-to-webhooks.md
slug: opengov
tags:
- Government
- GovTech
- Public Sector
- Permitting
- Licensing
- Procurement
- Budgeting
- Asset Management
- Vendor Management
- Open Data
- ERP
- Local Government
website: https://opengov.com
---
