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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-11-28'
api_count: 11
apis:
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The activity API from OpenGov — 1 operation(s) for activity.
  name: OpenGov Activity API
  slug: opengov-activity-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Activity Log APIs allow you to retrieve historical changes and actions performed on entities in the system. Activity logs track create, update, soft delete, and hard delete operations. Employee access
  name: OpenGov Activity Logs API
  slug: opengov-activity-logs-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Approval Steps are one step type that can be found in a record's workflow.
  name: OpenGov Approval Steps API
  slug: opengov-approval-steps-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The attachment API from OpenGov — 6 operation(s) for attachment.
  name: OpenGov Attachment API
  slug: opengov-attachment-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The attachmentLimits API from OpenGov — 2 operation(s) for attachmentlimits.
  name: OpenGov Attachment Limits API
  slug: opengov-attachmentlimits-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Attachments API from OpenGov — 5 operation(s) for attachments.
  name: OpenGov Attachments API
  slug: opengov-attachments-api
- baseURL: https://api.bnp.opengov.com
  baseurl_source: contract
  description: Operations for retrieving budget data.
  name: OpenGov Budget API
  slug: opengov-budget-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: The Categories API from OpenGov — 2 operation(s) for categories.
  name: OpenGov Categories API
  slug: opengov-categories-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The changeOrderByPo API from OpenGov — 10 operation(s) for changeorderbypo.
  name: OpenGov Change Order By Po API
  slug: opengov-changeorderbypo-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Inspection Results include Checklist Results for any checklist item that was inspected.
  name: OpenGov Checklist Results API
  slug: opengov-checklist-results-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Checklist Template is a single item in an Inspection Type Template's checklist.
  name: OpenGov Checklist Templates API
  slug: opengov-checklist-templates-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The claims API from OpenGov — 2 operation(s) for claims.
  name: OpenGov Claims API
  slug: opengov-claims-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Classes API from OpenGov — 3 operation(s) for classes.
  name: OpenGov Classes API
  slug: opengov-classes-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coAttachment API from OpenGov — 4 operation(s) for coattachment.
  name: OpenGov Co Attachment API
  slug: opengov-coattachment-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coComment API from OpenGov — 2 operation(s) for cocomment.
  name: OpenGov Co Comment API
  slug: opengov-cocomment-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Commands API from OpenGov — 1 operation(s) for commands.
  name: OpenGov Commands API
  slug: opengov-commands-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The comment API from OpenGov — 2 operation(s) for comment.
  name: OpenGov Comment API
  slug: opengov-comment-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: The Contracts API from OpenGov — 10 operation(s) for contracts.
  name: OpenGov Contracts API
  slug: opengov-contracts-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coReason API from OpenGov — 2 operation(s) for coreason.
  name: OpenGov Co Reason API
  slug: opengov-coreason-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coSurfaceVersions API from OpenGov — 1 operation(s) for cosurfaceversions.
  name: OpenGov Co Surface Versions API
  slug: opengov-cosurfaceversions-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coTerms API from OpenGov — 1 operation(s) for coterms.
  name: OpenGov Co Terms API
  slug: opengov-coterms-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The coTermsAttachment API from OpenGov — 2 operation(s) for cotermsattachment.
  name: OpenGov Co Terms Attachment API
  slug: opengov-cotermsattachment-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: '**Datasets** are collections of data that can be retrieved using the API. Datasets can be retrieved by using `GET` requests. The base url for datasets is `https://api.procurement.opengov.com/gateway/d'
  name: OpenGov Datasets API
  slug: opengov-datasets-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Department is a group of Record Types.
  name: OpenGov Departments API
  slug: opengov-departments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Document Steps are one step type that can be found in a record's workflow.
  name: OpenGov Document Steps API
  slug: opengov-document-steps-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The entity-custom-fields API from OpenGov — 2 operation(s) for entity-custom-fields.
  name: OpenGov Entity Custom Fields API
  slug: opengov-entity-custom-fields-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The entity-settings API from OpenGov — 1 operation(s) for entity-settings.
  name: OpenGov Entity Settings API
  slug: opengov-entity-settings-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The entity-users API from OpenGov — 1 operation(s) for entity-users.
  name: OpenGov Entity Users API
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
  slug: opengov-fees-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: 'Files in OpenGov Permitting & Licensing are managed in a two-step process: 1. **File Upload** - First, create a file entry to receive a pre-signed Azure Blob Storage URL - Use this URL to upload your '
  name: OpenGov Files API
  slug: opengov-files-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The glSuggestions API from OpenGov — 1 operation(s) for glsuggestions.
  name: OpenGov Gl Suggestions API
  slug: opengov-glsuggestions-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 0
  description: Groups are used to group datasets together in categories.
  name: OpenGov Group API
  slug: opengov-group-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: An Inspection Event is a single inspection appointment, during which one or more Inspection Results are typically created.
  name: OpenGov Inspection Events API
  slug: opengov-inspection-events-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: An Inspection Result is created for each Inspection Type inspected during an Inspection Event.
  name: OpenGov Inspection Results API
  slug: opengov-inspection-results-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Inspection Steps are one step type that can be found in a record's workflow.
  name: OpenGov Inspection Steps API
  slug: opengov-inspection-steps-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Inspection Type Templates can be added to Inspection Workflow Step Templates.
  name: OpenGov Inspection Type Templates API
  slug: opengov-inspection-type-templates-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: An Inspection Record Workflow Step has one or more Inspection Types.
  name: OpenGov Inspection Types API
  slug: opengov-inspection-types-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The invoiceSync API from OpenGov — 1 operation(s) for invoicesync.
  name: OpenGov Invoice Sync API
  slug: opengov-invoicesync-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Issued Documents API from OpenGov — 2 operation(s) for issued documents.
  name: OpenGov Issued Documents API
  slug: opengov-issued-documents-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Leger Entry is created for each Fee paid or refunded in a Transaction.
  name: OpenGov Ledger Entries API
  slug: opengov-ledger-entries-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Location Flags can be added to individual Locations to tag them with certain characteristics.
  name: OpenGov Location Flags API
  slug: opengov-location-flags-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Location can be added as the Primary Location or an Additional Location of a Record. A Location can be a Point, Segment, or Parcel.
  name: OpenGov Locations API
  slug: opengov-locations-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The operationError API from OpenGov — 1 operation(s) for operationerror.
  name: OpenGov Operation Error API
  slug: opengov-operationerror-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 0
  description: Organizations are used to create, manage and publish datasets.
  name: OpenGov Organization API
  slug: opengov-organization-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 0
  description: On early CKAN versions, datasets were called packages and this name has stuck in some places, specially internally and on API calls. Package has exactly the same meaning as dataset.
  name: OpenGov Package API
  slug: opengov-package-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Payment Steps are one step type that can be found in a record's workflow.
  name: OpenGov Payment Steps API
  slug: opengov-payment-steps-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The print API from OpenGov — 5 operation(s) for print.
  name: OpenGov Print API
  slug: opengov-print-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Project APIs allow you to work with projects that group related records
  name: OpenGov Projects API
  slug: opengov-projects-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The purchaseOrderType API from OpenGov — 1 operation(s) for purchaseordertype.
  name: OpenGov Purchase Order Type API
  slug: opengov-purchaseordertype-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptActivity API from OpenGov — 1 operation(s) for receiptactivity.
  name: OpenGov Receipt Activity API
  slug: opengov-receiptactivity-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptAttachments API from OpenGov — 6 operation(s) for receiptattachments.
  name: OpenGov Receipt Attachments API
  slug: opengov-receiptattachments-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptComments API from OpenGov — 2 operation(s) for receiptcomments.
  name: OpenGov Receipt Comments API
  slug: opengov-receiptcomments-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receipts API from OpenGov — 9 operation(s) for receipts.
  name: OpenGov Receipts API
  slug: opengov-receipts-api
