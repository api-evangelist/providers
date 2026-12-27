---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 72.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 273
  human_in_the_loop: 1
  name: Zuora Agentic Access
  operation_count: 446
  slug: zuora-agentic-access
  summary_line: 446 operations · 273 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Zuora v1 REST API provides complete coverage of Zuora Billing, Payments, and Platform features. It enables developers to automate billing operations, manage subscriptions, process payments, and in
  name: Zuora V1 API
  slug: v1-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Accounting Codes are commonly referred to as General Ledger Accounts or General Ledger Account Codes. In Zuora, the use of accounting codes are optional but recommended. This section contains the oper
  name: Zuora Accounting Codes API
  phrasing_intents:
  - id: POST_AccountingCode
    intent: Create an accounting code
    question: How do I add a new accounting code for my chart of accounts?
  - id: GET_AllAccountingCodes
    intent: List accounting codes
    question: What accounting codes are set up in my chart of accounts?
  - id: PUT_ActivateAccountingCode
    intent: Activate an accounting code
    question: How do I turn on an accounting code I created?
  - id: PUT_DeactivateAccountingCode
    intent: Deactivate an accounting code
    question: How do I stop using an accounting code without deleting it?
  - id: DELETE_AccountingCode
    intent: Delete an accounting code
    question: How do I remove an accounting code I no longer use?
  - id: GET_AccountingCode
    intent: Retrieve an accounting code
    question: What type and notes are set on a specific accounting code?
  - id: PUT_AccountingCode
    intent: Update an accounting code
    question: Can I change the notes on an accounting code?
  phrasing_ops: 7
  slug: zuora-accounting-codes-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A key step in configuring Finance is to create accounting periods in Zuora to match your company's financial calendar. This allows Zuora to produce reports and data exports organized by accounting per
  name: Zuora Accounting Periods API
  phrasing_intents:
  - id: PUT_CloseAccountingPeriod
    intent: Close an accounting period
    question: How do I close an accounting period so I can lock its books?
  - id: PUT_PendingCloseAccountingPeriod
    intent: Set an accounting period to pending close
    question: Can I put an accounting period into pending close before running its trial balance?
  - id: POST_AccountingPeriod
    intent: Create an accounting period
    question: How do I create a new accounting period?
  - id: GET_AllAccountingPeriods
    intent: List accounting periods
    question: Which accounting periods exist on my tenant?
  - id: GET_AccountingPeriod
    intent: Retrieve an accounting period
    question: What are the start and end dates of a specific accounting period?
  - id: PUT_UpdateAccountingPeriod
    intent: Update an accounting period
    question: Can I change the end date of an existing accounting period?
  - id: DELETE_AccountingPeriod
    intent: Delete an accounting period
    question: How do I delete an accounting period?
  - id: PUT_ReopenAccountingPeriod
    intent: Reopen a closed accounting period
    question: Can I reopen an accounting period that was closed?
  phrasing_ops: 9
  slug: zuora-accounting-periods-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Some operations in this section are similar to each other, but are provided for different use scenarios. You should choose the one that best suits your needs. For example, the [Create account](/v1-api
  name: Zuora Accounts API
  phrasing_intents:
  - id: POST_Account
    intent: Create a customer account with a payment method
    question: How do I create a new customer account with a credit card payment method?
  - id: GET_Account
    intent: Get basic account details
    question: What is the name and currency of a customer account?
  - id: PUT_Account
    intent: Update a customer account
    question: How do I change the payment terms on an existing customer account?
  - id: DELETE_Account
    intent: Delete a customer account
    question: How do I delete a customer account?
  - id: GET_AccountSummary
    intent: Get a customer account summary
    question: How much do I owe on a customer account, with subscriptions and payments?
  - id: GET_AcountPaymentMethods
    intent: List an account's payment methods
    question: Which payment methods are on file for a customer account?
  - id: GET_AcountDefaultPaymentMethod
    intent: Get an account's default payment method
    question: What is the default payment method on a customer account?
  phrasing_ops: 7
  slug: zuora-accounts-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Actions are operations that are batch in nature. For example, the "create", "update", "delete", and other operations allow changes to up-to 50 objects at a time. The "query" operation will return up-t
  name: Zuora Actions API
  phrasing_intents:
  - id: Action_POSTcreate
    intent: Create objects in bulk
    question: How do I create many accounts or subscriptions in one call?
  - id: Action_POSTdelete
    intent: Delete objects in bulk
    question: Can I delete many accounts or subscriptions at once?
  - id: Action_POSTquery
    intent: Query the billing data store
    question: How do I run a ZOQL query against billing data and pick specific fields?
  - id: Action_POSTqueryMore
    intent: Fetch the next page of a large query
    question: My query returned more than 2,000 results; how do I get the rest?
  - id: Action_POSTupdate
    intent: Update objects in bulk
    question: Can I update many accounts or subscriptions in one call?
  phrasing_ops: 5
  slug: zuora-actions-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Aggregate Query API (AQuA) is a REST API that executes multiple <a href="https://knowledgecenter.zuora.com/Zuora_Central_Platform/Query/Export_ZOQL" target="_blank">Export ZOQL</a> or <a href="htt
  name: Zuora Aggregate Queries API
  phrasing_intents:
  - id: POST_BatchQueryJob
    intent: Submit an aggregate query job
    question: How do I run a batch of ZOQL queries as one aggregate job?
  - id: GET_BatchQueryJob
    intent: Check an aggregate query job
    question: Has my aggregate query job finished yet?
  - id: DELETE_BatchQueryJob
    intent: Cancel a running aggregate query job
    question: How do I stop an aggregate query job that's still running?
  - id: GET_LastBatchQueryJob
    intent: Get the last completed aggregate query job
    question: What were the results of the most recent batch query for a partner project?
  phrasing_ops: 4
  slug: zuora-aggregate-queries-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'Zuora System Health dashboard for API (API dashboard) collects and displays data about API usage, failure, performance, and concurrency limit in near real time. It enables you to view all the APIs in '
  name: Zuora API Health API
  phrasing_intents:
  - id: GET_SystemHealthApiVolumeSummary
    intent: Summarize API request volume
    question: How many API requests did my tenant make in a time range?
  phrasing_ops: 1
  slug: zuora-api-health-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use attachments in Zuora to upload documents of various formats to associate additional information with accounts, subscriptions, invoices, credit memos, or debit memos. Example attachments could be p
  name: Zuora Attachments API
  phrasing_intents:
  - id: POST_Attachments
    intent: Attach a document to an account, subscription or invoice
    question: How do I upload a contract document onto a subscription in Zuora?
  - id: GET_AttachmentsList
    intent: List attachments on an account or invoice
    question: Which documents are attached to a subscription?
  - id: GET_Attachments
    intent: Get an attachment
    question: How do I look up one attachment by its ID?
  - id: PUT_Attachments
    intent: Rename an attachment or change its description
    question: Can I change the file name of an existing attachment?
  - id: DELETE_Attachments
    intent: Delete an attachment
    question: How do I remove a file from an account or subscription?
  phrasing_ops: 5
  slug: zuora-attachments-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use the Bill Run call to create ad hoc bill runs and Post, Cancel, Query, and Delete bill runs. For more information about bill runs, see <a href="https://knowledgecenter.zuora.com/Billing/Billing_and
  name: Zuora Bill Run API
  phrasing_intents:
  - id: POST_CreateBillRun
    intent: Create a bill run
    question: How do I bill a batch of accounts in one run?
  - id: PUT_PostBillRun
    intent: Post a completed bill run
    question: How do I post a bill run so invoices are created?
  - id: GET_BillRun
    intent: Retrieve a bill run
    question: What status is a particular bill run in?
  - id: DELETE_DeleteBillRun
    intent: Delete a bill run
    question: Can I delete a bill run that failed or was canceled?
  - id: PUT_CancelBillRun
    intent: Cancel a scheduled bill run
    question: How do I cancel a scheduled bill run?
  - id: POST_EmailBillingDocumentsfromBillRun
    intent: Email invoices from a bill run
    question: How do I email all invoices generated by a bill run?
  phrasing_ops: 6
  slug: zuora-bill-run-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Zuora System Health dashboard for Bill Run (Bill Run dashboard) collects and displays data about bill run usage, failure, and performance in near real time. Through the Bill Run dashboard, you can vie
  name: Zuora Bill Run Health API
  phrasing_intents:
  - id: GET_SystemHealthBillingDocVolumeSummary
    intent: Summarize billing document volume
    question: How many invoices and credit memos were generated in a time range?
  phrasing_ops: 1
  slug: zuora-bill-run-health-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'Billing documents include invoices, credit memos, and debit memos. **Note**: Credit memos and debit memos are only available if you have the <a href="https://knowledgecenter.zuora.com/Billing/Billing_'
  name: Zuora Billing Documents API
  phrasing_intents:
  - id: POST_GenerateBillingDocuments
    intent: Generate draft or posted invoices and credit memos
    question: How do I generate invoices and credit memos for an account?
  - id: GET_BillingDocuments
    intent: List billing documents for an account
    question: What invoices and credit memos exist for a customer?
  - id: POST_BillingDocumentFilesDeletionJob
    intent: Delete billing document PDF files for accounts
    question: How do I permanently delete all PDFs of billing documents for an account?
  - id: GET_BillingDocumentFilesDeletionJob
    intent: Check a billing document file deletion job
    question: Has my billing document file deletion job finished?
  phrasing_ops: 4
  slug: zuora-billing-documents-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'A billing preview run asynchronously generates a downloadable CSV file containing a preview of future invoice item data and credit memo item data for a batch of customer accounts. **Note**: Credit mem'
  name: Zuora Billing Preview Run API
  phrasing_intents:
  - id: POST_BillingPreviewRun
    intent: Preview future billing for customer accounts
    question: How do I forecast future invoices for a group of customers?
  - id: GET_BillingPreviewRun
    intent: Get a billing preview run's results
    question: Is my billing preview run finished?
  phrasing_ops: 2
  slug: zuora-billing-preview-run-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Zuora Billing product catalog is where you define your products and pricing. The product catalog's ability to handle sophisticated pricing models gives you the power to easily adapt your pricing t
  name: Zuora Catalog API
  phrasing_intents:
  - id: GET_Catalog
    intent: List products in the catalog
    question: What products are in the product catalog?
  - id: GET_Product
    intent: Get a product and its rate plans
    question: What rate plans and charges belong to a product?
  phrasing_ops: 2
  slug: zuora-catalog-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A catalog group is used to group a list of product rate plans with a specific grade.
  name: Zuora Catalog Groups API
  phrasing_intents:
  - id: POST_CreateCatalogGroup
    intent: Create a catalog group
    question: How do I group several product rate plans into one catalog group?
  - id: GET_ListAllCatalogGroups
    intent: List catalog groups
    question: Which catalog groups exist in my Zuora account?
  - id: GET_RetrieveCatalogGroup
    intent: Get a catalog group
    question: What rate plans are in a particular catalog group?
  - id: PUT_UpdateCatalogGroup
    intent: Update a catalog group
    question: How do I add a product rate plan to an existing catalog group?
  - id: DELETE_CatalogGroup
    intent: Delete a catalog group
    question: How do I delete a catalog group?
  phrasing_ops: 5
  slug: zuora-catalog-groups-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Configuration Templates in Zuora Deployment Manager enable you to configure your tenants in minutes by importing a templated metadata configuration file. This feature eliminates the need for long manu
  name: Zuora Configuration Templates API
  phrasing_intents:
  - id: POST_DeploymentTemplate
    intent: Create a deployment template
    question: How do I save a template of selected components for later migration?
  - id: GET_Templates
    intent: List deployment templates
    question: Which deployment templates have I saved for migrating settings?
  - id: GET_DeploymentTemplateDetail
    intent: Get a deployment template's details
    question: What components and settings are in a specific template?
  - id: DELETE_DeploymentTemplate
    intent: Delete a deployment template
    question: How do I remove a template I no longer need?
  - id: GET_DownloadDeploymentTemplate
    intent: Download a deployment template
    question: How do I download a template to use in a migration?
  - id: GET_SourceComponentDetails
    intent: List source tenant component details
    question: What settings, workflows and notifications exist in the source tenant?
  - id: POST_CompareTemplate
    intent: Compare settings between source and target tenants
    question: How do I compare the settings of a downloaded template against the target tenant?
  - id: POST_MigrateTenantSettings
    intent: Migrate settings to a target tenant
    question: How do I migrate selected settings to a target tenant?
  phrasing_ops: 8
  slug: zuora-configuration-templates-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Every time a contact is updated a snapshot is taken.
  name: Zuora Contact Snapshots API
  phrasing_intents:
  - id: GET_ContactSnapshot
    intent: Get a contact snapshot
    question: How do I see the details of a bill-to or sold-to contact snapshot?
  phrasing_ops: 1
  slug: zuora-contact-snapshots-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'A contact defines the customer who holds an account or who is otherwise a person to contact about an account. An account requires a contact for the `BillToId` and `SoldToId` fields before the account '
  name: Zuora Contacts API
  phrasing_intents:
  - id: PUT_ScrubContact
    intent: Scrub sensitive data from a contact
    question: How do I erase a contact's sensitive data before deleting it?
  - id: POST_CreateContact
    intent: Create a contact on an account
    question: How do I add a new contact to a customer account?
  - id: GET_Contact
    intent: Retrieve a contact
    question: What are the details of a specific contact?
  - id: PUT_Contact
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: DELETE_Contact
    intent: Delete a contact
    question: How do I delete a contact?
  phrasing_ops: 5
  slug: zuora-contacts-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Credit memos reduce invoice and account balances. By applying one or more credit memos to invoices with positive balances, you can reduce the invoice balances in the same way that applying a payment t
  name: Zuora Credit Memos API
  phrasing_intents:
  - id: POST_CreditMemoFromPrpc
    intent: Create a credit memo from a charge
    question: How do I issue a credit memo against a product rate plan charge?
  - id: GET_CreditMemos
    intent: List credit memos
    question: Which credit memos have been issued to a customer?
  - id: POST_CreateCreditMemos
    intent: Create credit memos from invoices or charges
    question: How do I create credit memos from invoices in bulk?
  - id: PUT_UpdateCreditMemos
    intent: Update several credit memos
    question: Can I update many credit memos in one request?
  - id: POST_CreditMemoFromInvoice
    intent: Create a credit memo from an invoice
    question: How do I credit an entire invoice to a customer?
  - id: GET_CreditMemo
    intent: Retrieve a credit memo
    question: What are the details of a specific credit memo?
  - id: PUT_UpdateCreditMemo
    intent: Update a credit memo
    question: How do I change the items on an existing credit memo?
  - id: DELETE_CreditMemo
    intent: Delete a credit memo
    question: Can I delete a credit memo that was already issued?
  phrasing_ops: 26
  slug: zuora-credit-memos-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Event Trigger service manages the business events and trigger conditions that are defined on [Zuora Business Object Model](http://knowledgecenter.zuora.com/BB_Introducing_Z_Business/D_Zuora_Busine
  name: Zuora Custom Event Triggers API
  phrasing_intents:
  - id: POST_EventTrigger
    intent: Create an event trigger
    question: How do I get an event fired when a subscription is created?
  - id: GET_EventTriggers
    intent: List event triggers
    question: Which event triggers are set up to fire when a subscription changes?
  - id: GET_EventTrigger
    intent: Get an event trigger
    question: What condition and event type does a specific event trigger use?
  - id: PUT_EventTrigger
    intent: Update an event trigger
    question: Can I change the condition of an existing event trigger?
  - id: DELETE_EventTrigger
    intent: Delete an event trigger
    question: How do I remove an event trigger I no longer need?
  phrasing_ops: 5
  slug: zuora-custom-event-triggers-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: If you use a custom exchange rate provider and upload rates with the Import Foreign Exchange Rates mass action, you can query custom foreign exchange rates from Zuora through API. This feature is in *
  name: Zuora Custom Exchange Rates API
  phrasing_intents:
  - id: GET_CustomExchangeRates
    intent: List custom exchange rates for a currency
    question: What custom exchange rates have I uploaded for a currency?
  phrasing_ops: 1
  slug: zuora-custom-exchange-rates-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'With Custom Objects service, you can define custom objects, extending the Zuora data model to accommodate your specific use cases. If you use Postman, you can import the custom objects endpoints as a '
  name: Zuora Custom Object Definitions API
  phrasing_intents:
  - id: GET_AllCustomObjectDefinitionsInNamespace
    intent: List custom object definitions
    question: What custom object types exist in my tenant?
  - id: POST_CustomObjectDefinitions
    intent: Create custom object definitions
    question: How do I import custom object definitions from another tenant?
  - id: GET_CustomObjectDefinitionByType
    intent: Get a custom object definition
    question: What fields does a particular custom object type have?
  - id: Delete_CustomObjectDefinitionByType
    intent: Delete a custom object definition
    question: Can I delete a custom object type that still has records?
  - id: POST_UpdateCustomObjectDefinition
    intent: Update custom object definitions
    question: How do I add a required field to a custom object?
  phrasing_ops: 5
  slug: zuora-custom-object-definitions-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: With Custom Objects service, you can submit a bulk job request to create, update, or delete custom object records in a batch. If you use Postman, you can import the custom objects endpoints as a colle
  name: Zuora Custom Object Jobs API
  phrasing_intents:
  - id: POST_CustomObjectBulkJob
    intent: Submit a bulk job on a custom object
    question: How do I bulk create or update records in a custom object?
  - id: GET_AllCustomObjectBulkJobs
    intent: List custom object bulk jobs
    question: Which bulk jobs have I submitted on my custom objects?
  - id: GET_CustomObjectBulkJob
    intent: Get a custom object bulk job
    question: What is the status of a custom object bulk job?
  - id: POST_UploadFileForCustomObjectBulkJob
    intent: Upload a CSV file for a custom object job
    question: How do I upload the CSV file for a custom object bulk job?
  - id: GET_CustomObjectBulkJobErrors
    intent: List errors for a custom object job
    question: Which records failed in my custom object bulk job?
  - id: PATCH_CustomObjectBulkJob
    intent: Cancel a custom object bulk job
    question: Can I cancel a custom object bulk job that is still pending?
  phrasing_ops: 6
  slug: zuora-custom-object-jobs-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: With Custom Objects service, you can create, update, delete and find custom object records. If you use Postman, you can import the custom objects endpoints as a collection into your Postman app and tr
  name: Zuora Custom Object Records API
  phrasing_intents:
  - id: POST_CustomObjectRecords
    intent: Create custom object records
    question: How do I create several custom object records in one call?
  - id: GET_AllRecordsForCustomObjectType
    intent: List records of a custom object
    question: How do I list all the records stored in a custom object?
  - id: GET_CustomObjectRecordByID
    intent: Retrieve a custom object record
    question: How do I fetch one custom object record by its ID?
  - id: PUT_CustomObjectRecord
    intent: Replace a custom object record
    question: How do I overwrite a custom object record entirely?
  - id: Patch_PartialUpdateCustomObjectRecord
    intent: Partially update a custom object record
    question: How do I change just one field on a custom object record?
  - id: Delete_CustomObjectRecordByID
    intent: Delete a custom object record
    question: How do I delete a custom object record by ID?
  - id: POST_CustomObjectRecordsBatchUpdateOrDelete
    intent: Batch update or delete custom object records
    question: How do I update or delete many custom object records in one call?
  phrasing_ops: 7
  slug: zuora-custom-object-records-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Open Payment Method (OPM) service is a framework developed by Zuora, which allows you to integrate your custom payment method to Zuora subscription, billing, and revenue management in a dynamic and fl
  name: Zuora Custom Payment Method Types API
  phrasing_intents:
  - id: POST_CreateDraftOpenPaymentMethodType
    intent: Create a draft custom payment method type
    question: How do I define a new payment method type before publishing it?
  - id: PUT_PublishOpenPaymentMethodType
    intent: Publish a custom payment method type
    question: How do I make a custom payment method type live?
  - id: PUT_UpdateOpenPaymentMethodType
    intent: Update a custom payment method type draft
    question: Can I change a custom payment method type after creating its draft?
  - id: GET_OpenPaymentMethodTypeRevision
    intent: Get a draft revision of a custom payment method type
    question: How do I inspect an earlier draft revision of a custom payment method type?
  - id: GET_OpenPaymentMethodTypePublish
    intent: Get a published custom payment method type
    question: What does a published custom payment method type look like?
  phrasing_ops: 5
  slug: zuora-custom-payment-method-types-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A custom scheduled event notification is evaluated at the scheduled time of the related scheduled event on a daily basis. If the date meets the combination of the base field and the notification param
  name: Zuora Custom Scheduled Events API
  phrasing_intents:
  - id: POST_ScheduledEvent
    intent: Create a scheduled event
    question: How do I send a notification every day at a set time?
  - id: GET_ScheduledEvents
    intent: List scheduled events
    question: Which scheduled events are set up in my tenant?
  - id: GET_ScheduledEventByID
    intent: Get a scheduled event
    question: When does a particular scheduled event run?
  - id: UPDATE_ScheduledEventByID
    intent: Update a scheduled event
    question: Can I change the time a scheduled event runs?
  - id: DELETE_ScheduledEventByID
    intent: Delete a scheduled event
    question: How do I remove a scheduled event?
  phrasing_ops: 5
  slug: zuora-custom-scheduled-events-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Data Labeling APIs help you to label your existing data with organization(s) in Zuora. Once you turned on Multi Org feature, if you don't label your existing data, they are simply unlabeled, and u
  name: Zuora Data Labeling API
  phrasing_intents:
  - id: POST_DataLabelingJob
    intent: Submit a data labeling job
    question: How do I label a set of accounts or users for data labeling?
  - id: GET_DataLabelingJob
    intent: Check a data labeling job's status
    question: Has my data labeling job finished?
  phrasing_ops: 2
  slug: zuora-data-labeling-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Data Query feature enables you to perform SQL queries in your Zuora tenant. To learn how to get started with Data Query, see [Overview of Data Query](https://knowledgecenter.zuora.com/DC_Developer
  name: Zuora Data Queries API
  phrasing_intents:
  - id: POST_DataQueryJob
    intent: Submit a data query
    question: How do I run a SQL query against Zuora data and get the results delivered?
  - id: GET_DataQueryJobs
    intent: List data query jobs
    question: Which data queries have I submitted and what status are they in?
  - id: GET_DataQueryJob
    intent: Check a data query job
    question: Has my submitted data query finished and where are the results?
  - id: DELETE_DataQueryJob
    intent: Cancel a data query job
    question: How do I stop a data query that is still running?
  phrasing_ops: 4
  slug: zuora-data-queries-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Debit memos increase the amount a customer owes. It is a separate document from the invoice. Debit memos can be used to correct undercharging on an invoice or to levy ad hoc charges outside the contex
  name: Zuora Debit Memos API
  phrasing_intents:
  - id: POST_DebitMemoFromPrpc
    intent: Create a debit memo from a charge
    question: How do I create a debit memo from a product rate plan charge?
  - id: PUT_UpdateDebitMemosDueDates
    intent: Update due dates of several debit memos
    question: Can I change the due dates of many debit memos in one request?
  - id: GET_DebitMemos
    intent: List debit memos
    question: Which debit memos have been issued to a customer?
  - id: POST_CreateDebitMemos
    intent: Create debit memos from invoices or charges
    question: How do I create debit memos from invoices in bulk?
  - id: PUT_UpdateDebitMemos
    intent: Update several debit memos
    question: Can I update basic and finance info on many debit memos in one request?
  - id: POST_DebitMemoFromInvoice
    intent: Create a debit memo from an invoice
    question: How do I create a debit memo from an invoice?
  - id: GET_DebitMemo
    intent: Retrieve a debit memo
    question: What are the details of a specific debit memo?
  - id: PUT_DebitMemo
    intent: Update a debit memo
    question: How do I change the due date or items on a single debit memo?
  phrasing_ops: 22
  slug: zuora-debit-memos-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Delivery Adjustments are used to handle end customer delivery complaints for the Delivery Pricing charge model. For more information, see <a href="https://knowledgecenter.zuora.com/Zuora_Billing/Bill_
  name: Zuora Delivery Adjustments API
  phrasing_intents:
  - id: Create_Adjustment
    intent: Create a delivery adjustment
    question: How do I record a delivery adjustment for a subscription?
  - id: GET_Subscription_Adjustments
    intent: List delivery adjustments on a subscription
    question: What delivery adjustments have been made to a subscription?
  - id: GET_Adjustment
    intent: Retrieve a delivery adjustment
    question: What are the details of one delivery adjustment?
  - id: Preview_Adjustment
    intent: Preview a delivery adjustment for deferred revenue
    question: How do I preview how deferred revenue adjustments will post before creating them?
  - id: PUT_CancelAdjustment
    intent: Cancel an unbilled delivery adjustment
    question: How do I cancel a delivery adjustment that hasn't been billed yet?
  phrasing_ops: 5
  slug: zuora-delivery-adjustments-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'You can use the [Describe an object](https://www.zuora.com/redocly-test/api-references/api/operation/GET_Describe/) operation to get a reference listing of each object that is available in your Zuora '
  name: Zuora Describe API
  phrasing_intents:
  - id: GET_Describe
    intent: Describe an object's fields
    question: What fields does a particular object in my tenant have?
  phrasing_ops: 1
  slug: zuora-describe-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: With the <a href="https://knowledgecenter.zuora.com/Zuora_Billing/Bill_your_customers/E-Invoicing" target="_blank">E-Invoicing</a> feature, Zuora supports electronic invoices through an integration wi
  name: Zuora E-Invoicing API
  phrasing_intents:
  - id: POST_EInvoicingServiceProvider
    intent: Add an e-invoicing service provider
    question: How do I connect a new e-invoicing provider to my account?
  - id: GET_EInvoicingServiceProviders
    intent: List e-invoicing service providers
    question: Which e-invoicing service providers can I connect to for e-invoicing?
  - id: GET_EInvoicingServiceProvider
    intent: Get an e-invoicing service provider
    question: What keys are stored for a particular e-invoicing provider?
  - id: PUT_UpdateEInvoicingServiceProvider
    intent: Update an e-invoicing service provider
    question: Can I rotate the API key on an existing e-invoicing provider?
  - id: DELETE_EInvoicingServiceProvider
    intent: Delete an e-invoicing service provider
    question: How do I remove an e-invoicing provider I no longer use?
  - id: POST_CreateEInvoicingBusinessRegion
    intent: Create an e-invoicing business region
    question: How do I register a new seller business region for e-invoicing?
  - id: GET_EInvoicingBusinessRegions
    intent: List e-invoicing business regions
    question: Which business regions are set up for e-invoicing?
  - id: GET_EInvoicingBusinessRegion
    intent: Get an e-invoicing business region
    question: What address and contact details are stored for a business region?
  phrasing_ops: 15
  slug: zuora-e-invoicing-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'Zuora System Health dashboard for Electronic Payments (Electronic Payment dashboard) collects and displays usage, failure, and performance data about electronic payments in near real time. It enables '
  name: Zuora Electronic Payments Health API
  phrasing_intents:
  - id: GET_SystemHealthPaymentVolumeSummary
    intent: Summarize electronic payment volume
    question: How many electronic payments went through my tenant last month?
  phrasing_ops: 1
  slug: zuora-electronic-payments-health-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: You can use the operations contained in this section to retrieve files such as export results, invoices, accounting period reports, and so on.
  name: Zuora Files API
  phrasing_intents:
  - id: GET_Files
    intent: Download a generated file
    question: How do I download an invoice export or accounting report file?
  phrasing_ops: 1
  slug: zuora-files-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Fulfillments are subordinate objects attached to their related order line item. Fulfillment items are subordinate objects attached to their related fulfillment. For more information, see <a href="http
  name: Zuora Fulfillments API
  phrasing_intents:
  - id: Create_Fulfillment
    intent: Create a fulfillment
    question: How do I record a shipment or delivery of a product to a customer?
  - id: GET_Fulfillment
    intent: Get a fulfillment
    question: What carrier and tracking number are on a fulfillment?
  - id: PUT_Fulfillment
    intent: Update a fulfillment
    question: How do I change the tracking number on a fulfillment?
  - id: Delete_Fulfillment
    intent: Delete a fulfillment
    question: Can I delete a fulfillment that is still in progress?
  - id: Create_FulfillmentItem
    intent: Create a fulfillment item
    question: How do I add a line item to a fulfillment?
  - id: GET_FulfillmentItem
    intent: Get a fulfillment item
    question: What is the description of a fulfillment item?
  - id: PUT_FulfillmentItem
    intent: Update a fulfillment item
    question: How do I change the description of a fulfillment item?
  - id: Delete_FulfillmentItem
    intent: Delete a fulfillment item
    question: How do I remove a single line item from a fulfillment?
  phrasing_ops: 8
  slug: zuora-fulfillments-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Hosted payment pages allow your customers to set up a payment method, such as providing a credit card. Since it only handles the payment method, it is suitable for a simple workflow or a complex multi
  name: Zuora Hosted Pages API
  phrasing_intents:
  - id: Get_HostedPages
    intent: List hosted payment pages
    question: Which hosted payment pages are configured in my tenant?
  phrasing_ops: 1
  slug: zuora-hosted-pages-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: An import uploads content, especially when you have a large amount of content. The Import object contains all of the information you need to upload content, such as a large number of usage records.
  name: Zuora Imports API
  phrasing_intents:
  - id: Object_GETImport
    intent: Get a data import
    question: How do I look up a data import by its ID?
  - id: Object_POSTImport
    intent: Create a data import
    question: How do I upload a file to be imported into Zuora?
  phrasing_ops: 2
  slug: zuora-imports-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use invoice schedules to trigger invoice generation processes. For more information about invoice schedules, see <a href="https://knowledgecenter.zuora.com/Billing/Billing_and_Payments/Billing_Schedul
  name: Zuora Invoice Schedules API
  phrasing_intents:
  - id: POST_CreateInvoiceSchedule
    intent: Create an invoice schedule
    question: How do I bill several subscriptions together on a recurring schedule?
  - id: PUT_UpdateInvoiceSchedule
    intent: Update an invoice schedule
    question: How do I change the next run date of an invoice schedule?
  - id: GET_InvoiceSchedule
    intent: Retrieve an invoice schedule
    question: What subscriptions and orders are on a given invoice schedule?
  - id: DELETE_InvoiceSchedule
    intent: Delete an invoice schedule
    question: How do I cancel an invoice schedule that hasn't run yet?
  - id: PUT_PauseInvoiceSchedule
    intent: Pause an invoice schedule
    question: How do I stop an invoice schedule from running automatically?
  - id: PUT_ResumeInvoiceSchedule
    intent: Resume an invoice schedule
    question: How do I restart a paused invoice schedule?
  - id: POST_ExecuteInvoiceSchedule
    intent: Run an invoice schedule immediately
    question: How do I generate an invoice from a schedule right now?
  phrasing_ops: 7
  slug: zuora-invoice-schedules-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Invoices provides information about customers' accounts for invoices, for examples, dates, status, and amounts. For more information about invoices, see <a href="https://knowledgecenter.zuora.com/Bill
  name: Zuora Invoices API
  phrasing_intents:
  - id: POST_StandaloneInvoices
    intent: Create many standalone invoices at once
    question: Can I create several standalone invoices for one-off charges in a single request?
  - id: POST_StandaloneInvoice
    intent: Create one standalone invoice
    question: How do I bill a customer for a one-time product or service?
  - id: PUT_BatchUpdateInvoices
    intent: Update many invoices in one call
    question: Can I edit several invoices with a single request?
  - id: POST_PostInvoices
    intent: Post several invoices
    question: Can I post many invoices so they can be paid?
  - id: PUT_UpdateInvoice
    intent: Update one invoice
    question: Can I change the due date on a single invoice?
  - id: DELETE_DeleteInvoice
    intent: Delete an invoice
    question: Can I delete an invoice that was created by mistake?
  - id: Get_GetInvoice
    intent: Retrieve an invoice
    question: What is the amount and status of a specific invoice?
  - id: GET_InvoiceApplicationParts
    intent: List payments and credit memos applied to an invoice
    question: Which payments or credit memos have been applied to an invoice?
  phrasing_ops: 17
  slug: zuora-invoices-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use journal runs to automatically create summary journal entities that are suitable for importing into your general ledger system. For more information about journal runs, see <a href="https://knowled
  name: Zuora Journal Runs API
  phrasing_intents:
  - id: POST_JournalRun
    intent: Create a journal run
    question: How do I create a journal run for a set of transaction types?
  - id: GET_JournalRun
    intent: Get a journal run
    question: What is the status of a journal run?
  - id: DELETE_JournalRun
    intent: Delete a canceled journal run
    question: Can I delete a journal run that has already been canceled?
  - id: PUT_JournalRun
    intent: Cancel a journal run
    question: How do I cancel a journal run that hasn't finished yet?
  phrasing_ops: 4
  slug: zuora-journal-runs-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use mass updater to perform mass actions more easily. For more information about mass updater, see <a href="https://knowledgecenter.zuora.com/Billing/Finance/Mass_Updater" target="_blank">Mass Updater
  name: Zuora Mass Updater API
  phrasing_intents:
  - id: POST_MassUpdater
    intent: Run a mass action on a CSV file
    question: How do I run a mass action on a large set of records through the API?
  - id: GET_MassUpdater
    intent: Get the results of a mass action
    question: Did my mass action finish, and which records succeeded or failed?
  - id: PUT_MassUpdater
    intent: Stop a mass action in progress
    question: Can I cancel a mass action that is still processing?
  phrasing_ops: 3
  slug: zuora-mass-updater-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Notifications are the actions taken to inform users or call third-party endpoints when a certain event happens. Typical actions include emails and callouts. Callouts typically refer to HTTP invocation
  name: Zuora Notifications API
  phrasing_intents:
  - id: POST_Create_Notification_Definition
    intent: Create a custom notification definition
    question: How do I create a notification that fires when a custom event happens?
  - id: GET_Query_Notification_Definitions
    intent: List custom notification definitions
    question: Which custom notifications are defined for a particular event type?
  - id: PUT_Update_Notification_Definition
    intent: Update a notification definition
    question: Can I deactivate a notification definition without deleting it?
  - id: GET_Get_Notification_Definition
    intent: Get a custom notification definition
    question: What event type and filter does a specific notification definition use?
  - id: DELETE_Delete_Notification_Definition
    intent: Delete a custom notification definition
    question: How do I remove a custom notification definition?
  - id: POST_Create_Email_Template
    intent: Create an email template
    question: How do I create an email template for a custom event?
  - id: GET_Query_Email_Templates
    intent: List email templates
    question: Which email templates exist for a given event type?
  - id: POST_CreateOrUpdateEmailTemplates
    intent: Create or update email templates in bulk
    question: Can I import a batch of email templates at once?
  phrasing_ops: 17
  slug: zuora-notifications-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use offers to define different product packages with multiple prices for all charge types across different geographic regions, sales areas, customers, or billing frequencies, for example. The Offer ob
  name: Zuora Offers API
  phrasing_intents:
  - id: POST_CreateOffer
    intent: Create an offer
    question: How do I create a new offer with a start and end time?
  - id: GET_ListOffers
    intent: List offers
    question: What offers are available in my account?
  - id: GET_RetrieveOffer
    intent: Get an offer
    question: What are the details of a specific offer?
  - id: DELETE_Offer
    intent: Delete an offer
    question: How do I delete an offer?
  phrasing_ops: 4
  slug: zuora-offers-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use operations to generate invoices and credit memos, collect payments for posted invoices, and generate previews of future invoice items for customer accounts.
  name: Zuora Operations API
  phrasing_intents:
  - id: POST_TransactionInvoicePayment
    intent: Invoice and collect payments for an account
    question: How do I generate invoices and collect payments for a customer account in one step?
  - id: POST_BillingPreview
    intent: Preview future charges for an account
    question: How much will a customer be billed from now until a future date?
  - id: GET_OperationJob
    intent: Check the status of an invoice deletion job
    question: Has the invoice deletion operation I started finished?
  phrasing_ops: 3
  slug: zuora-operations-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: You need to have the [Orders](https://knowledgecenter.zuora.com/Zuora_Billing/Subscriptions/Orders) or [Orders Harmonization](https://knowledgecenter.zuora.com/Zuora_Billing/Subscriptions/Orders/Order
  name: Zuora Order Actions API
  phrasing_intents:
  - id: PUT_OrderActions
    intent: Update an order action
    question: Can I change the reason on an order action?
  phrasing_ops: 1
  slug: zuora-order-actions-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use order line item to launch non-subscription and unified monetization business models in Zuora, in addition to subscription business models. For more information about order line items, see <a href=
  name: Zuora Order Line Items API
  phrasing_intents:
  - id: GET_OrderLineItem
    intent: Get an order line item
    question: How do I look up one order line item by its ID?
  - id: PUT_OrderLineItem
    intent: Update an order line item
    question: How do I change the quantity or price on an order line item?
  - id: Post_OrderLineItems
    intent: Update many order line items at once
    question: How do I bulk update several order line items in one request?
  phrasing_ops: 3
  slug: zuora-order-line-items-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Orders are contractual agreements between merchants and customers. For more information about Orders, see <a href="https://knowledgecenter.zuora.com/Billing/Subscriptions/Orders" target="_blank">Order
  name: Zuora Orders API
  phrasing_intents:
  - id: POST_PreviewOrder
    intent: Preview an order before creating it
    question: Can I preview what an order will look like before I create it?
  - id: POST_PreviewOrderAsynchronously
    intent: Preview an order in the background
    question: Can I preview an order without waiting for the result?
  - id: POST_Order
    intent: Create a subscription order
    question: How do I create a subscription order with order line items?
  - id: GET_AllOrders
    intent: List orders
    question: Which orders have been created in my account?
  - id: POST_CreateOrderAsynchronously
    intent: Create an order in the background
    question: Can I submit an order to be created asynchronously?
  - id: GET_Order
    intent: Retrieve an order
    question: What are the details of a specific order?
  - id: DELETE_Order
    intent: Delete an order
    question: Can I delete an order I no longer need?
  - id: PUT_Order
    intent: Update an order
    question: Can I change the line items on an order after creating it?
  phrasing_ops: 18
  slug: zuora-orders-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Delayed Capture feature allows you to authorize the availability of funds for a transaction but delay the capture of funds until a later time. You can use the [Create authorization](/api-reference
  name: Zuora Payment Authorization API
  phrasing_intents:
  - id: POST_CreateAuthorization
    intent: Authorize funds on a payment method
    question: How do I hold funds on a card before capturing them?
  - id: POST_CancelAuthorization
    intent: Void an authorisation on a payment method
    question: Can I cancel an authorization without capturing it?
  phrasing_ops: 2
  slug: zuora-payment-authorization-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Gateway reconciliation is the process of verifying that the electronic payment and refund transactions processed in Zuora match the transactions reported by the gateway. For example, if Zuora processe
  name: Zuora Payment Gateway Reconciliation API
  phrasing_intents:
  - id: POST_SettlePayment
    intent: Settle a payment
    question: How do I mark a payment as settled after the gateway confirms it?
  - id: POST_RejectPayment
    intent: Reject a payment and refund it
    question: How do I reject a payment that failed to settle and get a refund?
  - id: POST_ReversePayment
    intent: Reverse a settled payment
    question: How do I reverse a payment that was already settled?
  - id: POST_ReconcileRefund
    intent: Reconcile a refund
    question: How do I reconcile a refund when the gateway sends reconciliation data?
  phrasing_ops: 4
  slug: zuora-payment-gateway-reconciliation-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use payment gateways to pass authorization, payments, and settlement data securely to and from the merchant's website to the merchant's processor. For more information about payment gateways, see <a h
  name: Zuora Payment Gateways API
  phrasing_intents:
  - id: GET_Paymentgateways
    intent: List payment gateways
    question: Which payment gateways are available for processing payments?
  phrasing_ops: 1
  slug: zuora-payment-gateways-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A Payment Method Snapshot is a copy of the particular Payment Method used in a transaction. If the Payment Method is deleted, the Snapshot continues to retain the data used in each of the past transac
  name: Zuora Payment Method Snapshots API
  phrasing_intents:
  - id: Object_GETPaymentMethodSnapshot
    intent: Get a payment method snapshot
    question: What did a customer's payment method look like at the time of a past transaction?
  phrasing_ops: 1
  slug: zuora-payment-method-snapshots-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'The PaymentMethodTransactionLog object contains payment method transaction log data. You can use the [CRUD: Retrieve a payment method transaction log](https://www.zuora.com/redocly-test/api-references'
  name: Zuora Payment Method Transaction Logs API
  phrasing_intents:
  - id: Object_GETPaymentMethodTransactionLog
    intent: Get a payment method transaction log
    question: Where can I see the transaction history for a payment method?
  phrasing_ops: 1
  slug: zuora-payment-method-transaction-logs-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Zuora Payment Method Updater (PMU) enables merchants to automatically incorporate changes made to a customer's credit cards. For more information about Zuora PMU, see <a href="https://knowledgecenter.
  name: Zuora Payment Method Updater API
  phrasing_intents:
  - id: POST_PaymentMethodUpdaterBatch
    intent: Create a batch of payment method updaters
    question: How do I set up automatic card updates for all my accounts on a given billing cycle day?
  - id: GET_PaymentMethodUpdaterInstances
    intent: List payment method updaters
    question: Which payment method updaters are set up on my tenant?
  phrasing_ops: 2
  slug: zuora-payment-method-updater-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Payment methods represents payment method details associated with a customer account.
  name: Zuora Payment Methods API
  phrasing_intents:
  - id: POST_PaymentMethods
    intent: Create a payment method
    question: How do I add a credit card to a customer's account?
  - id: POST_PaymentMethodsDecryption
    intent: Create a payment method from an Apple Pay token
    question: Can I create a credit card payment method from an Apple Pay token in one call?
  - id: PUT_PaymentMethod
    intent: Update a payment method
    question: How do I change the billing address on a payment method?
  - id: GET_PaymentMethod
    intent: Retrieve a payment method
    question: What details are stored on a payment method?
  - id: DELETE_PaymentMethods
    intent: Delete a payment method
    question: How do I remove a credit card from a customer's account?
  - id: PUT_VerifyPaymentMethods
    intent: Verify a payment method
    question: How do I confirm a credit card is valid before charging it?
  - id: PUT_ScrubPaymentMethods
    intent: Scrub sensitive data from a payment method
    question: How do I anonymize a payment method's sensitive data?
  - id: POST_CreateStoredCredentialProfile
    intent: Create a stored credential profile on a payment method
    question: How do I create a stored credential profile for a card on file?
  phrasing_ops: 15
  slug: zuora-payment-methods-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use payment runs to collect payments using electronic payment methods, for example, credit cards and ACH. For more information about payment runs, see <a href="https://knowledgecenter.zuora.com/Billin
  name: Zuora Payment Runs API
  phrasing_intents:
  - id: POST_PaymentRun
    intent: Create a payment run
    question: How do I collect payments for a batch of accounts in one payment run?
  - id: GET_PaymentRuns
    intent: List payment runs
    question: Which payment runs have been processed in Zuora?
  - id: PUT_PaymentRun
    intent: Update a payment run
    question: Can I change the target date of a payment run that hasn't executed yet?
  - id: GET_PaymentRun
    intent: Retrieve a payment run
    question: What are the details of a specific payment run?
  - id: DELETE_PaymentRun
    intent: Delete a payment run
    question: Can I delete a payment run that failed or was canceled?
  - id: GET_PaymentRunSummary
    intent: Get a payment run summary
    question: How much was collected in a payment run?
  - id: GET_PaymentRunData
    intent: Get a payment run's processing results
    question: What were the results of each account in a payment run?
  phrasing_ops: 7
  slug: zuora-payment-runs-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use payment schedules to split invoice or account balances into several installments and automatically process payments for the installments. For more information about payment schedules, see <a href=
  name: Zuora Payment Schedules API
  phrasing_intents:
  - id: POST_PaymentSchedule
    intent: Create a payment schedule
    question: How do I set up recurring payments for a customer?
  - id: GET_PaymentSchedules
    intent: List a customer's payment schedules
    question: Which payment schedules does a customer have set up?
  - id: POST_PaymentSchedules
    intent: Create many payment schedules at once
    question: Can I create several payment schedules in one request?
  - id: GET_PaymentSchedule
    intent: Get a payment schedule
    question: What are the details of one payment schedule?
  - id: PUT_PaymentSchedule
    intent: Update a payment schedule
    question: Can I change the amount or currency of an existing payment schedule?
  - id: PUT_PaymentScheduleUpdatePreview
    intent: Preview changes to a payment schedule
    question: Will changing a payment schedule's period reschedule its pending items?
  - id: PUT_CancelPaymentSchedule
    intent: Cancel a payment schedule
    question: How do I stop a payment schedule from collecting?
  - id: POST_AddItemsToCustomPaymentSchedule
    intent: Add items to a custom payment schedule
    question: Can I add more payment schedule items to a custom schedule?
  phrasing_ops: 14
  slug: zuora-payment-schedules-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use payment transaction logs to export logs of all transactions from Zuora to the Gateway for Payments.
  name: Zuora Payment Transaction Logs API
  phrasing_intents:
  - id: Object_GETPaymentTransactionLog
    intent: Get a payment transaction log
    question: What happened in a specific payment transaction?
  phrasing_ops: 1
  slug: zuora-payment-transaction-logs-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use payments to process payments, for example, automate recurring payments, manage overpayments, and create refunds. For more information about payments, see <a href="https://knowledgecenter.zuora.com
  name: Zuora Payments API
  phrasing_intents:
  - id: POST_CreatePayment
    intent: Create a payment
    question: How do I record a payment from a customer?
  - id: GET_RetrieveAllPayments
    intent: List payments across all accounts
    question: How do I see every payment made across all my customer accounts?
  - id: PUT_UpdatePayment
    intent: Update a payment
    question: How do I change the comment on an existing payment?
  - id: GET_Payment
    intent: Retrieve a payment
    question: How do I look up one payment by its ID?
  - id: DELETE_Payment
    intent: Delete a payment
    question: How do I delete a payment that was recorded by mistake?
  - id: PUT_TransferPayment
    intent: Transfer an unapplied payment
    question: How do I move an unapplied payment to a different customer account?
  - id: PUT_ApplyPayment
    intent: Apply an unapplied payment to invoices
    question: How do I apply an unapplied payment to open invoices?
  - id: PUT_CancelPayment
    intent: Cancel a payment
    question: How do I cancel a payment that hasn't been applied yet?
  phrasing_ops: 15
  slug: zuora-payments-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Prepaid with Drawdown feature is a pricing model for consumption-based services, such as data storage. Under this model, customers pay upfront to receive a number of units, usually for a period of
  name: Zuora Prepaid with Drawdown API
  phrasing_intents:
  - id: POST_Rollover
    intent: Transfer prepaid funds to the next validity period
    question: How do I move prepaid balance funds forward to the next validity period?
  - id: POST_ReverseRollover
    intent: Reverse a prepaid fund rollover
    question: Can I undo a prepaid fund rollover I already triggered?
  phrasing_ops: 2
  slug: zuora-prepaid-with-drawdown-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use price book items to define as many price points as needed for an individual product rate plan charge without the need of duplicating the product rate plan and rate plan charges in your catalog. Th
  name: Zuora Price Book Items API
  phrasing_intents:
  - id: POST_CreatePriceBookItem
    intent: Create a price book item
    question: How do I add a new price book item for a product charge?
  - id: GET_ListPriceBookItems
    intent: List price book items
    question: Which price book items are available in my account?
  - id: GET_RetrievePriceBookItem
    intent: Get a price book item
    question: What price and currency does a specific price book item have?
  - id: PUT_UpdatePriceBookItem
    intent: Update a price book item
    question: How do I change the overage price on an existing price book item?
  - id: DELETE_PriceBookItem
    intent: Delete a price book item
    question: How do I remove a price book item I no longer sell?
  phrasing_ops: 5
  slug: zuora-price-book-items-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Use product charge definitions to define the attributes that can determine the charge behavior, such as billing attributes, pricing attributes, taxation attributes, or accounting attributes. The Produ
  name: Zuora Product Charge Definitions API
  phrasing_intents:
  - id: POST_CreateProductChargeDefinition
    intent: Create a product charge definition
    question: How do I define a charge that bills recurring or one-time?
  - id: GET_RetrieveProductChargeDefinitions
    intent: List product charge definitions
    question: Which product charge definitions exist for a given charge?
  - id: POST_CreateProductChargeDefinitionBulk
    intent: Create many product charge definitions at once
    question: Can I create up to 1000 charge definitions for one charge in a single request?
  - id: PUT_UpdateProductChargeDefinitionBulk
    intent: Update many product charge definitions at once
    question: Can I update several product charge definitions in one request?
  - id: GET_RetrieveProductChargeDefinition
    intent: Get one product charge definition
    question: What billing period and pricing does a specific charge definition use?
  - id: PUT_UpdateProductChargeDefinition
    intent: Update one product charge definition
    question: Can I change the billing period of an existing charge definition?
  - id: DELETE_ProductChargeDefnition
    intent: Delete a product charge definition
    question: Can I delete a charge definition I no longer need?
  phrasing_ops: 7
  slug: zuora-product-charge-definitions-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: To manage product rate plan charge tiers, use the [Product Rate Plan Charges](/v1-api-reference/api/product-rate-plan-charges) operations instead to update the corresponding product rate plan charge w
  name: Zuora Product Rate Plan Charge Tiers API
  phrasing_intents:
  - id: Object_GETProductRatePlanChargeTier
    intent: Get a product rate plan charge tier
    question: How do I look up one tier of a product rate plan charge?
  - id: Object_PUTProductRatePlanChargeTier
    intent: Update a product rate plan charge tier's price
    question: How do I change the price of a tier on a product rate plan charge?
  phrasing_ops: 2
  slug: zuora-product-rate-plan-charge-tiers-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A product rate plan charge represents a charge model or a set of fees associated with a product rate plan, which is the part of a product that your customers subscribe to. Each product rate plan can h
  name: Zuora Product Rate Plan Charges API
  phrasing_intents:
  - id: GET_RetrieveProductRatePlanCharge
    intent: Get a product rate plan charge
    question: How do I look up a product rate plan charge by its key?
  - id: Object_POSTProductRatePlanCharge
    intent: Create a product rate plan charge
    question: How do I add a one-time, recurring or usage charge to a product rate plan?
  - id: Object_GETProductRatePlanCharge
    intent: Retrieve a rate plan charge by its ID
    question: How do I look up a billing charge on a product rate plan using its ID?
  - id: Object_PUTProductRatePlanCharge
    intent: Update a product rate plan charge
    question: How do I change the billing period or timing of a charge on a product rate plan?
  - id: Object_DELETEProductRatePlanCharge
    intent: Delete a product rate plan charge
    question: How do I remove a charge from a product rate plan?
  phrasing_ops: 5
  slug: zuora-product-rate-plan-charges-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'Use product rate plan definitions to reuse charges in different product rate plans. The Product Rate Plan Definition object is in the **Early Adopter** phase. We are actively soliciting feedback from '
  name: Zuora Product Rate Plan Definitions API
  phrasing_intents:
  - id: POST_CreateProductRatePlanDefinition
    intent: Add a charge to a product rate plan
    question: How do I add a charge to a product rate plan?
  - id: GET_RetrieveProductRatePlanDefinitions
    intent: List product rate plan definitions
    question: Which charges are defined on a product rate plan?
  - id: GET_RetrieveProductRatePlanDefinition
    intent: Get a product rate plan definition
    question: What charge and rate plan does a product rate plan definition link?
  - id: DELETE_ProductRatePlanDefnition
    intent: Delete a product rate plan definition
    question: How do I remove a charge from a product rate plan?
  phrasing_ops: 4
  slug: zuora-product-rate-plan-definitions-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A product rate plan is the part of a product that your customers subscribe to. Each product can have multiple product rate plans, and each product rate plan can have multiple product rate plan charges
  name: Zuora Product Rate Plans API
  phrasing_intents:
  - id: GET_ProductRatePlans
    intent: List a product's rate plans
    question: What rate plans are available on a product?
  - id: GET_ProductRatePlan
    intent: Get a product rate plan
    question: How do I look up one product rate plan by ID?
  - id: GET_ProductRatePlansByExternalID
    intent: Find product rate plans by external ID
    question: How do I find product rate plans when I only have their external ID?
  - id: Object_POSTProductRatePlan
    intent: Create a product rate plan
    question: How do I add a new rate plan to a product?
  - id: Object_GETProductRatePlan
    intent: Get a product rate plan by object ID
    question: How do I read a product rate plan through the object endpoint?
  - id: Object_PUTProductRatePlan
    intent: Update a product rate plan
    question: How do I change the start date of an existing rate plan?
  - id: Object_DELETEProductRatePlan
    intent: Delete a product rate plan
    question: How do I delete a rate plan I no longer offer?
  phrasing_ops: 7
  slug: zuora-product-rate-plans-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A product is an item or service that your company sells. In the subscription economy, a product is generally a service that your customers subscribe to rather than a physical item that they purchase o
  name: Zuora Products API
  phrasing_intents:
  - id: Object_POSTProduct
    intent: Create a product
    question: How do I add a new product to the catalog?
  - id: Object_GETProduct
    intent: Get a product
    question: What are the details of a product?
  - id: Object_PUTProduct
    intent: Update a product
    question: How do I change a product's description or dates?
  - id: Object_DELETEProduct
    intent: Delete a product
    question: How do I remove a product from the catalog?
  phrasing_ops: 4
  slug: zuora-products-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'A Ramp is a time container to associate with rate plan charges in your subscription. Inside the Ramp, you can further define a set of Ramp Intervals (time-based periods) where products or pricing can '
  name: Zuora Ramps API
  phrasing_intents:
  - id: GET_RampByRampNumber
    intent: Get a ramp by its number
    question: How do I look up a ramp's definition by its ramp number?
  - id: GET_RampMetricsByRampNumber
    intent: Get metrics for a ramp
    question: What is the TCB and TCV of a ramp?
  - id: GET_RampsBySubscriptionKey
    intent: Get the ramp on a subscription
    question: Which ramp is attached to a given subscription?
  - id: GET_RampMetricsBySubscriptionKey
    intent: Get ramp metrics for a subscription
    question: What ramp metrics does a subscription have?
  - id: GET_RampMetricsByOrderNumber
    intent: Get ramp metrics for an order
    question: What ramp metrics come from an order?
  phrasing_ops: 5
  slug: zuora-ramps-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A rate plan is part of a subscription or an amendment to a subscription, and it comes from a product rate plan. Like a product and its product rate plans, a subscription can have one or more rate plan
  name: Zuora Rate Plans API
  phrasing_intents:
  - id: GET_RatePlan
    intent: Get a subscription rate plan
    question: How do I see the details of a subscription rate plan?
  phrasing_ops: 1
  slug: zuora-rate-plans-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Zuora allows you to issue and track refunds on payments. Similar to external payments, users can enter external refunds to track refunds that have been performed outside of Zuora Payments (for example
  name: Zuora Refunds API
  phrasing_intents:
  - id: GET_Refunds
    intent: List refunds
    question: Which refunds have been issued to a customer?
  - id: PUT_UpdateRefund
    intent: Update a refund's finance information
    question: Can I add a reason code or comment to an existing refund?
  - id: GET_Refund
    intent: Retrieve a refund
    question: What is the status and amount of a specific refund?
  - id: DELETE_Refund
    intent: Delete a refund
    question: Can I delete a refund that was issued by mistake?
  - id: PUT_CancelRefund
    intent: Cancel a refund
    question: Can I cancel a refund that hasn't settled yet?
  - id: GET_RefundParts
    intent: List the parts of a refund
    question: Which parts make up a refund?
  - id: GET_RefundPart
    intent: Retrieve one part of a refund
    question: What does a single part of a refund contain?
  - id: GET_RefundItemParts
    intent: List the items in a refund part
    question: Which invoice items are included in a refund part?
  phrasing_ops: 9
  slug: zuora-refunds-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: If you are an <a href="https://knowledgecenter.zuora.com/Zuora_Billing/Enable_Order_to_Revenue" target="_blank">Order to Revenue</a> user, you can use the Regenerate operations to regenerate transacti
  name: Zuora Regenerate API
  phrasing_intents:
  - id: POST_RegenerateBookingTransaction
    intent: Regenerate booking transactions for a subscription
    question: How do I re-create the booking transactions for a subscription after a data fix?
  - id: POST_RegenerateBillingTransaction
    intent: Regenerate billing transactions for an invoice
    question: How do I re-generate billing transactions for an invoice after a fix?
  - id: POST_CreateRevRecEvents
    intent: Generate delivery schedule revenue recognition events
    question: How do I generate revenue recognition events for a subscription's delivery schedule?
  - id: POST_GenerateRevRecEventsForDailyConsumption
    intent: Generate daily consumption rev rec events
    question: How do I generate revenue recognition events for daily consumption when drawdown is enabled?
  phrasing_ops: 4
  slug: zuora-regenerate-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The REST API used in Payment Pages 2.0 are CORS (Cross-Origin Resource Sharing) enabled and therefore requires a digital signature. You can use the [Generate an RSA signature](https://www.zuora.com/re
  name: Zuora RSA Signatures API
  phrasing_intents:
  - id: POST_RSASignatures
    intent: Generate a signature for Payment Pages 2.0
    question: How do I get a digital signature for a Payment Pages 2.0 form?
  - id: POST_DecryptRSASignatures
    intent: Decrypt a Payment Pages 2.0 signature
    question: How do I validate a Payment Pages 2.0 signature with its public key?
  phrasing_ops: 2
  slug: zuora-rsa-signatures-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: You can create billing document sequence sets through the REST API or the Zuora UI, allowing distinct numbering sequences for billing documents, payments, and refunds. To create a billing document seq
  name: Zuora Sequence Sets API
  phrasing_intents:
  - id: POST_SequenceSets
    intent: Create sequence sets
    question: How do I create separate numbering sequences for invoices, payments and refunds?
  - id: GET_SequenceSets
    intent: List sequence sets
    question: Which sequence sets are configured for invoices, payments and refunds?
  - id: PUT_SequenceSet
    intent: Update a sequence set
    question: Can I change the starting number for refunds in a sequence set?
  - id: GET_SequenceSet
    intent: Retrieve a sequence set
    question: What prefixes and starting numbers does a sequence set use?
  - id: DELETE_SequenceSet
    intent: Delete a sequence set
    question: How do I remove a sequence set I no longer use?
  phrasing_ops: 5
  slug: zuora-sequence-sets-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The Setting API provides a central API for managing settings in your Zuora tenant. If you use Postman, you can import the Settings API endpoints as a collection into your Postman app and try out diffe
  name: Zuora Settings API
  phrasing_intents:
  - id: GET_ListAllSettings
    intent: List all settings in the tenant
    question: What settings are available in my Zuora tenant?
  - id: POST_ProcessSettingsBatchRequest
    intent: Submit a batch of settings requests
    question: How do I run many settings changes in one request?
  phrasing_ops: 2
  slug: zuora-settings-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A subscription is a product or service that has recurring charges, such as a monthly flat fee or charges based on usage. Subscriptions can also include one-time charges, such as activation fees. Every
  name: Zuora Subscriptions API
  phrasing_intents:
  - id: POST_PreviewSubscription
    intent: Preview a subscription before creating it
    question: Can I show a potential customer a preview of a subscription with all charges before they sign up?
  - id: POST_Subscription
    intent: Create a subscription for an existing customer
    question: How do I create a subscription for a customer who already has an account?
  - id: GET_SubscriptionsByAccount
    intent: List a customer's subscriptions
    question: Which subscriptions belong to a particular customer account?
  - id: PUT_Subscription
    intent: Update a subscription
    question: How do I change the renewal term of a subscription?
  - id: GET_SubscriptionsByKey
    intent: Retrieve a subscription
    question: What are the details of one specific subscription?
  - id: GET_SubscriptionsByKeyAndVersion
    intent: Get a subscription version
    question: What did a subscription look like in a previous version?
  - id: PUT_RenewSubscription
    intent: Renew a subscription
    question: How do I extend a subscription's term?
  - id: PUT_CancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription?
  phrasing_ops: 12
  slug: zuora-subscriptions-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: 'A summary journal entry is a summary of Zuora transaction amounts organized by accounting code and general ledger segments. A segment adds more reporting granularity through business dimensions, such '
  name: Zuora Summary Journal Entries API
  phrasing_intents:
  - id: POST_SummaryJournalEntry
    intent: Create a summary journal entry
    question: How do I post a summary journal entry for an accounting period?
  - id: GET_AllSummaryJournalEntries
    intent: List summary journal entries in a journal run
    question: Which summary journal entries were generated in a particular journal run?
  - id: GET_SummaryJournalEntry
    intent: Retrieve a summary journal entry
    question: How do I look up one summary journal entry by its number?
  - id: DELETE_SummaryJournalEntry
    intent: Delete a summary journal entry
    question: How do I delete a summary journal entry?
  - id: PUT_SummaryJournalEntry
    intent: Cancel a summary journal entry
    question: How do I cancel a summary journal entry?
  - id: PUT_BasicSummaryJournalEntry
    intent: Update basic info on a summary journal entry
    question: How do I change the notes or transferred-to-accounting flag on a summary journal entry?
  phrasing_ops: 6
  slug: zuora-summary-journal-entries-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: The TaxationItem object is used to add a tax amount to an invoice item. In the typical use case, the tax amount that you specify in the object is calculated by <a href="https://knowledgecenter.zuora.c
  name: Zuora Taxation Items API
  phrasing_intents:
  - id: PUT_TaxationItem
    intent: Update a taxation item
    question: Can I change the tax rate on an existing taxation item?
  - id: GET_TaxationItem
    intent: Get a taxation item
    question: How do I look up one tax line item on an invoice?
  - id: DELETE_TaxationItem
    intent: Delete a taxation item
    question: How do I remove a tax line from an invoice?
  - id: Object_POSTTaxationItem
    intent: Record a tax line on an invoice item
    question: How do I record a VAT charge on an invoice?
  phrasing_ops: 4
  slug: zuora-taxation-items-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Consumption of a billable service or resource (such as database storage space or bundles of emails sent) provides the basis for some charge models - simple usage, tiered pricing, or volume pricing. To
  name: Zuora Usage API
  phrasing_intents:
  - id: POST_Usage
    intent: Upload usage data for accounts
    question: How do I record usage data for my accounts?
  - id: GET_Usage
    intent: Get usage for an account
    question: How much usage has a customer used?
  - id: GET_Usage_Rate_Detail_By_Invoice_Item
    intent: Break down an invoice item's usage charge
    question: How is the usage charge on an invoice item calculated?
  - id: Object_POSTUsage
    intent: Create a usage record
    question: How do I record a usage event for a subscription?
  - id: Object_GETUsage
    intent: Retrieve a usage record
    question: How do I look up one usage record?
  - id: Object_PUTUsage
    intent: Update a usage record
    question: How do I correct a usage record?
  - id: Object_DELETEUsage
    intent: Delete a usage record
    question: How do I remove a usage record?
  phrasing_ops: 7
  slug: zuora-usage-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A workflow is a sequence of tasks that are performed based on predefined logic. A workflow improves efficiency and reduces errors by automating a series of complex tasks that otherwise need to be perf
  name: Zuora Workflows API
  phrasing_intents:
  - id: GET_Workflows
    intent: List workflow definitions
    question: Which workflow definitions are available in my tenant?
  - id: GET_Workflow
    intent: Get a workflow definition
    question: How do I see the details of one workflow definition?
  - id: DELETE_Workflow
    intent: Delete a workflow definition
    question: Can I delete a workflow definition I no longer use?
  - id: PATCH_UpdateWorkflow
    intent: Update a workflow definition
    question: Can I rename a workflow definition or change its description?
  - id: GET_Workflow_Run
    intent: Get a workflow run
    question: How do I check the status of a workflow run?
  - id: POST_Run_Workflow
    intent: Run a workflow
    question: How do I trigger a workflow to run?
  - id: GET_WorkflowExport
    intent: Export a workflow version
    question: Can I export a workflow version as JSON to copy it?
  - id: POST_WorkflowImport
    intent: Import a workflow from JSON
    question: How do I create a new workflow definition from an exported JSON file?
  phrasing_ops: 16
  slug: zuora-workflows-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: '**Note:** You can only use the operations in this section if you have the Billing - Revenue Integration feature enabled. See <a href="https://knowledgecenter.zuora.com/Zuora_Revenue/Billing_-_Revenue_'
  name: Zuora Revenue Integration API
  phrasing_intents:
  - id: PUT_RevProAccountingCodes
    intent: Set revenue accounting codes for a charge
    question: Which revenue accounts should a product rate plan charge use?
  phrasing_ops: 1
  slug: zuora-zuora-revenue-integration-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: Zuora recommends that you use OAuth v2.0 to authenticate to the Zuora REST API. You must first create an OAuth client in the Zuora UI before using the [Create an OAuth token](/api-references/api/opera
  name: Zuora O Auth API
  phrasing_intents:
  - id: createToken
    intent: Get a bearer token for the REST API
    question: How do I get a bearer token to call the Zuora REST API?
  phrasing_ops: 1
  slug: zuora-oauth-api
- baseURL: https://rest.zuora.com/
  baseurl_source: spec
  description: A light-weight API to sign up customers and subscribe. You need to have the Orders or Orders Harmonization feature enabled to use this API.
  name: Zuora Signup API
  phrasing_intents:
  - id: POST_SignUp
    intent: Sign up a new customer with a subscription
    question: Can I create an account, subscription and invoice for a new customer all in one call?
  phrasing_ops: 1
  slug: zuora-signup-api
artifact_total: 166
collections:
- collection_type: open
  name: API Reference Accounting Codes API
  slug: open-zuora-accounting-codes-api
- collection_type: open
  name: API Reference Accounting Codes Accounting Periods API
  slug: open-zuora-accounting-periods-api
- collection_type: open
  name: API Reference Accounting Codes Accounts API
  slug: open-zuora-accounts-api
- collection_type: open
  name: API Reference Accounting Codes Actions API
  slug: open-zuora-actions-api
- collection_type: open
  name: API Reference Accounting Codes Aggregate Queries API
  slug: open-zuora-aggregate-queries-api
- collection_type: open
  name: API Reference Accounting Codes API Health API
  slug: open-zuora-api-health-api
- collection_type: open
  name: API Reference Accounting Codes Attachments API
  slug: open-zuora-attachments-api
- collection_type: open
  name: API Reference Accounting Codes Bill Run API
  slug: open-zuora-bill-run-api
- collection_type: open
  name: API Reference Accounting Codes Bill Run Health API
  slug: open-zuora-bill-run-health-api
- collection_type: open
  name: API Reference Accounting Codes Billing Documents API
  slug: open-zuora-billing-documents-api
- collection_type: open
  name: API Reference Accounting Codes Catalog API
  slug: open-zuora-catalog-api
- collection_type: open
  name: API Reference Accounting Codes Catalog Groups API
  slug: open-zuora-catalog-groups-api
- collection_type: open
  name: API Reference Accounting Codes Configuration Templates API
  slug: open-zuora-configuration-templates-api
- collection_type: open
  name: API Reference Accounting Codes Contact Snapshots API
  slug: open-zuora-contact-snapshots-api
- collection_type: open
  name: API Reference Accounting Codes Contacts API
  slug: open-zuora-contacts-api
- collection_type: open
  name: API Reference Accounting Codes Credit Memos API
  slug: open-zuora-credit-memos-api
- collection_type: open
  name: API Reference Accounting Codes Custom Event Triggers API
  slug: open-zuora-custom-event-triggers-api
- collection_type: open
  name: API Reference Accounting Codes Custom Exchange Rates API
  slug: open-zuora-custom-exchange-rates-api
- collection_type: open
  name: API Reference Accounting Codes Custom Object Definitions API
  slug: open-zuora-custom-object-definitions-api
- collection_type: open
  name: API Reference Accounting Codes Custom Object Jobs API
  slug: open-zuora-custom-object-jobs-api
- collection_type: open
  name: API Reference Accounting Codes Custom Object Records API
  slug: open-zuora-custom-object-records-api
- collection_type: open
  name: API Reference Accounting Codes Custom Payment Method Types API
  slug: open-zuora-custom-payment-method-types-api
- collection_type: open
  name: API Reference Accounting Codes Custom Scheduled Events API
  slug: open-zuora-custom-scheduled-events-api
- collection_type: open
  name: API Reference Accounting Codes Data Labeling API
  slug: open-zuora-data-labeling-api
- collection_type: open
  name: API Reference Accounting Codes Data Queries API
  slug: open-zuora-data-queries-api
- collection_type: open
  name: API Reference Accounting Codes Debit Memos API
  slug: open-zuora-debit-memos-api
- collection_type: open
  name: API Reference Accounting Codes Delivery Adjustments API
  slug: open-zuora-delivery-adjustments-api
- collection_type: open
  name: API Reference Accounting Codes Describe API
  slug: open-zuora-describe-api
- collection_type: open
  name: API Reference Accounting Codes E-Invoicing API
  slug: open-zuora-e-invoicing-api
- collection_type: open
  name: API Reference Accounting Codes Electronic Payments Health API
  slug: open-zuora-electronic-payments-health-api
- collection_type: open
  name: API Reference Accounting Codes Files API
  slug: open-zuora-files-api
- collection_type: open
  name: API Reference Accounting Codes Fulfillments API
  slug: open-zuora-fulfillments-api
- collection_type: open
  name: API Reference Accounting Codes Hosted Pages API
  slug: open-zuora-hosted-pages-api
- collection_type: open
  name: API Reference Accounting Codes Imports API
  slug: open-zuora-imports-api
- collection_type: open
  name: API Reference Accounting Codes Invoice Schedules API
  slug: open-zuora-invoice-schedules-api
- collection_type: open
  name: API Reference Accounting Codes Invoices API
  slug: open-zuora-invoices-api
- collection_type: open
  name: API Reference Accounting Codes Journal Runs API
  slug: open-zuora-journal-runs-api
- collection_type: open
  name: API Reference Accounting Codes Mass Updater API
  slug: open-zuora-mass-updater-api
- collection_type: open
  name: API Reference Accounting Codes Notifications API
  slug: open-zuora-notifications-api
- collection_type: open
  name: API Reference Accounting Codes OAuth API
  slug: open-zuora-oauth-api
- collection_type: open
  name: API Reference Accounting Codes Offers API
  slug: open-zuora-offers-api
- collection_type: open
  name: API Reference Accounting Codes Operations API
  slug: open-zuora-operations-api
- collection_type: open
  name: API Reference Accounting Codes Order Actions API
  slug: open-zuora-order-actions-api
- collection_type: open
  name: API Reference Accounting Codes Order Line Items API
  slug: open-zuora-order-line-items-api
- collection_type: open
  name: API Reference Accounting Codes Orders API
  slug: open-zuora-orders-api
- collection_type: open
  name: API Reference Accounting Codes Payment Authorization API
  slug: open-zuora-payment-authorization-api
- collection_type: open
  name: API Reference Accounting Codes Payment Gateway Reconciliation API
  slug: open-zuora-payment-gateway-reconciliation-api
- collection_type: open
  name: API Reference Accounting Codes Payment Gateways API
  slug: open-zuora-payment-gateways-api
- collection_type: open
  name: API Reference Accounting Codes Payment Method Snapshots API
  slug: open-zuora-payment-method-snapshots-api
- collection_type: open
  name: API Reference Accounting Codes Payment Method Transaction Logs API
  slug: open-zuora-payment-method-transaction-logs-api
- collection_type: open
  name: API Reference Accounting Codes Payment Method Updater API
  slug: open-zuora-payment-method-updater-api
- collection_type: open
  name: API Reference Accounting Codes Payment Methods API
  slug: open-zuora-payment-methods-api
- collection_type: open
  name: API Reference Accounting Codes Payment Runs API
  slug: open-zuora-payment-runs-api
- collection_type: open
  name: API Reference Accounting Codes Payment Schedules API
  slug: open-zuora-payment-schedules-api
- collection_type: open
  name: API Reference Accounting Codes Payment Transaction Logs API
  slug: open-zuora-payment-transaction-logs-api
- collection_type: open
  name: API Reference Accounting Codes Payments API
  slug: open-zuora-payments-api
- collection_type: open
  name: API Reference Accounting Codes Prepaid with Drawdown API
  slug: open-zuora-prepaid-with-drawdown-api
- collection_type: open
  name: API Reference Accounting Codes Price Book Items API
  slug: open-zuora-price-book-items-api
- collection_type: open
  name: API Reference Accounting Codes Product Charge Definitions API
  slug: open-zuora-product-charge-definitions-api
- collection_type: open
  name: API Reference Accounting Codes Product Rate Plan Charge Tiers API
  slug: open-zuora-product-rate-plan-charge-tiers-api
- collection_type: open
  name: API Reference Accounting Codes Product Rate Plan Charges API
  slug: open-zuora-product-rate-plan-charges-api
- collection_type: open
  name: API Reference Accounting Codes Product Rate Plan Definitions API
  slug: open-zuora-product-rate-plan-definitions-api
- collection_type: open
  name: API Reference Accounting Codes Product Rate Plans API
  slug: open-zuora-product-rate-plans-api
- collection_type: open
  name: API Reference Accounting Codes Products API
  slug: open-zuora-products-api
- collection_type: open
  name: API Reference Accounting Codes Ramps API
  slug: open-zuora-ramps-api
- collection_type: open
  name: API Reference Accounting Codes Rate Plans API
  slug: open-zuora-rate-plans-api
- collection_type: open
  name: API Reference Accounting Codes Refunds API
  slug: open-zuora-refunds-api
- collection_type: open
  name: API Reference Accounting Codes Regenerate API
  slug: open-zuora-regenerate-api
- collection_type: open
  name: API Reference Accounting Codes RSA Signatures API
  slug: open-zuora-rsa-signatures-api
- collection_type: open
  name: API Reference Accounting Codes Sequence Sets API
  slug: open-zuora-sequence-sets-api
- collection_type: open
  name: API Reference Accounting Codes Settings API
  slug: open-zuora-settings-api
- collection_type: open
  name: API Reference Accounting Codes Sign Up API
  slug: open-zuora-sign-up-api
- collection_type: open
  name: API Reference Accounting Codes Subscriptions API
  slug: open-zuora-subscriptions-api
- collection_type: open
  name: API Reference Accounting Codes Summary Journal Entries API
  slug: open-zuora-summary-journal-entries-api
- collection_type: open
  name: API Reference Accounting Codes Taxation Items API
  slug: open-zuora-taxation-items-api
- collection_type: open
  name: API Reference Accounting Codes Usage API
  slug: open-zuora-usage-api
- collection_type: open
  name: API Reference
  slug: open-zuora-v1
- collection_type: open
  name: API Reference Accounting Codes Workflows API
  slug: open-zuora-workflows-api
- collection_type: open
  name: API Reference Accounting Codes Zuora Revenue Integration API
  slug: open-zuora-zuora-revenue-integration-api
common:
- group: commercial
  href: https://artifacts.apis.io/zuora/plans/zuora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zuora-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zuora/rate-limits/zuora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zuora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zuora/finops/zuora-finops.yml
  title: ''
  type: FinOps
  url: finops/zuora-finops.yml
- group: other
  href: https://artifacts.apis.io/zuora/capabilities/zuora-capability-edges.yml
  title: Zuora Business Capability Map
  type: CapabilityMap
  url: capabilities/zuora-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://support.zuora.com/
- group: build
  title: ''
  type: SDKs
  url: https://developer.zuora.com/docs/guides/libraries/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zuora.com/en/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zuora.com/quickstart-guides/integration-tutorials/
- group: other
  title: ''
  type: OpenIDConnect
  url: https://www.zuora.com/.well-known/oauth-authorization-server
- group: agent
  href: https://artifacts.apis.io/zuora/agentic-access/zuora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zuora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zuora/security/zuora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zuora-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zuora
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zuora
- group: start
  title: Zuora Developer Center
  type: Portal
  url: https://developer.zuora.com/
- group: docs
  title: Zuora Product Documentation
  type: Documentation
  url: https://docs.zuora.com/
- group: company
  title: Zuora - Subscription Management Platform
  type: Website
  url: https://www.zuora.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.zuora.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.zuora.com/resources/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zuora/zuora-coding-agent
created: '2025-02-17'
description: Zuora provides a subscription management and billing platform with REST APIs for automating billing, managing subscriptions, processing payments, and extending Zuora's capabilities. The platform offers v1 and Quickstart APIs with comprehensive coverage of billing, payments, and platform features.
finops:
- has_sources: false
  method: generated
  name: Zuora Finops
  primary_unit: request
  service_category: API
  slug: zuora-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zuora.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.zuora.com over HTTP.
  name: Zuora MCP Server
  slug: zuora
modified: '2026-09-16'
name: Zuora
nav: Providers
network: true
overview: 'Zuora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Accounting Codes API, Accounting Periods API, Accounts API, and 77 more. Tagged areas include Billing, Finance, Payments, and Subscription.


  The Zuora catalog on APIs.io includes 1 Spectral governance ruleset.


  Zuora''s developer surface includes support, changelog, getting-started guide, developer portal, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Zuora Plans Pricing
  plan_count: 3
  slug: zuora-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Zuora Rate Limits
  slug: zuora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Zuora API Rules
  rule_count: 53
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 16
  slug: zuora-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 36.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.47
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 52.8
    discoverability: 58.3
    operational_transparency: 26.2
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 79
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/zuora/zuora-2026-06-20T202000.png
security:
- kind: domain-security
  name: Zuora Domain Security
  slug: zuora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zuora
tags:
- Billing
- Finance
- Payments
- Subscription
website: https://www.zuora.com/
---