- baseURL: https://api-receipts.procurement.opengov.com
  baseurl_source: contract
  description: The receiptSurfaceVersions API from OpenGov — 1 operation(s) for receiptsurfaceversions.
  name: OpenGov Receipt Surface Versions API
  slug: opengov-receiptsurfaceversions-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The receiptSync API from OpenGov — 1 operation(s) for receiptsync.
  name: OpenGov Receipt Sync API
  slug: opengov-receiptsync-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can be associated with up to 99 Additional Locations. Record Locations reference Locations.
  name: OpenGov Record Additional Locations API
  slug: opengov-record-additional-locations-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record represents a single permit or license application, code enforcement case, or business process in OpenGov Permitting & Licensing. Records are created in the Employee Portal and/or Citizen Port
  name: OpenGov Record API
  slug: opengov-record-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Applicant is the public user who submitted a Record and/or the primary public contact for the Record.
  name: OpenGov Record Applicant API
  slug: opengov-record-applicant-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can have attachments which either reference a Record Type Attachment or are ad-hoc. Each attachment can have one or more versions.
  name: OpenGov Record Attachments API
  slug: opengov-record-attachments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record Change Request represents a request from an employee to the applicant for changes to the form or attachments.
  name: OpenGov Record Change Requests API
  slug: opengov-record-change-requests-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can have one **Applicant** and up to 99 **Guests**. The Applicant is the public user who submitted a Record. The Applicant or any employee user can add Guests to a Record.
  name: OpenGov Record Contacts API
  slug: opengov-record-contacts-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's **Form** is based on its **Record Type**. A Form is comprised of **Fields** which are contained within **Sections**. Each Field is of a specific data Type, and has a **Label** and a **Value
  name: OpenGov Record Form API
  slug: opengov-record-form-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's Form is based on its Record Type. A Form is comprised of Fields which are contained within Sections. Each Field is of a specific data Type, and has a Label and a Value.
  name: OpenGov Record Forms API
  slug: opengov-record-forms-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Guests are additional users who need visibility into the permit/license process. This could include contractors, architects, property owners, or other stakeholders who need to track the applica
  name: OpenGov Record Guests API
  slug: opengov-record-guests-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can be associated with one **Primary Location** and up to 99 **Additional Locations**. Record Locations reference **Locations**.
  name: OpenGov Record Locations API
  slug: opengov-record-locations-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record can be associated with one Primary Location. Record Locations reference Locations.
  name: OpenGov Record Primary Location API
  slug: opengov-record-primary-location-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Type Attachments are templates that define the required and optional Attachments for a Record of a particular Record Type.
  name: OpenGov Record Type Attachments API
  slug: opengov-record-type-attachments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Type Document Templates provide the format and content of a particular document that should be issued in a Document Step.
  name: OpenGov Record Type Document Templates API
  slug: opengov-record-type-document-templates-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Record Type Fees define the calculation structure for individual fees charged on Payment Steps.
  name: OpenGov Record Type Fees API
  slug: opengov-record-type-fees-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Record Type Form is the form template for records of that Record Type.
  name: OpenGov Record Type Form API
  slug: opengov-record-type-form-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: The Record Type Workflow is the workflow template for records of that Record Type.
  name: OpenGov Record Type Workflow API
  slug: opengov-record-type-workflow-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record Type defines the configuration for individual Records of that Record Type.
  name: OpenGov Record Types API
  slug: opengov-record-types-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Step Comments APIs allow you to retrieve, add or remove comments on workflow steps of a record.
  name: OpenGov Record Workflow Step Comments API
  slug: opengov-record-workflow-step-comments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's Workflow is represented as a collection of **Steps**. Steps are automatically created on a Record at the time it is submitted, based on the Record Type Workflow defined for that Record's Ty
  name: OpenGov Record Workflow Steps API
  slug: opengov-record-workflow-steps-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: '**Records** are created in the OpenGov Permitting & Licensing Employee Portal and/or Citizen Portal. A **Record** can have a **Form**, a **Workflow**, one or more public **Contacts** (the applicant an'
  name: OpenGov Records API
  slug: opengov-records-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  description: A resource holds the data itself. A resource can be a CSV or Excel spreadsheet, XML file, PDF document, image file, linked data, etc. A dataset can contain any number of resources.
  name: OpenGov Resource API
  slug: opengov-resource-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The revisions API from OpenGov — 1 operation(s) for revisions.
  name: OpenGov Revisions API
  slug: opengov-revisions-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The saved-views API from OpenGov — 2 operation(s) for saved-views.
  name: OpenGov Saved Views API
  slug: opengov-saved-views-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The spendSummary API from OpenGov — 1 operation(s) for spendsummary.
  name: OpenGov Spend Summary API
  slug: opengov-spendsummary-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record Step can have **Comments**, which are visible to public Record Contacts, and **Internal Notes**, which are visible to employees only. Comments send Notifications to any employee assigned to a
  name: OpenGov Step Comments API
  slug: opengov-step-comments-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Record's Workflow is represented as a collection of **Steps**. Steps are automatically created on a Record at the time it is submitted, based on the Workflow Template defined in the Record Type sett
  name: OpenGov Steps API
  slug: opengov-steps-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The surfaceVersions API from OpenGov — 1 operation(s) for surfaceversions.
  name: OpenGov Surface Versions API
  slug: opengov-surfaceversions-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 1
  description: The system API from OpenGov — 1 operation(s) for system.
  name: OpenGov System API
  slug: opengov-system-api
- baseURL: https://cloudcity.ogopendata.com/api/3/action
  baseurl_source: contract
  conformant_ops: 1
  description: The tag API from OpenGov — 3 operation(s) for tag.
  name: OpenGov Tag API
  slug: opengov-tag-api
- baseURL: https://api.procurement.opengov.com
  baseurl_source: contract
  description: The Tags API from OpenGov — 18 operation(s) for tags.
  name: OpenGov Tags API
  slug: opengov-tags-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The terms API from OpenGov — 1 operation(s) for terms.
  name: OpenGov Terms API
  slug: opengov-terms-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The termsAttachment API from OpenGov — 2 operation(s) for termsattachment.
  name: OpenGov Terms Attachment API
  slug: opengov-termsattachment-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: A Transaction represents an individual payment or refund transaction on a Record.
  name: OpenGov Transactions API
  slug: opengov-transactions-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: User Flags can be added to individual Users to tag them with certain characteristics.
  name: OpenGov User Flags API
  slug: opengov-user-flags-api
- baseURL: https://api.plce.opengov.com/plce
  baseurl_source: declared
  description: Users can be attached to Records as the Applicant or as a Guest.
  name: OpenGov Users API
  slug: opengov-users-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-imports API from OpenGov — 7 operation(s) for vendor-imports.
  name: OpenGov Vendor Imports API
  slug: opengov-vendor-imports-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-notes API from OpenGov — 2 operation(s) for vendor-notes.
  name: OpenGov Vendor Notes API
  slug: opengov-vendor-notes-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-search API from OpenGov — 4 operation(s) for vendor-search.
  name: OpenGov Vendor Search API
  slug: opengov-vendor-search-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendor-taskmaster API from OpenGov — 3 operation(s) for vendor-taskmaster.
  name: OpenGov Vendor Taskmaster API
  slug: opengov-vendor-taskmaster-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendorRecommendations API from OpenGov — 1 operation(s) for vendorrecommendations.
  name: OpenGov Vendor Recommendations API
  slug: opengov-vendorrecommendations-api
- baseURL: https://api.vendor.opengov.com
  baseurl_source: contract
  description: The vendors API from OpenGov — 5 operation(s) for vendors.
  name: OpenGov Vendors API
  slug: opengov-vendors-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Admin Settings API from OpenGov — 1 operation(s) for admin settings.
  name: OpenGov Admin Settings API
  slug: opengov-admin-settings-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Change Order API from OpenGov — 1 operation(s) for change order.
  name: OpenGov Change Order API
  slug: opengov-change-order-api
- baseURL: https://api.bnp.opengov.com
  baseurl_source: contract
  description: Operations for retrieving Chart of Accounts data.
  name: OpenGov Chart Of Accounts API
  slug: opengov-chart-of-accounts-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Line Item API from OpenGov — 3 operation(s) for line item.
  name: OpenGov Line Item API
  slug: opengov-line-item-api
- baseURL: https://api-purchase-order.procurement.opengov.com
  baseurl_source: contract
  description: The Purchase Order API from OpenGov — 13 operation(s) for purchase order.
  name: OpenGov Purchase Order API
  slug: opengov-purchase-order-api
artifact_total: 217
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
  title: ''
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
random_paper: 12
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
scopes:
- name: OpenGov Scopes
  scope_count: 0
  slug: opengov-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.19
      facet: regulatory
      mean: 13.3
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 41.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.96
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
    contract_quality: 60.1
    developer_ergonomics: 23.2
    discoverability: 78.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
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
    score: 41.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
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
- name: Onboard and promote a vendor
  slug: opengov-onboard-vendor
- name: Create, submit and issue a purchase order
  slug: opengov-purchase-order-approval
- name: Schedule and record an inspection result
  slug: opengov-record-inspection-result
- name: Subscribe to OpenGov webhook events and verify signatures
  slug: opengov-subscribe-to-webhooks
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
