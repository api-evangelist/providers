---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1930
  human_in_the_loop: 21
  name: Adobe Agentic Access
  operation_count: 3477
  slug: adobe-agentic-access
  summary_line: 3477 operations · 1930 acting · 21 human-in-the-loop
api_count: 68
apis:
- description: Extract text, images, tables, and more from native and scanned PDFs into structured JSON using AI technology.
  name: Adobe PDF Extract API
  slug: adobe-pdf-extract-api
- baseURL: https://api.adobesign.com
  baseurl_source: declared
  description: Embed e-signature workflows and manage signing agreements programmatically.
  name: Adobe Acrobat Sign API
  phrasing_intents:
  - id: getWebhookEndpoint
    intent: Get an account webhook endpoint
    question: What URL and OAuth config does a webhook endpoint have?
  - id: deleteWebhookEndpoint
    intent: Delete an account webhook endpoint
    question: How do I remove a webhook endpoint from my account?
  - id: updateWebhookEndpoint
    intent: Update an account webhook endpoint
    question: How do I change the URL of a webhook endpoint on my account?
  - id: getGroupWebhookEndpoint
    intent: Get a group webhook endpoint
    question: What URL and OAuth config does a webhook endpoint on a recipient group have?
  - id: deleteGroupWebhookEndpoint
    intent: Delete a group webhook endpoint
    question: How do I remove a webhook endpoint from a recipient group?
  - id: updateGroupWebhookEndpoint
    intent: Update a group webhook endpoint
    question: How do I change the URL of a webhook endpoint on a recipient group?
  - id: createWebhookEndpoint
    intent: Create an account webhook endpoint
    question: How do I register a URL to receive Acrobat Sign webhook notifications?
  - id: getAllWebhookEndpoints
    intent: List an account's webhook endpoints
    question: Which webhook endpoints are configured on my account?
  phrasing_ops: 15
  slug: adobe-acrobat-sign-api
- baseURL: https://analytics.adobe.io
  baseurl_source: declared
  description: Access and analyze digital marketing data and metrics.
  name: Adobe Analytics API
  phrasing_intents:
  - id: getAnnotations_1
    intent: List annotations on a company
    question: How do I see all annotations on my Adobe Analytics company?
  - id: createAnnotation_1
    intent: Add an annotation to a company
    question: How do I annotate a date range on my Analytics company?
  - id: getAnnotation_1
    intent: Get an annotation
    question: What does a specific annotation on my company say?
  - id: updateAnnotation_1
    intent: Edit an annotation
    question: How do I change the note on an existing annotation?
  - id: deleteAnnotation_1
    intent: Delete an annotation
    question: How do I remove an annotation from my company?
  - id: findCalculatedMetrics
    intent: List calculated metrics
    question: Which calculated metrics exist in my company?
  - id: calculatedmetrics_createCalculatedMetric
    intent: Create a calculated metric
    question: How do I create a new calculated metric?
  - id: calculatedmetrics_getCalculatedMetricFunctions
    intent: List calculated metric functions
    question: What functions can I use in calculated metrics?
  phrasing_ops: 50
  slug: adobe-analytics-api
- baseURL: https://firefly-api.adobe.io
  baseurl_source: declared
  description: Generate and edit images using generative AI models through a RESTful API.
  name: Adobe Firefly API
  phrasing_intents:
  - id: generateImagesV3Async
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text prompt with Firefly?
  - id: firefly_image_v5_generate_async_v4
    intent: Generate images with Image5
    question: Can I generate images with the Image5 model?
  - id: generateSimilarImagesV3Async
    intent: Generate images similar to a reference
    question: How do I create several new images that look like a photo I upload?
  - id: expandImagesV3Async
    intent: Expand an image's size or aspect ratio
    question: How do I make an image wider or taller?
  - id: fillImagesV3Async
    intent: Fill a masked area of an image
    question: How do I fill a hole or missing area in an image?
  - id: generateObjectCompositeV3Async
    intent: Composite a generated object into an image
    question: How do I add a generated object into an existing image?
  - id: preciseComposite
    intent: Precisely composite a background and object
    question: How do I place a generated object onto a background with precise control?
  - id: adaptiveComposite
    intent: Adaptively composite a background and object
    question: How do I place a generated object onto a background with adaptive harmonization?
  phrasing_ops: 14
  slug: adobe-firefly-api
- baseURL: https://platform.adobe.io
  baseurl_source: declared
  description: Build and manage customer experience applications on Adobe Experience Platform.
  name: Adobe Experience Platform API
  phrasing_intents:
  - id: listBatches
    intent: List ingestion batches
    question: Which ingestion batches have failed in my Experience Platform sandbox?
  - id: createBatch
    intent: Create an ingestion batch
    question: How do I record a batch of data ingestion into Experience Platform?
  - id: retrieveUniqueBatchValues
    intent: Get unique values in a batch field
    question: What unique values are stored in a field across my ingestion batches?
  - id: retrieveBatch
    intent: Look up an ingestion batch
    question: How do I check the status of one ingestion batch?
  - id: updateBatch
    intent: Replace an ingestion batch
    question: Can I overwrite an entire batch record with a new status and record count?
  - id: createBatchWithId
    intent: Create a batch for data operations
    question: How do I create a batch to record operations on batched data?
  - id: deleteBatch
    intent: Delete an ingestion batch (deprecated)
    question: Is the batch deletion endpoint still supported?
  - id: patchBatch
    intent: Update selected attributes of a batch
    question: Can I change just the status of a batch without resending everything?
  phrasing_ops: 20
  slug: adobe-experience-platform-api
- description: Search, license, and manage Adobe Stock assets including photos, vectors, videos, and templates.
  name: Adobe Stock API
  slug: adobe-stock-api
- description: Build and integrate e-commerce applications with REST, GraphQL, and SOAP web APIs.
  name: Adobe Commerce API
  slug: adobe-commerce-api
- description: Automate marketing processes and manage leads, campaigns, and assets via REST APIs.
  name: Adobe Marketo Engage API
  phrasing_intents:
  - id: getExportActivitiesUsingGET
    intent: List recent activity export jobs
    question: Which activity export jobs were created in the last 7 days?
  - id: createExportActivitiesUsingPOST
    intent: Create an activity export job
    question: How do I export a batch of activity records?
  - id: cancelExportActivitiesUsingPOST
    intent: Cancel an activity export job
    question: Can I cancel an activity export that is still running?
  - id: enqueueExportActivitiesUsingPOST
    intent: Queue an activity export job
    question: How do I start processing an activity export job?
  - id: getExportActivitiesFileUsingGET
    intent: Download an activity export file
    question: Where do I download the CSV of an activity export?
  - id: getExportActivitiesStatusUsingGET
    intent: Check an activity export job's status
    question: Has my activity export finished?
  - id: importCustomObjectUsingPOST
    intent: Import records into a custom object
    question: How do I bulk import records into a custom object?
  - id: getImportCustomObjectFailuresUsingGET
    intent: List failures in a custom object import
    question: Which records failed in my custom object import?
  phrasing_ops: 147
  slug: adobe-marketo-engage-api
- description: Manage work, projects, tasks, and resources programmatically with a REST API.
  name: Adobe Workfront API
  slug: adobe-workfront-api
- description: Programmatically manage users, groups, and product entitlements for Adobe enterprise organizations.
  name: Adobe User Management API
  slug: adobe-user-management-api
- baseURL: https://api.adobe.io
  baseurl_source: declared
  description: Subscribe to and receive near real-time events from Adobe services for event-driven integrations.
  name: Adobe I/O Events API
  phrasing_intents:
  - id: getByProviderIdAndEventCode
    intent: Get one event metadata entry
    question: What does a single event metadata entry look like for a provider and event code?
  - id: getByProviderId
    intent: List event metadata for a provider
    question: Which event types does a provider publish?
  - id: postEventMetadata
    intent: Add event metadata to a provider
    question: How do I add a new event type definition to one of my event providers in Adobe I/O Events?
  - id: deleteByProviderId
    intent: Remove all event metadata for a provider
    question: How do I wipe every event metadata entry for a provider?
  - id: putEventMetadata
    intent: Replace event metadata for an event code
    question: How do I fully rewrite the metadata of an existing event code?
  - id: patchEventMetadata
    intent: Patch event metadata with JSON Patch
    question: How do I change just one field of an event code's metadata with a JSON Patch?
  - id: deleteByProviderIdAndEventCode
    intent: Remove event metadata for one event code
    question: How do I remove metadata for just one event code on a provider?
  - id: getProvidersByConsumerOrgId
    intent: List event providers entitled to an org
    question: Which event providers is my organization entitled to?
  phrasing_ops: 32
  slug: adobe-io-events-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: Create, read, update, and delete content, assets, and forms in Adobe Experience Manager as a Cloud Service.
  name: Adobe Experience Manager API
  phrasing_intents:
  - id: models/getModels
    intent: List Content Fragment Models
    question: Which Content Fragment Models are available to me?
  - id: models/createModel
    intent: Create Content Fragment Models
    question: How do I create a Content Fragment Model?
  - id: models/getModel
    intent: Get a Content Fragment Model
    question: What fields does a Content Fragment Model have?
  - id: models/getModelHeaders
    intent: Check a Content Fragment Model's headers
    question: Does a Content Fragment Model still exist?
  - id: models/updateModel
    intent: Edit a Content Fragment Model
    question: How do I edit a Content Fragment Model with a JSON Patch?
  - id: models/deleteModel
    intent: Delete a Content Fragment Model
    question: How do I delete a Content Fragment Model?
  - id: models/publish
    intent: Publish Content Fragment Models
    question: How do I publish Content Fragment Models?
  - id: models/scheduledPublicationStatusMultipleModels
    intent: Check scheduled publication status for several models
    question: Which Content Fragment Models are scheduled to publish next across my sites?
  phrasing_ops: 79
  slug: adobe-experience-manager-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Automatically add accessibility tags to PDF documents using AI.
  name: Adobe PDF Services Accessibility Auto-Tag API
  phrasing_intents:
  - id: autoTagPDF
    intent: Auto-tag an uploaded PDF for accessibility
    question: How do I make an uploaded PDF meet WCAG 2.0 and PDF/UA with automatic tags?
  phrasing_ops: 1
  slug: adobe-accessibility-auto-tag-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Upload and manage assets (source files) for PDF operations.
  name: Adobe PDF Services Assets API
  phrasing_intents:
  - id: asset.uploadpresignedurl
    intent: Get an upload URL for a new asset
    question: How do I upload a PDF so PDF Services operations can use it?
  - id: asset.get
    intent: Get a download URL for an asset
    question: Where can I download the content of an asset I stored?
  - id: asset.delete
    intent: Delete an asset from storage
    question: Can I remove a stored asset from the cloud provider before it expires?
  - id: asset.metadata
    intent: Get the metadata of a stored asset
    question: What metadata is kept for a temporary asset I uploaded?
  - id: getAsset
    intent: Get a download URI for an asset or job output
    question: How do I download the result file from a finished PDF job?
  - id: deleteAsset
    intent: Delete a previously uploaded asset
    question: Can I delete an asset I uploaded to the platform by its asset ID?
  phrasing_ops: 6
  slug: adobe-assets-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Combine multiple PDF documents into a single PDF.
  name: Adobe PDF Services Combine PDF API
  phrasing_intents:
  - id: pdfoperations.combinepdf
    intent: Merge several PDFs into one
    question: How do I merge several PDF files into a single document?
  - id: pdfoperations.combinepdf.jobstatus
    intent: Check the status of a PDF merge job
    question: Is my PDF merge job finished yet?
  phrasing_ops: 2
  slug: adobe-combine-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Reduce the file size of PDF documents while maintaining quality.
  name: Adobe PDF Services Compress PDF API
  phrasing_intents:
  - id: pdfoperations.compresspdf
    intent: Shrink the file size of a PDF
    question: Can I reduce the file size of a large PDF before emailing it?
  - id: pdfoperations.compresspdf.jobstatus
    intent: Check the status of a PDF compression job
    question: Has my PDF compression job completed?
  phrasing_ops: 2
  slug: adobe-compress-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Create PDF documents from supported file formats including Microsoft Office, images, and HTML.
  name: Adobe PDF Services Create PDF API
  phrasing_intents:
  - id: pdfoperations.createpdf
    intent: Convert Office, Markdown or image files to PDF
    question: How do I turn a Word, Excel or PowerPoint file into a PDF?
  - id: pdfoperations.jobstatus
    intent: Check the status of a create-PDF job
    question: Is my Office-to-PDF conversion done?
  phrasing_ops: 2
  slug: adobe-create-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Delete specific pages from a PDF document.
  name: Adobe PDF Services Delete Pages API
  phrasing_intents:
  - id: deletePages
    intent: Remove pages from a PDF
    question: How do I remove specific pages from a PDF?
  phrasing_ops: 1
  slug: adobe-delete-pages-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Generate PDF and Word documents from templates with dynamic JSON data.
  name: Adobe PDF Services Document Generation API
  phrasing_intents:
  - id: pdfoperations.documentgeneration
    intent: Generate documents from a Word template and JSON
    question: How do I fill a Word template with JSON data to produce contracts or invoices?
  - id: pdfoperations.documentgeneration.jobstatus
    intent: Check the status of a document generation job
    question: Is my templated document ready yet?
  phrasing_ops: 2
  slug: adobe-document-generation-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Export (convert) PDF documents to other formats such as DOCX, PPTX, XLSX, images, and RTF.
  name: Adobe PDF Services Export PDF API
  phrasing_intents:
  - id: pdfoperations.exportpdf
    intent: Export a PDF to Word, Excel, PowerPoint or RTF
    question: Can I convert a PDF back into an editable Word document?
  - id: pdfoperations.exportpdf.jobstatus
    intent: Check the status of a PDF export job
    question: Has my PDF to Word export finished?
  phrasing_ops: 2
  slug: adobe-export-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Extract text, tables, and figures from PDF documents into structured JSON output.
  name: Adobe PDF Services Extract PDF API
  phrasing_intents:
  - id: pdfoperations.extractpdf
    intent: Extract text, tables and figures from a PDF as JSON
    question: How do I extract structured text with headings and paragraphs from a PDF?
  - id: pdfoperations.extractpdf.jobstatus
    intent: Check the status of a PDF extraction job
    question: Has my PDF content extraction finished?
  phrasing_ops: 2
  slug: adobe-extract-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Insert pages from one PDF into another.
  name: Adobe PDF Services Insert Pages API
  phrasing_intents:
  - id: insertPages
    intent: Insert pages from other PDFs into a PDF
    question: How do I insert pages from one PDF into another at a specific position?
  phrasing_ops: 1
  slug: adobe-insert-pages-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Poll for the status and results of asynchronous PDF operations.
  name: Adobe PDF Services Jobs API
  phrasing_intents:
  - id: getJobStatus
    intent: Check the status of any PDF operation job
    question: How do I poll whether an asynchronous PDF job is in progress, done or failed?
  phrasing_ops: 1
  slug: adobe-jobs-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Optimize PDFs for fast web viewing (linearization).
  name: Adobe PDF Services Linearize PDF API
  phrasing_intents:
  - id: pdfoperations.linearizepdf
    intent: Make a PDF web-optimized (linearized)
    question: How do I make a PDF load page by page in a browser?
  - id: pdfoperations.linearizepdf.jobstatus
    intent: Check the status of a linearize job
    question: Is my web-optimized PDF done?
  phrasing_ops: 2
  slug: adobe-linearize-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Apply optical character recognition to scanned PDFs to make text searchable and selectable.
  name: Adobe PDF Services OCR API
  phrasing_intents:
  - id: pdfoperations.ocr
    intent: Make a scanned PDF searchable with OCR
    question: How do I make text in a scanned PDF searchable?
  - id: pdfoperations.ocr.jobstatus
    intent: Check the status of an OCR job
    question: Has my OCR job finished?
  phrasing_ops: 2
  slug: adobe-ocr-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Retrieve metadata and properties from PDF documents.
  name: Adobe PDF Services PDF Properties API
  phrasing_intents:
  - id: pdfoperations.pdfproperties
    intent: Get a PDF's page count, version and properties
    question: How many pages does this PDF have and what PDF version is it?
  - id: pdfoperations.pdfproperties.jobstatus
    intent: Check the status of a PDF properties job
    question: Is the PDF properties lookup finished?
  phrasing_ops: 2
  slug: adobe-pdf-properties-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Add password protection and encryption to PDF documents.
  name: Adobe PDF Services Protect PDF API
  phrasing_intents:
  - id: pdfoperations.protectpdf
    intent: Password-protect a PDF and restrict permissions
    question: How do I password-protect a PDF?
  - id: pdfoperations.protectpdf.jobstatus
    intent: Check the status of a PDF protection job
    question: Is my password-protected PDF ready?
  phrasing_ops: 2
  slug: adobe-protect-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Remove password protection from PDF documents.
  name: Adobe PDF Services Remove Protection API
  phrasing_intents:
  - id: pdfoperations.removeprotection
    intent: Remove password protection from a PDF
    question: How do I remove the password from a PDF I own?
  - id: pdfoperations.removeprotection.jobstatus
    intent: Check the status of a remove-protection job
    question: Is my unlocked PDF ready?
  phrasing_ops: 2
  slug: adobe-remove-protection-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Reorder pages within a PDF document.
  name: Adobe PDF Services Reorder Pages API
  phrasing_intents:
  - id: reorderPages
    intent: Reorder the pages of a PDF
    question: How do I rearrange the order of pages in a PDF?
  phrasing_ops: 1
  slug: adobe-reorder-pages-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Replace pages in a PDF with pages from another PDF.
  name: Adobe PDF Services Replace Pages API
  phrasing_intents:
  - id: replacePages
    intent: Replace pages in a PDF with pages from another
    question: How do I swap out certain pages of a PDF with pages from another PDF?
  phrasing_ops: 1
  slug: adobe-replace-pages-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Rotate pages within a PDF document.
  name: Adobe PDF Services Rotate Pages API
  phrasing_intents:
  - id: rotatePages
    intent: Rotate pages in a PDF
    question: How do I rotate specific pages of a PDF?
  phrasing_ops: 1
  slug: adobe-rotate-pages-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Split a PDF document into multiple smaller PDFs.
  name: Adobe PDF Services Split PDF API
  phrasing_intents:
  - id: pdfoperations.splitpdf
    intent: Split a PDF into several smaller PDFs
    question: How do I split a large PDF into smaller files?
  - id: pdfoperations.splitpdf.jobstatus
    intent: Check the status of a PDF split job
    question: Is my PDF split finished?
  phrasing_ops: 2
  slug: adobe-split-pdf-api
- baseURL: https://s3d.adobe.io
  baseurl_source: declared
  description: The Composites API from Adobe — 1 operation(s) for composites.
  name: Adobe Composites API
  phrasing_intents:
  - id: v1/composites/compose
    intent: Generate a composite image around a 3D object
    question: How do I place a 3D product into an AI-generated scene from a text prompt?
  phrasing_ops: 1
  slug: adobe-composites-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: The Export PDF Form Data API will retrieve the data from a PDF form and return it as a JSON file.
  name: Adobe Export PDF Form Data API
  phrasing_intents:
  - id: pdfoperations.getformdata
    intent: Read the filled-in data from a PDF form
    question: How do I pull the values someone typed into a PDF form as JSON?
  - id: pdfoperations.getformdata.jobstatus
    intent: Check the status of a form data export job
    question: Is the JSON from my PDF form export ready?
  phrasing_ops: 2
  slug: adobe-export-pdf-form-data-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: 'Creates an access token using client id and client secret. Click <a href="https://developer.adobe.com/developer-console/docs/guides/authentication/ServerToServerAuthentication/IMS/">here</a> to refer '
  name: Adobe Generate Token API
  phrasing_intents:
  - id: authentication.generatetoken
    intent: Get an access token for PDF Services
    question: How do I get an access token to call PDF Services?
  phrasing_ops: 1
  slug: adobe-generate-token-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Convert HTML Resources to a PDF File
  name: Adobe Html to PDF API
  phrasing_intents:
  - id: pdfoperations.htmltopdf
    intent: Convert HTML or a web page URL to PDF
    question: How do I turn a web page URL into a PDF?
  - id: pdfoperations.htmltopdf.jobstatus
    intent: Check the status of an HTML-to-PDF job
    question: Is my HTML to PDF conversion done?
  phrasing_ops: 2
  slug: adobe-html-to-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: The Import PDF Form Data API will take the form data provided as a JSON, insert it into the PDF form, and generate the resulting PDF.
  name: Adobe Import PDF Form Data API
  phrasing_intents:
  - id: pdfoperations.setformdata
    intent: Fill a PDF form from JSON data
    question: Can I fill in a PDF form automatically from JSON?
  - id: pdfoperations.setformdata.jobstatus
    intent: Check the status of a form fill job
    question: Is my filled-in PDF form ready?
  phrasing_ops: 2
  slug: adobe-import-pdf-form-data-api
- baseURL: https://cc-libraries.adobe.io
  baseurl_source: declared
  description: App-facing APIs for Adobe CC Libraries.
  name: Adobe Library Service API
  phrasing_intents:
  - id: getLibraries
    intent: List my Creative Cloud libraries
    question: Which Creative Cloud Libraries do I have access to?
  - id: createLibraries
    intent: Create a new Creative Cloud library
    question: How do I create a new Creative Cloud library through the API?
  - id: getLibrary
    intent: Get the details of one library
    question: What details can I pull for a single library by its ID?
  - id: headLibrary
    intent: Check that a library exists
    question: How can I check whether a library still exists without downloading its contents?
  - id: deleteLibrary
    intent: Delete a library
    question: Can I permanently remove a whole Creative Cloud library?
  - id: patchLibrary
    intent: Run a batch of changes on one library
    question: Can I apply several changes to a library in a single serial batch request?
  - id: unArchiveLibraryElements
    intent: Restore archived library elements
    question: Can I bring back library elements I moved to the archive?
  - id: deleteLibraryElements
    intent: Permanently delete archived elements
    question: How do I permanently purge several archived elements from a library at once?
  phrasing_ops: 19
  slug: adobe-library-service-api
- baseURL: https://cc-libraries.adobe.io
  baseurl_source: declared
  description: App-facing APIs specifically for Adobe CC Library Bookmarks.
  name: Adobe Library Service - Bookmarks API
  phrasing_intents:
  - id: getBookmarks
    intent: List my library bookmarks
    question: Which libraries have I bookmarked?
  - id: addLibraryBookmarks
    intent: Bookmark one or more libraries
    question: How do I bookmark a library so I can find it again?
  - id: putLibraryBookmark
    intent: Update an existing bookmark
    question: Can I change a bookmark I already saved?
  - id: removeLibraryBookmark
    intent: Remove a library bookmark
    question: How do I remove a library from my bookmarks?
  phrasing_ops: 4
  slug: adobe-library-service-bookmarks-api
- baseURL: https://cc-libraries.adobe.io
  baseurl_source: declared
  description: App-facing APIs specifically for Adobe CC Public Libraries.
  name: Adobe Library Service - Public API
  phrasing_intents:
  - id: getPublicLibrary
    intent: Get a publicly shared library
    question: Can I read a library someone shared publicly with a link?
  - id: headPublicLibrary
    intent: Check that a public library exists
    question: How can I check that a shared public library link still works?
  - id: getPublicLibraryElements
    intent: List elements of a public library
    question: What elements are in a library that was shared publicly?
  - id: getPublicLibraryElement
    intent: Get one element from a public library
    question: Can I fetch a single element from a publicly shared library?
  phrasing_ops: 4
  slug: adobe-library-service-public-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Rotate and delete pages of a PDF File
  name: Adobe Page Manipulation API
  phrasing_intents:
  - id: pdfoperations.pagemanipulation
    intent: Rotate and delete pages in one PDF job
    question: Can I rotate some pages and delete others in a PDF in one request?
  - id: pdfoperations.pagemanipulation.jobstatus
    intent: Check the status of a page manipulation job
    question: Is my combined rotate-and-delete page job done?
  phrasing_ops: 2
  slug: adobe-page-manipulation-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Operation to create the tagged pdf and excel report for accessibility auto-tag use case.
  name: Adobe PDF Accessibility Auto-Tag API
  phrasing_intents:
  - id: pdfoperations.autotag
    intent: Auto-tag a PDF for accessibility
    question: How do I add accessibility tags to an untagged PDF automatically?
  - id: pdfoperations.autotag.jobstatus
    intent: Check the status of an auto-tag job
    question: Is my accessibility auto-tagging finished?
  phrasing_ops: 2
  slug: adobe-pdf-accessibility-auto-tag-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Accessibility Checker API will check PDF files to see if they meet the machine-verifiable requirements of PDF/UA and WCAG.
  name: Adobe PDF Accessibility Checker API
  phrasing_intents:
  - id: pdfoperations.accessibilitychecker
    intent: Check a PDF against PDF/UA and WCAG
    question: Does my PDF meet PDF/UA and WCAG accessibility requirements?
  - id: pdfoperations.accessibilitychecker.jobstatus
    intent: Check the status of an accessibility check job
    question: Is my accessibility check report ready?
  phrasing_ops: 2
  slug: adobe-pdf-accessibility-checker-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Create electronic seal on PDF documents like invoices, agreements etc using the digital certificate issued to the user by Trust Service Provider.
  name: Adobe PDF Electronic Seal API
  phrasing_intents:
  - id: pdfoperations.electronicseal
    intent: Apply an electronic seal to a PDF
    question: How do I apply an organization's electronic seal to a PDF?
  - id: pdfoperations.electronicseal.jobstatus
    intent: Check the status of an electronic seal job
    question: Has my PDF sealing job finished?
  phrasing_ops: 2
  slug: adobe-pdf-electronic-seal-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Convert a PDF File to image files
  name: Adobe PDF To Images API
  phrasing_intents:
  - id: pdfoperations.pdftoimages
    intent: Convert PDF pages to images
    question: How do I turn every page of a PDF into an image?
  - id: pdfoperations.pdftoimages.jobstatus
    intent: Check the status of a PDF-to-images job
    question: Are my page images ready?
  phrasing_ops: 2
  slug: adobe-pdf-to-images-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: Extract content from PDF documents and output it in a well-formatted LLM-friendly Markdown text, along with tables and figures
  name: Adobe PDF To Markdown API
  phrasing_intents:
  - id: pdfoperations.pdftomarkdown
    intent: Convert a PDF into Markdown
    question: Can I convert a PDF into Markdown for an LLM pipeline?
  - id: pdfoperations.pdftomarkdown.jobstatus
    intent: Check the status of a PDF-to-Markdown job
    question: Is my Markdown conversion finished?
  phrasing_ops: 2
  slug: adobe-pdf-to-markdown-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: declared
  description: PDF Watermark API will add a watermark in PDF document.
  name: Adobe PDF Watermark API
  phrasing_intents:
  - id: pdfoperations.addwatermark
    intent: Add a watermark to a PDF
    question: How do I stamp a watermark onto pages of a PDF?
  - id: pdfoperations.addwatermark.jobstatus
    intent: Check the status of a watermark job
    question: Is my watermarked PDF ready?
  phrasing_ops: 2
  slug: adobe-pdf-watermark-api
- baseURL: https://s3d.adobe.io
  baseurl_source: declared
  description: The Scenes API from Adobe — 5 operation(s) for scenes.
  name: Adobe Scenes API
  phrasing_intents:
  - id: v1/scenes/assemble
    intent: Assemble a 3D scene from source files
    question: How do I assemble several 3D models into one scene with Substance 3D?
  - id: v1/scenes/convert
    intent: Convert a 3D file to another format
    question: Can I convert an FBX model into a different 3D format?
  - id: v1/scenes/describe
    intent: Describe the contents of a 3D scene
    question: What is inside a 3D scene file, such as its meshes, materials and cameras?
  - id: v1/scenes/render
    intent: Render a 3D object to an image
    question: How do I render a product image from a 3D model with a ground plane and auto framing?
  - id: v1/scenes/render-basic
    intent: Render a 3D object with the basic renderer
    question: Is there a basic, lighter version of the 3D render call?
  phrasing_ops: 5
  slug: adobe-scenes-api
- baseURL: https://s3d.adobe.io
  baseurl_source: declared
  description: The Spaces API from Adobe — 2 operation(s) for spaces.
  name: Adobe Spaces API
  phrasing_intents:
  - id: createSpace_v1
    intent: Create a Space from 3D files (v1)
    question: How do I upload 3D files into a Space with the original v1 endpoint?
  - id: createSpace_v2
    intent: Upload files to a new Space (v2)
    question: Can I upload a whole folder tree of textures and models into a v2 space?
  phrasing_ops: 2
  slug: adobe-spaces-api
- baseURL: https://s3d.adobe.io
  baseurl_source: declared
  description: The SpacesFrameIO API from Adobe — 1 operation(s) for spacesframeio.
  name: Adobe Spaces Frame IO API
  phrasing_intents:
  - id: createSpaceFromFrameIO_v2
    intent: Create a Space from a frame.io folder
    question: Can I pull a folder from frame.io into a Substance 3D space?
  phrasing_ops: 1
  slug: adobe-spacesframeio-api
- baseURL: https://s3d.adobe.io
  baseurl_source: declared
  description: The SpacesNextFrameIO API from Adobe — 1 operation(s) for spacesnextframeio.
  name: Adobe Spaces Next Frame IO API
  phrasing_intents:
  - id: createSpaceFromNextFrameIO_v2
    intent: Create a Space from a next.frame.io folder
    question: Can I create a space from a folder on next.frame.io?
  phrasing_ops: 1
  slug: adobe-spacesnextframeio-api
- baseURL: https://s3d.adobe.io
  baseurl_source: declared
  description: The SpacesURL API from Adobe — 1 operation(s) for spacesurl.
  name: Adobe Spaces URL API
  phrasing_intents:
  - id: createSpaceURL_v2
    intent: Create a Space from files at URLs
    question: Can I build a Substance 3D space from files hosted at public URLs?
  phrasing_ops: 1
  slug: adobe-spacesurl-api
- baseURL: https://api.omniture.com/admin/1.4
  baseurl_source: declared
  description: 'API Spec for the Adobe Analytics - Reports & Analytics API Note: Adobe may add optional request and response members (name/value pairs) to existing API objects at any time and without notice or change'
  name: Adobe Analytics 1.4 API
  phrasing_intents:
  - id: Bookmark.GetBookmarks
    intent: List my saved bookmarks
    question: Which saved bookmarks do I have in Adobe Analytics?
  - id: Bookmark.GetDashboards
    intent: List dashboards I can access
    question: What dashboards can I see in Analytics?
  - id: Bookmark.GetReportDescription
    intent: Get the report behind a bookmark
    question: What report does a particular bookmark point to?
  - id: CalculatedMetrics.Delete
    intent: Delete a calculated metric
    question: How do I delete a calculated metric I no longer need?
  - id: CalculatedMetrics.Get
    intent: List calculated metrics
    question: What calculated metrics exist in my report suites?
  - id: CalculatedMetrics.GetFunctions
    intent: List functions available for calculated metrics
    question: Which functions can I use when creating a calculated metric?
  - id: CalculatedMetrics.Save
    intent: Create or update a calculated metric
    question: How do I create a custom calculated metric?
  - id: Classifications.CommitImport
    intent: Commit a Saint import job for processing
    question: How do I start processing a Saint import job I've prepared?
  phrasing_ops: 140
  slug: adobe-analytics-1-4-api
- baseURL: https://cloudmanager.adobe.io
  baseurl_source: declared
  description: This API allows access to Cloud Manager programs, pipelines, and environments by an authorized technical account created through the Adobe I/O Console. The base url for this API is https://cloudmanage
  name: Adobe Cloud Manager API
  phrasing_intents:
  - id: getPrograms
    intent: List programs (deprecated endpoint)
    question: Which Cloud Manager programs exist, using the older program list endpoint?
  - id: getProgram
    intent: Get a Cloud Manager program
    question: How do I look up one program by id?
  - id: deleteProgram
    intent: Delete a Cloud Manager program
    question: How do I delete a program?
  - id: getRepositories
    intent: List repositories in a program
    question: Which Git repositories are in my program?
  - id: getRepository
    intent: Get a repository in a program
    question: How do I fetch one repository by id?
  - id: getBranches
    intent: List branches of a repository
    question: What branches exist in a repository?
  - id: getPipelines
    intent: List pipelines in a program
    question: Which pipelines run in my program?
  - id: getPipeline
    intent: Get a pipeline in a program
    question: How do I look up one pipeline by id?
  phrasing_ops: 109
  slug: adobe-cloud-manager-api
- baseURL: https://cja.adobe.io
  baseurl_source: declared
  description: 'Open API specification for Customer Journey Analytics APIs. Download the [CJA API Postman collection](https://github.com/AdobeDocs/analytics-cja-postman-collections) **Interactive API**: You can inter'
  name: Adobe Customer Journey Analytics API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the user of the current session
    question: Which person am I authenticated as in Customer Journey Analytics?
  - id: getImsUsers_1
    intent: List all users in the organization
    question: Who are the other people using CJA in my company?
  - id: findOneCalculatedMetric_1
    intent: Get one calculated metric
    question: What is the definition of a specific calculated metric?
  - id: calculatedmetrics_updateCalculatedMetric
    intent: Update a calculated metric
    question: How do I change the formula of an existing calculated metric?
  - id: calculatedmetrics_deleteCalculatedMetric
    intent: Delete a calculated metric
    question: How do I delete a calculated metric?
  - id: findCalculatedMetrics_1
    intent: Search calculated metrics
    question: Which calculated metrics does a particular owner have?
  - id: calculatedmetrics_getCalculatedMetricFunctions
    intent: List calculated metric functions
    question: What mathematical functions can I use to build calculated metrics?
  - id: calculatedmetrics_getCalculatedMetricFunction
    intent: Get one calculated metric function
    question: What does a specific calculated metric function do?
  phrasing_ops: 61
  slug: adobe-customer-journey-analytics-api
- baseURL: https://lr.adobe.io
  baseurl_source: declared
  description: Lightroom API Documentation, made available through [adobe.io](https://developer.adobe.com). API Change Logs are available [here](https://developer.adobe.com/lightroom/lightroom-api-docs/release-notes
  name: Adobe Lightroom API
  phrasing_intents:
  - id: getHealth
    intent: Check Lightroom service health
    question: Is the Lightroom service up right now?
  - id: getAccount
    intent: Get my Lightroom account details
    question: Which Adobe account is my Lightroom subscription linked to?
  - id: getCatalog
    intent: Get my Lightroom catalog
    question: What catalog does my Lightroom account have?
  - id: createAsset
    intent: Create an asset in a catalog
    question: How do I add a new asset to a Lightroom catalog?
  - id: getAsset
    intent: Get a Lightroom catalog asset
    question: How do I read the metadata of one asset in my Lightroom catalog?
  - id: getAssets
    intent: List assets in a catalog
    question: Which photos are in my Lightroom catalog?
  - id: createAssetOriginal
    intent: Upload an asset's original file
    question: How do I upload the original photo file for an asset?
  - id: generateRenditions
    intent: Generate renditions for an asset
    question: How do I generate fullsize and 2560 renditions for an asset?
  phrasing_ops: 20
  slug: adobe-lightroom-api
- description: '{''$ref'': ''intro/redocly-intro.md''}'
  name: Adobe Commerce Customer REST API
  phrasing_intents:
  - id: GetV1ApplepayAuth
    intent: Get Apple Pay payment details
    question: What does a shopper need to pay with Apple Pay in Adobe Commerce?
  - id: PostV1BraintreeMinePaymentVault
    intent: Vault a customer's Braintree payment nonce
    question: How do I save a customer's card nonce for future payments?
  - id: GetV1CartsGuestcartsCartIdCheckGiftCardGiftCardCode
    intent: Check a gift card balance in a guest cart
    question: How much is left on a gift card a guest shopper added to their cart?
  - id: PostV1CartsGuestcartsCartIdGiftCards
    intent: Add a gift card to a guest cart
    question: How does a guest shopper apply a gift card to their cart?
  - id: DeleteV1CartsGuestcartsCartIdGiftCardsGiftCardCode
    intent: Remove a gift card from a guest cart
    question: How does a guest remove a gift card from their cart?
  - id: PutV1CartsMine
    intent: Save a logged-in customer's cart
    question: How do I save changes to my own cart?
  - id: GetV1CartsMine
    intent: Get the logged-in customer's cart
    question: What's in the logged-in customer's shopping cart?
  - id: GetV1CartsMineCheckGiftCardGiftCardCode
    intent: Check a gift card balance on my cart
    question: How much is left on a gift card I applied to my own cart?
  phrasing_ops: 117
  slug: adobe-commerce-customer-api
- description: '{''$ref'': ''intro/redocly-intro.md''}'
  name: Adobe Commerce Guest REST API
  phrasing_intents:
  - id: GetV1ApplepayAuth
    intent: Get Apple Pay payment details
    question: What does a guest need to pay with Apple Pay?
  - id: GetV1CartsGuestcartsCartIdCheckGiftCardGiftCardCode
    intent: Check a gift card balance in a guest cart
    question: How much is left on a gift card a guest added to their cart?
  - id: PostV1CartsGuestcartsCartIdGiftCards
    intent: Add a gift card to a guest cart
    question: How do I add a gift card to a guest's shopping cart?
  - id: DeleteV1CartsGuestcartsCartIdGiftCardsGiftCardCode
    intent: Remove a gift card from a guest cart
    question: How do I remove a gift card from a guest's cart?
  - id: PostV1Customers
    intent: Create a guest customer account
    question: How do I create a customer account for a guest shopper?
  - id: PostV1CustomersIsEmailAvailable
    intent: Check if an email is taken
    question: Is this email address already used by a customer?
  - id: PutV1CustomersPassword
    intent: Send a guest password reset email
    question: How do I send a guest a password reset link?
  - id: PostV1CustomersResetPassword
    intent: Reset a guest's password
    question: How do I set a new password for a guest?
  phrasing_ops: 78
  slug: adobe-commerce-guest-api
- baseURL: https://{server}.api.commerce.adobe.com/{tenantId}
  baseurl_source: declared
  description: '{''$ref'': ''intro/accs-intro.md''}'
  name: Adobe Commerce as a Cloud Service REST API
  slug: adobe-commerce-cloud-service-api
- baseURL: https://mc.adobe.io
  baseurl_source: declared
  description: Adobe Target Admin and Reporting APIs
  name: Adobe Target Admin and Reporting API
  phrasing_intents:
  - id: getProperty
    intent: Get a Target property
    question: How do I see the definition of a Target property?
  - id: updateProperty
    intent: Update a Target property
    question: How do I rename or change a Target property's channel?
  - id: deleteProperty
    intent: Delete a Target property
    question: How do I delete a Target property?
  - id: getOffer
    intent: Get a recommendations offer
    question: How do I read the contents of a Recommendations offer?
  - id: updateOffer
    intent: Update a Recommendations offer
    question: How do I change the headline of a Recommendations offer?
  - id: deleteOffer
    intent: Delete a recommendations offer
    question: How do I delete a Recommendations offer?
  - id: getOffer_1
    intent: Get a JSON offer
    question: How do I read the raw JSON of a JSON offer?
  - id: updateOffer_1
    intent: Update a JSON offer
    question: Can I push new JSON content into an offer?
  phrasing_ops: 113
  slug: adobe-target-admin-api
- baseURL: https://{clientCode}.tt.omtrdc.net
  baseurl_source: declared
  description: Adobe Target Delivery API
  name: Adobe Target Delivery API
  phrasing_intents:
  - id: execute
    intent: Get Target offers for a session
    question: How do I fetch Target offers for a visitor session?
  phrasing_ops: 1
  slug: adobe-target-delivery-api
- baseURL: https://mc.adobe.io
  baseurl_source: declared
  description: Models API
  name: Adobe Target Models API
  phrasing_intents:
  - id: List the features used by an activity
    intent: List features blocked for an activity
    question: Which features are blocked for a specific Target activity?
  - id: Update client blocked features
    intent: Block features for a client activity
    question: How do I stop a client's activity from using certain features?
  - id: Get client blocked features
    intent: Get the client-wide feature block list
    question: What features are blocked across the whole client?
  - id: Update activity blocked features
    intent: Block features for the activity model
    question: How do I block features across all activity instances?
  - id: Get activity blocked features
    intent: Get feature block list for an activity
    question: Which features are blocked on a particular activity?
  phrasing_ops: 5
  slug: adobe-target-models-api
- baseURL: https://mc.adobe.io/{tenantId}/target/recs
  baseurl_source: declared
  description: Recommendations API are based on [REST](https://en.wikipedia.org/wiki/Representational_state_transfer). This describes the resources that make up the official Adobe Target Recommendations API. The res
  name: Adobe Target Recommendations API
  phrasing_intents:
  - id: getCollections
    intent: List recommendation collections
    question: Which recommendation collections exist in my Target account?
  - id: createCollection
    intent: Create a recommendation collection
    question: How do I create a new collection of products for recommendations?
  - id: getCollection
    intent: Get a recommendation collection
    question: What rules does a specific recommendation collection use?
  - id: updateCollection
    intent: Edit a recommendation collection
    question: Can I change the rules of an existing recommendation collection?
  - id: deleteCollection
    intent: Delete a recommendation collection
    question: How do I delete a recommendation collection?
  - id: getAllCriteria
    intent: List all criteria
    question: What criteria are available for recommendations?
  - id: getCriteria
    intent: Get a criterion
    question: What does a particular criterion return for recommendations?
  - id: getAllCriteriaCart
    intent: List cart-based criteria
    question: Which criteria are based on a visitor's shopping cart?
  phrasing_ops: 72
  slug: adobe-target-recommendations-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: 'This is the comprehensive API reference for Adobe Firefly''s Photoshop API suite of services, including all available Photoshop endpoints, request formats, parameters, authentication requirements, and '
  name: Adobe Photoshop API
  phrasing_intents:
  - id: maskObjects
    intent: Generate object and background masks
    question: How do I get semantic masks for the objects and background of an image?
  - id: maskBodyParts
    intent: Generate masks for a human's clothing and accessories
    question: Can I get separate masks for a person's left and right shoes?
  - id: refineMask
    intent: Refine an existing mask
    question: How do I improve the edges of a mask I already have?
  - id: fillMaskedAreas
    intent: Inpaint masked areas of an image
    question: How do I remove objects from an image by inpainting their masked areas?
  - id: getJobStatus
    intent: Check the status of a masking job
    question: Has my mask generation job finished?
  phrasing_ops: 5
  slug: adobe-photoshop-api
- baseURL: https://photoshop-api.adobe.io
  baseurl_source: declared
  description: Photoshop v2 API Server for Adobe Firefly Services.
  name: Adobe Photoshop v2 API
  phrasing_intents:
  - id: autoCrop
    intent: Generate smart crops and bounding boxes for an image
    question: Can Photoshop suggest smart crops for an image at a specific aspect ratio?
  - id: createArtboard
    intent: Create an artboard from a list of images
    question: How do I lay out several images on one artboard?
  - id: createComposite
    intent: Create or edit a composite image
    question: Can I add text edits to an image when creating a composite?
  - id: edit
    intent: Apply edits to an image
    question: Can I brighten or adjust an image with a simple edit request?
  - id: executeActions
    intent: Run Photoshop actions, scripts or transformations
    question: Can I run a Photoshop action or script on an image through the API?
  - id: generateManifest
    intent: Generate a manifest for an image
    question: Can I get a manifest that includes layer thumbnails and XMP metadata for an image?
  - id: getJobStatus
    intent: Check the status of a Photoshop job
    question: Has my auto-crop job finished yet?
  - id: removeBackground
    intent: Remove the background from an image
    question: Can I remove the background from a photo and get a transparent cutout?
  phrasing_ops: 8
  slug: adobe-photoshop-v2-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: This is the API reference documentation for Firefly's Lightroom API.
  name: Adobe Firefly Services Lightroom API
  phrasing_intents:
  - id: autoStraightenImage
    intent: Auto-straighten an image
    question: How do I fix a crooked photo with auto upright?
  - id: applyAutoTone
    intent: Auto-tone an image
    question: Can Firefly fix exposure and contrast automatically?
  - id: applyEdits
    intent: Apply Lightroom edits to an image
    question: How do I adjust exposure, contrast and sharpness on a photo?
  - id: applyPreset
    intent: Apply Lightroom presets to an image
    question: How do I apply a Lightroom preset to a photo?
  - id: applyPresetFromXmpContent
    intent: Apply inline XMP presets to an image
    question: Can I pass XMP preset content directly instead of a file?
  - id: lrJobStatus
    intent: Check a Lightroom job
    question: Has my Lightroom job finished?
  phrasing_ops: 6
  slug: adobe-firefly-lightroom-api
- baseURL: https://express-api.adobe.io
  baseurl_source: declared
  description: Express API to automate bulk creation, export renditions and various other use cases.
  name: Adobe Express API
  phrasing_intents:
  - id: taggedDocuments
    intent: List tagged documents
    question: Which tagged documents can I access, including ones shared with me?
  - id: taggedDocumentDetails
    intent: Get pages and tagged elements of a document
    question: What pages and tagged elements does a tagged document contain?
  - id: generateVariation
    intent: Generate a temporary variation of a tagged document
    question: Can I generate a variation of a tagged document and keep it for 30 days?
  - id: createVariation
    intent: Create a variation of a template and render outputs
    question: Can I create a variation of an Express template and render it as an image or PDF?
  - id: exportRendition
    intent: Export pages as renditions
    question: Can I export specific pages of a document as JPG, PNG, MP4 or PDF?
  - id: getJobStatus
    intent: Check a variation or export job's status
    question: Is my variation or export job finished?
  phrasing_ops: 6
  slug: adobe-express-api
- baseURL: https://indesign.adobe.io
  baseurl_source: declared
  description: Firefly Service's RESTful InDesign API offers resources to automate tedious, time-consuming design tasks through scalable cloud services, encouraging more personalization at scale, creative automation
  name: Adobe InDesign API
  phrasing_intents:
  - id: dataMergeV4
    intent: Merge CSV data into InDesign templates
    question: How do I generate an InDesign document or PDF from a CSV using a rules file and copyfitting?
  - id: dataMerge
    intent: Merge CSV data into InDesign templates
    question: How do I quickly turn a CSV into PDFs with InDesign?
  - id: dataMergeTags
    intent: List the data merge tags in an InDesign document
    question: What merge fields are in my InDesign document?
  - id: remapLinks
    intent: Replace file links in InDesign docs with AEM URLs
    question: How do I update file-based links in InDesign documents to point at AEM URLs?
  - id: renditionJob
    intent: Create JPEG, PNG or PDF renditions of InDesign documents
    question: How do I create JPEG or PNG renditions of InDesign pages?
  - id: submitCustomScript
    intent: Register a custom script bundle
    question: How do I register a custom script bundle so I can run it later?
  - id: listCustomScripts
    intent: List registered custom scripts
    question: Which custom scripts have I registered for InDesign automation?
  - id: executeCustomScript
    intent: Run a registered custom script
    question: How do I execute a custom script I've already registered?
  phrasing_ops: 19
  slug: adobe-indesign-api
- description: Marketo Engage Rest API
  name: Adobe Marketo Engage Asset API
  slug: adobe-marketo-asset-api
- description: Marketo Engage Rest API
  name: Adobe Marketo Engage User Management API
  phrasing_intents:
  - id: getUsersUsingGET
    intent: List all users
    question: How do I get every user record in Marketo?
  - id: inviteUserUsingPOST
    intent: Invite a new user
    question: How do I send an invitation to a new user?
  - id: getRolesUsingGET
    intent: List user roles
    question: What roles are available for users?
  - id: getWorkspacesUsingGET
    intent: List workspaces
    question: Which workspaces exist in Marketo?
  - id: deleteUserUsingPOST
    intent: Delete an existing user
    question: How do I remove a user who already has an account?
  - id: deleteInvitedUserUsingPOST
    intent: Delete a pending user invitation
    question: How do I cancel an invitation that hasn't been accepted?
  - id: updateUserAttributeUsingPOST
    intent: Update a user's attributes
    question: How do I change a user's attributes?
  - id: getUserRolesAndWorkspacesUsingGET
    intent: Get a user's roles and workspaces
    question: Which roles and workspaces does a given user have?
  phrasing_ops: 12
  slug: adobe-marketo-user-management-api
- description: Marketo Engage Rest API
  name: Adobe Marketo Engage Identity API
  phrasing_intents:
  - id: identityUsingGET
    intent: Get an access token via GET
    question: How do I get an access token for Marketo using a GET request?
  - id: identityUsingPOST
    intent: Get an access token via POST
    question: Can I get an access token with a POST request to the identity endpoint?
  phrasing_ops: 2
  slug: adobe-marketo-identity-api
- baseURL: https://mkto-ingestion-api.adobe.io
  baseurl_source: declared
  description: High volume, low latency, highly available service designed to handle ingestion of large amounts of person and person-related data efficiently and with minimal delays. Data is ingested by submitting r
  name: Adobe Marketo Engage Data Ingestion API
  phrasing_intents:
  - id: syncPersons
    intent: Upsert a batch of leads
    question: How do I upsert many leads into Marketo at once?
  - id: syncCustomObjects
    intent: Upsert custom object records
    question: How do I insert or update many custom object records at once?
  - id: syncCompanies
    intent: Sync a batch of company records
    question: How do I upsert company records with deduplication?
  - id: syncProgramMembers
    intent: Add leads to programs
    question: How do I add leads to a program?
  - id: deleteProgramMembers
    intent: Remove leads from programs
    question: How do I remove leads from a program?
  - id: addToList
    intent: Add leads to a static list
    question: How do I add leads to a static list?
  - id: removeFromList
    intent: Remove leads from a static list
    question: How do I remove leads from a static list?
  phrasing_ops: 7
  slug: adobe-marketo-data-ingestion-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: API definitions for asset management capabilities in AEM Assets. To configure a client to access to these APIs, visit the Adobe Developer Console and add the "AEM Assets Author API" card to your proje
  name: Adobe Experience Manager Assets Author API
  phrasing_intents:
  - id: getAsset
    intent: Get an asset's web-optimized binary
    question: How do I download the web-optimized version of an asset?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I remove an asset from AEM Assets?
  - id: searchAssets
    intent: Search assets in the author environment
    question: How do I find assets in the author environment by metadata?
  - id: getJobStatus
    intent: Check an asynchronous job's status
    question: Has my long-running author job finished?
  - id: headAssetMetadata
    intent: Check an asset's metadata ETag
    question: Is an asset's metadata cached, and how do I check?
  - id: getAssetMetadata
    intent: Get metadata extracted from an asset
    question: What metadata has been derived and configured for an asset?
  - id: patchAssetMetadata
    intent: Update an asset's metadata
    question: How do I fix the metadata on an asset?
  - id: getAssetRelations
    intent: List an asset's relations
    question: Which assets are related to a given asset?
  phrasing_ops: 21
  slug: adobe-aem-assets-author-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: Dynamic Media with OpenAPI
  name: Adobe Experience Manager Dynamic Media with OpenAPI
  phrasing_intents:
  - id: getAssetSeoFormat
    intent: Deliver an image with SEO name and format
    question: How do I serve an image with a SEO-friendly name and a specific format?
  - id: getAsset
    intent: Deliver a web-optimized image
    question: What's the default web-optimized image of an asset?
  - id: videoPlayerDelivery
    intent: Deliver a video player container
    question: How do I get the player HTML for a video asset?
  - id: getAssetOriginal
    intent: Deliver an asset's original upload
    question: How do I download the asset exactly as it was uploaded?
  - id: getAssetRendition
    intent: Deliver a pre-generated asset rendition
    question: How do I serve a pre-generated rendition of an asset?
  - id: getAssetRenditions
    intent: List an asset's renditions
    question: What image renditions exist for a Dynamic Media asset?
  - id: headAssetRenditions
    intent: Check an asset's rendition list for changes
    question: How do I check whether an asset's renditions have changed without downloading them?
  - id: getAssetSmartCrops
    intent: List an asset's smart crops
    question: Which smart crops were generated for an asset?
  phrasing_ops: 29
  slug: adobe-aem-assets-delivery-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: API definitions for Content AI services. To configure a client to access these APIs, visit the Adobe Developer Console and add the "AEM Content AI" card to your project.
  name: Adobe Experience Manager Content AI APIs
  phrasing_intents:
  - id: listContentSources
    intent: List all content sources
    question: Which AEM author, publish and custom content sources exist for my tenant?
  - id: createAcquisitionContentSource
    intent: Create an acquisition content source
    question: How do I add a new acquisition-managed content source?
  - id: listAcquisitionContentSources
    intent: List acquisition content sources
    question: What acquisition-managed content sources are set up for my tenant?
  - id: getAcquisitionContentSource
    intent: Get an acquisition content source
    question: What configuration does one of my acquisition content sources have?
  - id: updateAcquisitionContentSource
    intent: Replace an acquisition content source
    question: How do I fully replace an acquisition content source's configuration?
  - id: patchAcquisitionContentSource
    intent: Partially update an acquisition content source
    question: Can I change the crawl schedule of a content source without replacing the whole configuration?
  - id: triggerAcquisitionRun
    intent: Trigger a manual acquisition run
    question: How do I kick off a crawl run for an acquisition source right away?
  - id: getLatestAcquisitionRun
    intent: Check the latest acquisition run
    question: Has my acquisition source run yet, and what did it return?
  phrasing_ops: 11
  slug: adobe-aem-content-ai-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: The AEM Content Fragments Delivery API provides callers with efficient endpoints to retrieve Content Fragments and their associated Models for building rich applications. Enabling the Content Fragment
  name: Adobe Experience Manager AEM Content Fragment Delivery with OpenAPI
  phrasing_intents:
  - id: fragments/getFragments
    intent: List all content fragments
    question: Which content fragments exist in the content fragments collection?
  - id: fragments/getFragment
    intent: Get a content fragment
    question: How do I fetch one content fragment by its ID?
  - id: fragments/getFragmentByPath
    intent: Get a content fragment by path
    question: Can I fetch a content fragment using its path instead of its ID?
  - id: fragments/getFragmentReferences
    intent: List what references a content fragment
    question: Which pages and fragments reference a given content fragment?
  - id: fragments/getModel
    intent: Get a content fragment's model
    question: What model does a content fragment follow?
  - id: fragments/getVariationsNamesForFragment
    intent: List a content fragment's variation names
    question: Which variation names exist for a content fragment?
  - id: fragments/getFragmentVariations
    intent: Get a variation of a content fragment
    question: How do I fetch a specific variation of a content fragment?
  - id: fragments/getFragmentVariationReferences
    intent: List references to a fragment variation
    question: Which pages are referencing a particular variation of a content fragment?
  phrasing_ops: 14
  slug: adobe-aem-content-fragments-delivery-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: API definitions for folder management capabilities in Adobe Experience Manager. To configure a client to access to these APIs, visit the Adobe Developer Console and add the "AEM Assets Author API" car
  name: Adobe Experience Manager Folders API
  phrasing_intents:
  - id: getFoldersByPath
    intent: List the contents of a folder
    question: What files and folders are inside a given path?
  - id: headFoldersByPath
    intent: Check a folder's contents without fetching them
    question: Can I check whether a folder exists and get its ETag without downloading its contents?
  - id: createFolders
    intent: Create new folders in a batch
    question: How do I create several folders at once in AEM, including any missing parent folders?
  - id: deleteFoldersByPath
    intent: Delete folders by their paths
    question: How do I delete a batch of folders by their paths?
  - id: headFolderById
    intent: Check a folder's contents without retrieving them
    question: Can I verify a folder exists before fetching its contents?
  - id: getFolderById
    intent: List the contents of a folder by its ID
    question: Which assets and subfolders sit inside a folder when I already know its ID?
  - id: deleteFolder
    intent: Delete a folder by its ID
    question: How do I delete a single folder using its ID?
  - id: getFolderJobStatus
    intent: Check the status of a folder job
    question: Is my folder creation or deletion job still running?
  phrasing_ops: 9
  slug: adobe-aem-folders-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: Forms API
  name: Adobe Experience Manager Forms API
  phrasing_intents:
  - id: getFormList
    intent: List forms available to me
    question: Which adaptive forms can I access through the Forms API?
  - id: getFormDefinition
    intent: Get a form's definition
    question: How do I fetch the JSON definition of an adaptive form?
  - id: getFormDefinitionWithLocale
    intent: Get a localized form definition
    question: Can I retrieve the localized definition of a form for a specific locale?
  - id: listForms
    intent: List forms (legacy endpoint)
    question: Is the older /af/listforms endpoint still supported?
  - id: getForm
    intent: Get a form definition (deprecated API)
    question: Is the older form definition lookup still available, and what form ID does it take?
  - id: getFormWithLocale
    intent: Get a localized form definition (legacy)
    question: Can I fetch a form's localized definition with the older /af endpoint?
  - id: getFormData
    intent: Get saved form data
    question: Can I retrieve the data a user saved in a form draft?
  - id: submitForm
    intent: Submit an adaptive form
    question: How do I submit a completed adaptive form?
  phrasing_ops: 13
  slug: adobe-aem-forms-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: Content Fragment Visualization Templates APIs
  name: Adobe Experience Manager Content Fragment Visualization Templates APIs
  phrasing_intents:
  - id: createTemplate
    intent: Create a template for a content fragment model
    question: How do I create a new HTML template for a content fragment model?
  - id: listTemplates
    intent: List a content fragment model's templates
    question: Which HTML templates are available for a content fragment model?
  - id: getTemplate
    intent: Get a content fragment model template
    question: What HTML content does a model template contain?
  - id: headTemplate
    intent: Check a content fragment model template exists
    question: Is a given template on a content fragment model still available?
  - id: updateTemplate
    intent: Replace a content fragment model template
    question: How do I replace an existing template on a content fragment model?
  - id: deleteTemplate
    intent: Delete a content fragment model template
    question: How do I permanently remove a template from a content fragment model?
  - id: renderFragmentPreview
    intent: Render a content fragment as HTML
    question: How do I preview a content fragment rendered with a template?
  - id: publishHtmlFragment
    intent: Publish a rendered content fragment
    question: How do I publish a rendered content fragment to the delivery tier?
  phrasing_ops: 8
  slug: adobe-aem-content-fragments-visualization-templates-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: This API supports AEM as a Cloud Service version 2026.01 or newer and AEM 6.5 LTS SP2 or newer
  name: Adobe Experience Manager Launches for Content Fragments API
  phrasing_intents:
  - id: getLaunches
    intent: List content fragment launches
    question: Which content fragment launches have I created?
  - id: createLaunch
    intent: Create a content fragment launch
    question: How do I bundle content fragments into a launch?
  - id: deleteLaunch
    intent: Delete a content fragment launch
    question: How do I delete a launch I no longer need?
  - id: getLaunch
    intent: Get a content fragment launch
    question: What sources and settings does a launch have?
  - id: updateLaunchDetails
    intent: Update a launch's title, description and settings
    question: How do I rename a launch or change its description?
  - id: get-launch-sources
    intent: List the sources of a launch
    question: Which content fragments are in a launch?
  - id: editLaunch
    intent: Add or remove sources from a launch
    question: How do I add content fragments to an existing launch?
  - id: performLaunchRebase
    intent: Rebase a launch over production or another launch
    question: How do I refresh a launch's sources from production?
  phrasing_ops: 14
  slug: adobe-aem-launches-api
- baseURL: https://{bucket}.adobeaemcloud.com
  baseurl_source: declared
  description: Translation Management API
  name: Adobe Experience Manager Translation Management API
  phrasing_intents:
  - id: createTranslationProject
    intent: Create a translation project
    question: How do I start a new translation project for a set of pages?
  - id: getTranslationProject
    intent: Get a translation project
    question: What languages and TIF config does a translation project use?
  - id: updateTranslationProject
    intent: Update a translation project
    question: How do I add a destination language to an existing translation project?
  - id: deleteTranslationProject
    intent: Delete a translation project
    question: How do I delete a translation project?
  - id: updateTranslationProjectContent
    intent: Add or remove content from all jobs in a project
    question: How do I add new pages to every target language job in a project?
  - id: bulkTranslationJobExecution
    intent: Start, complete, cancel or archive all translation jobs
    question: How do I start translation on all target languages of a project at once?
  - id: getTranslationJob
    intent: Get a translation job
    question: What is the status of a specific translation job?
  - id: deleteTranslationJob
    intent: Delete a translation job
    question: How do I delete a translation job?
  phrasing_ops: 16
  slug: adobe-aem-translation-api
- baseURL: https://platform.adobe.io/data/foundation/access-control
  baseurl_source: declared
  description: Access Control in Adobe Experience Platform allows organization administrators to assign roles and permissions for various Platform capabilities. The Access Control API provides a public endpoint to r
  name: Adobe Experience Platform Access Control API
  phrasing_intents:
  - id: listPolicyNames
    intent: List permission names and resource types
    question: Which permission names and resource types can I use when building access policies?
  - id: listEffectiveAclPolicies
    intent: List a user's effective access policies
    question: Which policies actually apply to a user on a given resource in a sandbox?
  - id: listExistingRoles
    intent: List all roles in an organization
    question: What roles currently exist in our Experience Platform organization?
  - id: createRole
    intent: Create a role
    question: How do I create a new role with a name and description?
  - id: retrieveRole
    intent: Get a role
    question: How do I look up one role by its ID?
  - id: updateRole
    intent: Patch a role's properties
    question: Can I add or remove a single property on a role without resending it?
  - id: updateRoleByRoleId
    intent: Replace a role's name and description
    question: How do I rename a role and update its description?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role I no longer need?
  phrasing_ops: 19
  slug: adobe-aep-access-control-api
- baseURL: https://platform.adobe.io/data/core/activation/disflowprovider
  baseurl_source: declared
  description: 'Use the Ad Hoc Activation API to activate audiences on-demand to batch file-based destinations in Adobe Experience Platform, without waiting for the next scheduled export. - **Related documentation**:'
  name: Adobe Experience Platform Ad Hoc Activation API
  phrasing_intents:
  - id: runAdhocActivation
    intent: Export audiences to file-based destinations on demand
    question: Can I export audiences to a batch file destination right now instead of waiting for the next scheduled export?
  phrasing_ops: 1
  slug: adobe-aep-ad-hoc-activation-api
- baseURL: https://platform.adobe.io/data/foundation
  baseurl_source: declared
  description: Adobe Experience Platform allows you to audit user activity for various services and capabilities in the form of audit logs. Each action recorded in a log contains metadata that indicates the action t
  name: Adobe Experience Platform Audit Query API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit events
    question: Who changed what in Experience Platform last week?
  - id: exportAuditEvents
    intent: Export audit events
    question: How do I download the full audit log for compliance?
  phrasing_ops: 2
  slug: adobe-aep-audit-query-api
- baseURL: https://platform.adobe.io/data/foundation/import
  baseurl_source: declared
  description: Batch ingestion allows you to ingest data into Adobe Experience Platform as batch files. Batches are units of data that consist of one or more files to be ingested as a single unit. Once ingested, bat
  name: Adobe Experience Platform Batch Ingestion API
  phrasing_intents:
  - id: createBatch
    intent: Create a batch for data ingestion
    question: How do I create a batch to ingest data into Experience Platform?
  - id: uploadSmallFile
    intent: Upload a small file to a batch
    question: How do I upload a file to a dataset inside an existing batch?
  - id: uploadLargeFilePart
    intent: Upload a part of a large file to a batch
    question: How do I upload a part of a large file that is over 256MB?
  - id: completeLargeFileUpload
    intent: Initialize or finish a large file upload
    question: How do I start uploading a large file to a batch?
  - id: getLargeFileStatus
    intent: Check how much of a large file has been uploaded
    question: How far along is my large file upload?
  - id: retrievePreview
    intent: Preview data in a batch
    question: Can I see a preview of the data I uploaded to a batch?
  - id: completeBatch
    intent: Signal a batch is ready for promotion
    question: How do I tell Experience Platform the batch upload is finished?
  phrasing_ops: 7
  slug: adobe-aep-batch-ingestion-api
- baseURL: https://{environment}.adobe.io/data/foundation/export
  baseurl_source: declared
  description: 'Data Access supports limited data egress from Adobe Experience Platform for very particular synchronous use cases. This API has a 60-second response time limit. For large data exports or regular data '
  name: Adobe Experience Platform Data Access API
  phrasing_intents:
  - id: listDatasetFiles
    intent: List the files in a batch
    question: Which files were processed in a batch?
  - id: retrieveFailedBatch
    intent: List files that failed in a batch
    question: Which files failed to process in a batch?
  - id: retrieveBatchMeta
    intent: List a batch's meta files
    question: What meta files are available for a batch?
  - id: retrieveDatasetFile
    intent: Download a dataset file
    question: How do I download a dataset file?
  - id: retrieveDatasetFileHeaders
    intent: Get a file's headers without downloading it
    question: Can I check a file's size and type without downloading it?
  - id: retrieveDatasetPreview
    intent: Preview the first 100 rows of a dataset
    question: Can I see a sample of a dataset's rows before downloading it?
  phrasing_ops: 6
  slug: adobe-aep-data-access-api
- baseURL: https://{environment}.adobe.io
  baseurl_source: declared
  description: Use the Adobe Experience Platform Data Distiller Authorization API to manage IP-based access restrictions for Query Service by controlling which IP addresses are allowed. With this tool, you can confi
  name: Adobe Experience Platform Data Distiller Authorization API
  phrasing_intents:
  - id: retrieveIPRanges
    intent: List the allowed IP ranges for a sandbox
    question: Which IP addresses are allowed to access my sandbox?
  - id: setIPRanges
    intent: Set the allowed IP ranges for a sandbox
    question: How do I restrict a sandbox to specific IP addresses?
  - id: deleteIPRanges
    intent: Clear the IP access list for a sandbox
    question: How do I remove all IP address restrictions from a Data Distiller sandbox?
  - id: validateIPAddress
    intent: Check whether an IP can access a sandbox
    question: Is a given IP address allowed to access my sandbox?
  phrasing_ops: 4
  slug: adobe-aep-data-distiller-auth-api
- baseURL: https://{environment}.adobe.io
  baseurl_source: declared
  description: 'Use the Data Hygiene REST API to schedule expiration dates for datasets or delete stored customer personal data in Experience Platform. - **Related documentation**: - [Advanced Data Lifecycle Manageme'
  name: Adobe Experience Platform Data Hygiene API
  phrasing_intents:
  - id: listQuotas
    intent: Check data hygiene quota usage
    question: How many dataset expirations can my organization schedule before hitting the quota?
  - id: listTtl
    intent: List dataset expiration configurations
    question: Which datasets are set to expire automatically in my organization?
  - id: createTtl
    intent: Schedule a dataset for automatic expiration
    question: How do I set a dataset to expire automatically after a certain date?
  - id: getTtl
    intent: Get a dataset expiration configuration
    question: What expiry date is set on a particular dataset expiration?
  - id: updateTtl
    intent: Change an existing dataset expiration
    question: Can I move up the expiry date on a dataset that is still pending?
  - id: deleteTtl
    intent: Cancel a pending dataset expiration
    question: How do I cancel a dataset expiration that hasn't run yet?
  - id: getWorkOrders
    intent: List data hygiene work orders
    question: What data hygiene actions are currently in progress as work orders?
  - id: createWorkOrder
    intent: Submit a data hygiene work order
    question: How do I request that a dataset be deleted after a certain date?
  phrasing_ops: 11
  slug: adobe-aep-data-hygiene-api
- baseURL: https://platform.adobe.io/data/foundation/conversion
  baseurl_source: declared
  description: Data Prep allows data engineers to map, transform, and validate data to and from Experience Data Model (XDM). Use the Data Prep API to programmatically create mapping sets and functions, and transform
  name: Adobe Experience Platform Data Prep API
  phrasing_intents:
  - id: validateExpression
    intent: Validate an expression in the EL language
    question: Can I check an expression written in the Experience Language before using it?
  - id: listMappingSetFunctions
    intent: List EL mapping set functions
    question: Which expressions can I use in a mapping set?
  - id: listMappingSetOperators
    intent: List EL mapping set operators
    question: What operators can I use in mapping set expressions?
  - id: listMappingSets
    intent: List mapping sets
    question: What mapping sets exist in my Experience Platform sandbox?
  - id: createMappingSet
    intent: Create a mapping set
    question: How do I create a mapping set that transforms my source schema into an XDM schema?
  - id: validateMappingSet
    intent: Validate a mapping set
    question: Can I check a mapping set for errors before saving it?
  - id: previewMappingSet
    intent: Preview a mapping set
    question: Can I preview how a mapping set transforms sample data?
  - id: retrieveMappingSet
    intent: Get a mapping set
    question: How do I view the mappings and schema of one mapping set?
  phrasing_ops: 11
  slug: adobe-aep-data-prep-api
- baseURL: https://platform.adobe.io/data/foundation/dataset
  baseurl_source: declared
  description: Use the several endpoints provided by The Dataset Service API to manage data usage labels for existing datasets within the Data Lake. Data usage labels are part of Adobe Experience Platform Data Gover
  name: Adobe Experience Platform Dataset Service API
  phrasing_intents:
  - id: retrieveDatasetLabels
    intent: Get the data usage labels on a dataset
    question: Which data usage labels are applied to a dataset?
  - id: updateDatasetLabels
    intent: Replace the data usage labels on a dataset
    question: How do I change the data usage labels on a dataset?
  - id: addDatasetLabels
    intent: Add data usage labels to a dataset (deprecated)
    question: Is the add labels endpoint still supported for adding labels to a dataset?
  phrasing_ops: 3
  slug: adobe-aep-dataset-service-api
- baseURL: https://platform.adobe.io/data/core/activation/authoring
  baseurl_source: declared
  description: Adobe Experience Platform Destination SDK (also referred to as the *Destination Authoring API*) is a suite of configuration APIs that allow you to configure destination integration patterns for Experi
  name: Adobe Experience Platform Destination Authoring API
  phrasing_intents:
  - id: listDestinations
    intent: List destination configurations
    question: Which destinations have I configured for sending audience data?
  - id: createDestination
    intent: Create a destination configuration
    question: How do I set up a new destination for audience data?
  - id: retrieveDestination
    intent: Get a destination configuration
    question: What authentication and schema settings does one of my destinations use?
  - id: updateDestination
    intent: Update a destination configuration
    question: Can I change the authentication settings of an existing destination?
  - id: deleteDestination
    intent: Delete a destination configuration
    question: Can I remove a destination configuration I no longer use?
  - id: listDestinationServer
    intent: List destination server configurations
    question: Which destination server configurations are set up for my Adobe Experience Platform organization?
  - id: createDestinationServer
    intent: Create a destination server configuration
    question: How do I set up a new server to send data to my own endpoint?
  - id: retrieveDestinationServer
    intent: Get a destination server configuration
    question: What authentication and endpoint details are configured on one destination server?
  phrasing_ops: 29
  slug: adobe-aep-destination-authoring-api
- baseURL: https://{environment}.adobe.io/data/foundation/flowservice
  baseurl_source: declared
  description: Use the Adobe Experience Platform Flow Service API to connect and activate data to various destinations within and outside of Adobe Experience Platform. This API reference is centered on exporting dat
  name: Adobe Experience Platform Flow Service API - Destinations
  phrasing_intents:
  - id: getConnections
    intent: List destination base connections
    question: Which destination base connections have I set up for my destinations?
  - id: postTargetBaseConnection
    intent: Create a destination base connection
    question: How do I create a base connection to a destination like SFTP?
  - id: getConnectionById
    intent: Get a destination base connection
    question: What are the details of one destination base connection?
  - id: patchConnectionById
    intent: Update a destination base connection
    question: Can I change the credentials on a destination base connection?
  - id: deleteConnectionById
    intent: Delete a destination base connection
    question: How do I remove a destination base connection?
  - id: getSourceConnections
    intent: List source connections for destinations
    question: Which source connections feed my destination connections?
  - id: postSourceConnection
    intent: Create a source connection for destinations
    question: How do I connect a destination to the Profile Store or Data Lake?
  - id: getSourceConnectionById
    intent: Get a source connection for destinations
    question: What are the details of one destination source connection?
  phrasing_ops: 20
  slug: adobe-aep-destinations-api
- baseURL: https://platform.adobe.io/data/foundation/flowservice
  baseurl_source: declared
  description: Adobe Experience Platform allows data to be ingested from external sources while providing you with the ability to structure, label, and enhance incoming data using Platform services. You can ingest d
  name: Adobe Experience Platform Flow Service API - Sources
  phrasing_intents:
  - id: listConnections
    intent: List base connections
    question: Which base connections have I set up for my data sources?
  - id: createConnection
    intent: Create a base connection
    question: How do I connect a new source to Experience Platform?
  - id: retrieveConnection
    intent: Get a base connection
    question: What are the details of one base connection?
  - id: testConnection
    intent: Test a base connection's connectivity
    question: Is my base connection still connected?
  - id: getByConnectionId
    intent: Explore a base connection's data
    question: What tables or files does my base connection contain?
  - id: performAction
    intent: Update a base connection's state
    question: How do I change the state of an existing connection?
  - id: deleteConnection
    intent: Delete a base connection
    question: How do I remove a base connection I no longer use?
  - id: patchConnection
    intent: Update a base connection
    question: How do I rename an existing base connection?
  phrasing_ops: 45
  slug: adobe-aep-flow-service-api
- baseURL: https://{environment}.adobe.io/data/core
  baseurl_source: declared
  description: Delivering relevant digital experiences requires having a complete understanding of your customer. This is made more difficult when your customer data is fragmented across disparate systems, causing e
  name: Adobe Experience Platform Identity Service API
  phrasing_intents:
  - id: retrieveIdentity
    intent: Look up an identity by namespace and ID
    question: How do I find the XID for a customer when I only have their email address?
  - id: getGraphs
    intent: Find linked identities in a graph
    question: How do I see all identities linked to a customer across devices?
  - id: listClusterMembers
    intent: List cluster members (deprecated)
    question: How do I find all identities in the same cluster as one identity?
  - id: getListOfClusterMembers
    intent: List linked identities for several identities (deprecated)
    question: Is the older cluster membership lookup still supported?
  - id: getIdNamespaces
    intent: List identity namespaces
    question: What identity namespaces exist for my Experience Platform organization?
  - id: createNamespace
    intent: Create a custom identity namespace
    question: How do I create a new identity namespace for my own customer ID type?
  - id: retrieveIdentityNamespace
    intent: Get a custom identity namespace
    question: How do I see the details of a custom identity namespace I created?
  - id: updateIdentityNamespace
    intent: Update a custom identity namespace
    question: How do I rename or change the ID type of an existing identity namespace?
  phrasing_ops: 8
  slug: adobe-aep-identity-service-api
- baseURL: https://{environment}.adobe.io
  baseurl_source: declared
  description: 'Use the MTLS Service API to securely retrieve public certificates for your Adobe applications. - **Related documentation**: - [MTLS Service API overview](https://experienceleague.adobe.com/en/docs/exp'
  name: Adobe Experience Platform MTLS Service API
  phrasing_intents:
  - id: retrieveCertificates
    intent: List public certificates for my apps
    question: Which public certificates are issued for my Adobe applications?
  phrasing_ops: 1
  slug: adobe-aep-mtls-service-api
- baseURL: https://platform.adobe.io/data/infrastructure/observability/insights
  baseurl_source: declared
  description: 'Use the Observability Insights API to programmatically retrieve and monitor metric data for various Adobe Experience Platform features. * **Related documentation**: * [Observability Insights documenta'
  name: Adobe Experience Platform Observability Insights API
  phrasing_intents:
  - id: retrieveMetricsV1
    intent: Get deprecated metric data by metric name
    question: How do I pull metric data for a single metric using the older GET endpoint?
  - id: retrieveMetricsV2
    intent: Get metric data with a POST payload
    question: How do I get metric data for several metrics over a date range with the POST endpoint?
  phrasing_ops: 2
  slug: adobe-aep-observability-insights-api
- baseURL: https://platform.adobe.io/data/foundation/dulepolicy
  baseurl_source: declared
  description: Adobe Experience Platform Data Governance simplifies and streamlines the process of categorizing data and creating data usage policies. Once data labels have been applied and data usage policies are i
  name: Adobe Experience Platform Policy Service API
  phrasing_intents:
  - id: listCoreLabels
    intent: List the built-in data usage labels
    question: Which core data usage labels are available for data governance?
  - id: retrieveCoreLabel
    intent: Get a built-in data usage label
    question: What does a specific core data usage label cover?
  - id: listCustomLabels
    intent: List custom data usage labels
    question: What custom data usage labels have I created?
  - id: retrieveCustomLabel
    intent: Get a custom data usage label
    question: What are the details of one custom data usage label?
  - id: createUpdateCustomLabel
    intent: Create or update a custom data usage label
    question: How do I create a custom data usage label?
  - id: listCorePolicies
    intent: List the built-in data usage policies
    question: Which core data usage policies are available?
  - id: retrieveCorePolicy
    intent: Get a built-in data usage policy
    question: What does a specific core data usage policy say?
  - id: listCustomPolicies
    intent: List custom data usage policies
    question: What custom data usage policies have I created?
  phrasing_ops: 26
  slug: adobe-aep-policy-service-api
- baseURL: https://{environment}.adobe.io/data/core/privacy
  baseurl_source: declared
  description: Adobe Experience Platform Privacy Service provides a common, centralized facilitation of access/delete requests and opt-out-of-sale requests for private data on Adobe Experience Cloud applications. Th
  name: Adobe Experience Platform Privacy Service API
  phrasing_intents:
  - id: processCCPASalesConsent
    intent: Process an opt-out-of-sale request
    question: How do I record a customer's request to opt out of having their data sold?
  - id: listPrivacyJobs
    intent: List privacy jobs
    question: Which privacy jobs are still in progress for a given regulation?
  - id: createPrivacyJob
    intent: Create a privacy job to access or delete user data
    question: How do I request access to a customer's data across my Experience Platform apps?
  - id: retrievePrivacyJob
    intent: Get a privacy job
    question: What is the status of a privacy job I created?
  - id: retrievePrivacyJobContent
    intent: Download customer access data from a privacy job
    question: How do I download the customer data returned by a privacy job?
  phrasing_ops: 5
  slug: adobe-aep-privacy-service-api
- baseURL: https://{environment}.adobe.io/data/core
  baseurl_source: declared
  description: Use Real-time Customer Profile to drive coordinated, consistent and relevant experiences for your customers no matter where or when they interact with your brand. Profile provides a holistic view of e
  name: Adobe Experience Platform Real-time Customer Profile API
  phrasing_intents:
  - id: listComputedAttributes
    intent: List computed attributes
    question: Which computed attributes are defined in Profile?
  - id: createComputedAttribute
    intent: Create a computed attribute
    question: How do I define a computed attribute from a PQL expression?
  - id: retrieveComputedAttribute
    intent: Get a computed attribute
    question: What expression and status does a computed attribute have?
  - id: deleteComputedAttribute
    intent: Delete a computed attribute
    question: How do I remove a computed attribute I no longer use?
  - id: updateComputedAttribute
    intent: Update a computed attribute
    question: Can I change the status of an existing computed attribute?
  - id: getMany
    intent: List merge policies
    question: What merge policies exist for a given schema?
  - id: createMergePolicy
    intent: Create a merge policy
    question: How do I create a merge policy that deduplicates profiles by email?
  - id: retrieveMergePolicy
    intent: Get a merge policy
    question: What identity graph and attribute merge does a merge policy use?
  phrasing_ops: 21
  slug: adobe-aep-profile-api
- baseURL: https://platform.adobe.io/data/foundation/query
  baseurl_source: declared
  description: Use the Adobe Experience Platform Query Service API to query Platform data with standard SQL. With this serverless tool, you can join any datasets in the [Experience Platform Data Lake](https://experi
  name: Adobe Experience Platform Query Service API
  phrasing_intents:
  - id: listConnectionParameters
    intent: List connection parameters
    question: What connection parameters are available for the interactive interface?
  - id: listQueries
    intent: List my queries
    question: Which queries have I run in Query Service?
  - id: createQuery
    intent: Run a SQL query
    question: How do I run a SQL query against my Experience Platform data?
  - id: retrieveQuery
    intent: Get a query
    question: What SQL and status does a specific query have?
  - id: cancelQuery
    intent: Cancel or soft delete a query
    question: How do I stop a long-running query?
  - id: listSchedules
    intent: List query schedules
    question: What scheduled queries exist for my organization?
  - id: createSchedule
    intent: Schedule a query to run automatically
    question: How do I run a query on a recurring schedule?
  - id: retrieveSchedule
    intent: Get a scheduled query's details
    question: What state and cadence does a scheduled query have?
  phrasing_ops: 28
  slug: adobe-aep-query-service-api
- baseURL: https://reactor.adobe.io
  baseurl_source: declared
  description: 'Use the Reactor API to programmatically manage resources and develop tag extensions in Adobe Experience Platform. **Related documentation**: * [Tags overview and UI documentation](https://adobe.com/go'
  name: Adobe Experience Platform Reactor API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies exist in my Adobe Experience Platform org?
  - id: retrieveCompany
    intent: Get a company
    question: What details are stored for one company?
  - id: listProperties
    intent: List a company's properties
    question: What properties belong to a company?
  - id: createProperty
    intent: Create a property
    question: How do I create a new property for a company?
  - id: listAppConfigurations
    intent: List a company's app configurations
    question: Which app configurations exist for a company?
  - id: createAppConfiguration
    intent: Create an app configuration
    question: How do I add an app configuration to a company?
  - id: retrieveProperty
    intent: Get a property
    question: What are the settings of one property?
  - id: deleteProperty
    intent: Delete a property
    question: How do I delete a property?
  phrasing_ops: 137
  slug: adobe-aep-reactor-api
- baseURL: https://{environment}.adobe.io/collaboration/metadata
  baseurl_source: declared
  description: 'Use the Real-Time CDP Collaboration API to integrate external applications with Real-Time CDP Collaboration. - **Related documentation**: - [Real-Time CDP Collaboration documentation](https://experien'
  name: Adobe Experience Platform Real-Time CDP Collaboration API
  phrasing_intents:
  - id: createCollaborator
    intent: Create a collaboration collaborator
    question: How do I add a new collaborator to a collaboration?
  - id: getCollaborator
    intent: Get a collaboration collaborator
    question: What type and use cases does a collaborator have?
  - id: listBrands
    intent: List a collaborator's brands
    question: Which brands has a collaborator created?
  - id: createBrand
    intent: Create a brand under a collaborator
    question: How do I create a brand under a collaboration collaborator?
  - id: listAudiences
    intent: List a collaborator's audiences
    question: Which audiences does a collaborator own or can see?
  - id: getAudience
    intent: Get an audience
    question: What are the details of one audience?
  - id: deleteAudience
    intent: Delete an audience
    question: How do I delete an audience I own?
  - id: evaluateAudiences
    intent: Evaluate an audience expression
    question: Can I compute overlap for a set-algebra audience expression without saving a new audience?
  phrasing_ops: 15
  slug: adobe-aep-rtcdp-collaboration-api
- baseURL: https://{environment}.adobe.io/data/foundation
  baseurl_source: declared
  description: Adobe Experience Platform provides virtual sandbox environments which provide isolation and access control for Platform integrations. Use sandboxes for application lifecycle management, project manage
  name: Adobe Experience Platform Sandbox API
  slug: adobe-aep-sandbox-api
- baseURL: https://platform.adobe.io/data/foundation/schemaregistry
  baseurl_source: declared
  description: Use the Schema Registry API to access the Schema Library within Adobe Experience Platform. The registry provides a user interface and RESTful API from which all available library resources are accessi
  name: Adobe Experience Platform Schema Registry API
  phrasing_intents:
  - id: retrieveStats
    intent: Get schema registry usage stats
    question: How many schemas have I stored in the schema registry?
  - id: listFieldGroups
    intent: List field groups in a container
    question: Which field groups are available in my tenant container?
  - id: retrieveFieldGroup
    intent: Get a field group
    question: How do I look up one field group by its ID?
  - id: createFieldGroup
    intent: Create a custom field group
    question: How do I define a reusable set of fields for profiles?
  - id: updateFieldGroup
    intent: Replace a custom field group
    question: How do I overwrite a custom field group with a new definition?
  - id: patchFieldGroup
    intent: Patch a custom field group
    question: Can I rename a single field in a field group without resending it all?
  - id: removeFieldGroup
    intent: Delete a custom field group
    question: How do I delete a custom field group I no longer use?
  - id: listSchemas
    intent: List schemas in a container
    question: Which XDM schemas are defined in my tenant container?
  phrasing_ops: 44
  slug: adobe-aep-schema-registry-api
- baseURL: https://platform.adobe.io/data/core/ups
  baseurl_source: declared
  description: Adobe Experience Platform Segmentation Service provides a user interface and RESTful API that allows you to create audiences through segment definitions or other sources from your Real-Time Customer P
  name: Adobe Experience Platform Segmentation Service API
  phrasing_intents:
  - id: listAudiences
    intent: List audiences
    question: Which audiences have I created in Experience Platform?
  - id: createAudience
    intent: Create an audience
    question: How do I create a new audience in Experience Platform?
  - id: getAudience
    intent: Retrieve an audience
    question: What are the details of one audience?
  - id: deleteAudience
    intent: Delete an audience
    question: How do I delete an audience I no longer need?
  - id: patchAudience
    intent: Update some attributes of an audience
    question: How do I change just one attribute of an audience?
  - id: updateAudience
    intent: Overwrite an existing audience
    question: How do I replace an existing audience with a completely new definition?
  - id: bulkGetAudiences
    intent: Retrieve several audiences at once
    question: Can I fetch multiple audiences in one call?
  - id: listExportJobs
    intent: List profile export jobs
    question: Which profile export jobs have I run?
  phrasing_ops: 39
  slug: adobe-aep-segmentation-api
- baseURL: https://platform.adobe.io/data/sensei
  baseurl_source: declared
  description: Sensei Machine Learning API provides a mechanism for data scientists to organize and manage ML services from algorithm onboarding through experimentation and to service deployment. Related documentati
  name: Adobe Experience Platform Sensei Machine Learning API
  phrasing_intents:
  - id: retrieveEngines
    intent: List Sensei ML engines
    question: Which machine learning engines are available in Sensei?
  - id: createEngine
    intent: Create a Sensei ML engine
    question: How do I create a new machine learning engine?
  - id: retrieveDockerRegistryInfo
    intent: Get the Docker registry details
    question: What registry does the AEP engine use for container images?
  - id: retrieveEngine
    intent: Get a Sensei ML engine
    question: What are the details of one ML engine?
  - id: updateEngine
    intent: Update a Sensei ML engine
    question: How do I rename an existing ML engine?
  - id: deleteEngine
    intent: Delete a Sensei ML engine
    question: How do I delete an ML engine?
  - id: listMLInstances
    intent: List ML instances
    question: Which ML instances exist for my engines?
  - id: createMLInstance
    intent: Create an ML instance
    question: How do I create an ML instance from an engine?
  phrasing_ops: 41
  slug: adobe-aep-sensei-machine-learning-api
- baseURL: https://dcs.adobedc.net
  baseurl_source: declared
  description: 'Streaming ingestion allows you to send data from client and server-side devices to Experience Platform in real time. Platform supports the use of data inlets to stream incoming experience data, which '
  name: Adobe Experience Platform Streaming Ingestion API
  phrasing_intents:
  - id: sendMessage
    intent: Stream a single message to Experience Platform
    question: How do I send a single real-time event to Experience Platform?
  - id: postBatchOfStreamingMessages
    intent: Stream a batch of messages to Experience Platform
    question: Can I send many real-time events in one request?
  phrasing_ops: 2
  slug: adobe-aep-streaming-ingestion-api
- baseURL: https://experience.adobe.io
  baseurl_source: declared
  description: 'Use the Unified Tags API to create folders, tags, and tag categories, which let you better organize your business objects. - **Related documentation**: - [Unified Tags documentation](https://experienc'
  name: Adobe Experience Platform Unified Tags API
  phrasing_intents:
  - id: createFolder
    intent: Create a folder for segments or datasets
    question: How do I create a folder to organize my segments?
  - id: retrieveFolder
    intent: Get a folder's details
    question: What are the details of a segment folder?
  - id: updateFolder
    intent: Update a folder
    question: How do I rename or change a segment or dataset folder?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a segment folder?
  - id: getSubfolders
    intent: List a folder's subfolders
    question: Which subfolders sit inside a segment folder?
  - id: validateFolder
    intent: Check a folder is eligible for objects
    question: Is a segment folder ready to hold segments?
  - id: listTagCategories
    intent: List tag categories
    question: What tag categories exist for tagging segments?
  - id: createTagCategory
    intent: Create a tag category
    question: How do I create a new category for my tags?
  phrasing_ops: 17
  slug: adobe-aep-unified-tags-api
- description: The Adobe Fonts API (formerly Typekit API) provides programmatic access to Adobe's font library for web and application integration. The API supports querying font family information and variations, c
  name: Adobe Fonts API
  slug: fonts-api
- description: Upload and manage document assets.
  name: Adobe Creative Cloud Assets API
  slug: adobe-creative-cloud-assets-api
- description: Operations on library elements (assets).
  name: Adobe Creative Cloud Elements API
  slug: adobe-creative-cloud-elements-api
- description: Extract content from PDF documents.
  name: Adobe Creative Cloud Extraction API
  slug: adobe-creative-cloud-extraction-api
- description: Generative fill, expand, and editing operations.
  name: Adobe Creative Cloud Image Editing API
  slug: adobe-creative-cloud-image-editing-api
- description: Text-to-image and image generation operations.
  name: Adobe Creative Cloud Image Generation API
  slug: adobe-creative-cloud-image-generation-api
- description: Operations on Creative Cloud Libraries.
  name: Adobe Creative Cloud Libraries API
  slug: adobe-creative-cloud-libraries-api
- description: Asset licensing and download operations.
  name: Adobe Creative Cloud Licensing API
  slug: adobe-creative-cloud-licensing-api
- description: Member profile and license history operations.
  name: Adobe Creative Cloud Member API
  slug: adobe-creative-cloud-member-api
- description: Create, convert, and manipulate PDF documents.
  name: Adobe Creative Cloud PDF Operations API
  slug: adobe-creative-cloud-pdf-operations-api
- description: Asset search and discovery operations.
  name: Adobe Creative Cloud Search API
  slug: adobe-creative-cloud-search-api
- description: Upload and utility operations.
  name: Adobe Creative Cloud Utilities API
  slug: adobe-creative-cloud-utilities-api
arazzos:
- description: Upload a PDF, auto-tag it for accessibility, poll the job, and fetch the tagged result.
  name: Adobe Auto-tag a PDF For Accessibility
  slug: adobe-auto-tag-pdf-workflow
- description: Upload two PDFs, combine them into a single document, poll the job, and fetch the merged result.
  name: Adobe Combine Two PDFs Into One
  slug: adobe-combine-pdfs-workflow
- description: Upload a PDF, compress it to reduce file size, poll the job, and fetch the smaller result.
  name: Adobe Compress a PDF
  slug: adobe-compress-pdf-workflow
- description: Upload a source document, convert it to PDF, poll the async job, and fetch the download URI.
  name: Adobe Create PDF From Source File
  slug: adobe-create-pdf-workflow
- description: Upload a PDF, delete a page range, poll the job, and fetch the trimmed result.
  name: Adobe Delete Pages From a PDF
  slug: adobe-delete-pages-workflow
- description: Resolve a download URI for a finished output asset, then delete it from the platform.
  name: Adobe Download Then Clean Up an Asset
  slug: adobe-download-and-cleanup-asset-workflow
- description: Upload a PDF, export it to DOCX/PPTX/XLSX/RTF/image, poll the job, and fetch the result.
  name: Adobe Export PDF To Another Format
  slug: adobe-export-pdf-workflow
- description: Upload a PDF, extract text and tables into structured JSON, poll the job, and fetch the result.
  name: Adobe Extract Content From a PDF
  slug: adobe-extract-pdf-workflow
- description: Upload a Word template, merge JSON data into it, poll the job, and fetch the generated document.
  name: Adobe Generate a Document From a Template
  slug: adobe-generate-document-workflow
- description: Upload a PDF, request its metadata properties, and poll the job until done or failed.
  name: Adobe Inspect PDF Properties
  slug: adobe-inspect-pdf-properties-workflow
- description: Upload a scanned PDF, run OCR to make it searchable, poll the job, and fetch the result.
  name: Adobe OCR a Scanned PDF
  slug: adobe-ocr-pdf-workflow
- description: Upload a PDF, apply password protection and encryption, poll the job, and fetch the result.
  name: Adobe Protect a PDF With a Password
  slug: adobe-protect-pdf-workflow
- description: Upload a protected PDF, unlock it with its password, poll the job, and fetch the result.
  name: Adobe Remove Protection From a PDF
  slug: adobe-remove-protection-workflow
- description: Upload a PDF, rotate a page range, poll the job, and fetch the rotated result.
  name: Adobe Rotate Pages In a PDF
  slug: adobe-rotate-pages-workflow
- description: Upload a PDF, split it by page count into multiple files, poll the job, and fetch the result.
  name: Adobe Split a PDF
  slug: adobe-split-pdf-workflow
artifact_total: 500
asyncapis:
- description: ''
  name: Adobe Pdf Services Webhooks
  slug: adobe-pdf-services-webhooks
collections:
- collection_type: postman
  name: Adobe PDF Services API
  slug: postman-adobe-pdf-services-api
- collection_type: open
  name: Adobe PDF Services Accessibility Auto-Tag API
  slug: open-adobe-accessibility-auto-tag-api
- collection_type: open
  name: Adobe PDF Services Assets API
  slug: open-adobe-assets-api
- collection_type: open
  name: Adobe PDF Services Combine PDF API
  slug: open-adobe-combine-pdf-api
- collection_type: open
  name: Adobe PDF Services Compress PDF API
  slug: open-adobe-compress-pdf-api
- collection_type: open
  name: Adobe PDF Services Create PDF API
  slug: open-adobe-create-pdf-api
- collection_type: open
  name: Adobe PDF Services Delete Pages API
  slug: open-adobe-delete-pages-api
- collection_type: open
  name: Adobe PDF Services Document Generation API
  slug: open-adobe-document-generation-api
- collection_type: open
  name: Adobe PDF Services Export PDF API
  slug: open-adobe-export-pdf-api
- collection_type: open
  name: Adobe PDF Services Extract PDF API
  slug: open-adobe-extract-pdf-api
- collection_type: open
  name: Adobe PDF Services Insert Pages API
  slug: open-adobe-insert-pages-api
- collection_type: open
  name: Adobe PDF Services Jobs API
  slug: open-adobe-jobs-api
- collection_type: open
  name: Adobe PDF Services Linearize PDF API
  slug: open-adobe-linearize-pdf-api
- collection_type: open
  name: Adobe PDF Services OCR API
  slug: open-adobe-ocr-api
- collection_type: open
  name: Adobe PDF Services PDF Properties API
  slug: open-adobe-pdf-properties-api
- collection_type: open
  name: Adobe PDF Services API
  slug: open-adobe-pdf-services-api
- collection_type: open
  name: Adobe PDF Services Protect PDF API
  slug: open-adobe-protect-pdf-api
- collection_type: open
  name: Adobe PDF Services Remove Protection API
  slug: open-adobe-remove-protection-api
- collection_type: open
  name: Adobe PDF Services Reorder Pages API
  slug: open-adobe-reorder-pages-api
- collection_type: open
  name: Adobe PDF Services Replace Pages API
  slug: open-adobe-replace-pages-api
- collection_type: open
  name: Adobe PDF Services Rotate Pages API
  slug: open-adobe-rotate-pages-api
- collection_type: open
  name: Adobe PDF Services Split PDF API
  slug: open-adobe-split-pdf-api
common:
- group: other
  href: https://artifacts.apis.io/adobe/capabilities/adobe-capability-edges.yml
  title: Adobe Business Capability Map
  type: CapabilityMap
  url: capabilities/adobe-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/adobe/scopes/adobe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adobe-scopes.yml
- group: build
  href: https://artifacts.apis.io/adobe/integrations/adobe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adobe-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/adobe/rules/adobe-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adobe-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adobe/rules/adobe-rules.yml
  title: ''
  type: Spectral
  url: rules/adobe-rules.yml
- group: design
  href: https://artifacts.apis.io/adobe/rules/adobe-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adobe-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adobe/vocabulary/adobe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adobe-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/adobe/hosts/adobe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adobe-hosts.yml
- group: other
  href: https://artifacts.apis.io/adobe/vendors/adobe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adobe-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/
- group: build
  href: https://artifacts.apis.io/adobe/packages/adobe-packages.yml
  title: ''
  type: Packages
  url: packages/adobe-packages.yml
- group: build
  href: https://artifacts.apis.io/adobe/packages/adobe-packages.yml
  title: Adobe first-party client libraries (Node, Python, Java, .NET, App Builder, Express)
  type: SDKs
  url: packages/adobe-packages.yml
- group: agent
  href: https://artifacts.apis.io/adobe/well-known/adobe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adobe-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adobe/well-known/adobe-security.txt
  title: Adobe Experience League llms.txt (v1.8)
  type: SecurityTxt
  url: well-known/adobe-security.txt
- group: agent
  href: https://artifacts.apis.io/adobe/mcp/adobe-mcp.yml
  title: Adobe MCP servers (AEM, Analytics, CJA, Creative Cloud, Express)
  type: MCPServer
  url: mcp/adobe-mcp.yml
- group: build
  href: https://artifacts.apis.io/adobe/mcp/adobe-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adobe-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adobe/skills/_index.yml
  title: Adobe Skills for AI Coding Agents (160 published skills)
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adobe/conformance/adobe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adobe-conformance.yml
- group: auth
  title: Adobe compliance certifications (SOC 2, ISO 27001/27017/27018, PCI DSS, HIPAA, FedRAMP)
  type: Compliance
  url: https://www.adobe.com/trust/compliance/compliance-list.html
- group: auth
  href: https://artifacts.apis.io/adobe/security/adobe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adobe-trust-center.yml
- group: auth
  title: Adobe vulnerability disclosure policy
  type: Security
  url: https://helpx.adobe.com/security.html/security/policy.ug.html
- group: design
  href: https://artifacts.apis.io/adobe/errors/adobe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adobe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adobe/lifecycle/adobe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adobe-lifecycle.yml
- group: operate
  title: Adobe PDF Services version and support policy (12-month deprecation notice)
  type: Deprecation
  url: https://developer.adobe.com/document-services/docs/overview/pdf-services-api/policies/
- group: design
  href: https://artifacts.apis.io/adobe/conventions/adobe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adobe-conventions.yml
- group: design
  href: https://artifacts.apis.io/adobe/data-model/adobe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adobe-data-model.yml
- group: other
  href: https://artifacts.apis.io/adobe/overlays/adobe-pdf-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adobe-pdf-services-overlay.yaml
- group: design
  href: https://artifacts.apis.io/adobe/asyncapi/adobe-pdf-services-webhooks.yml
  title: Adobe PDF Services callback notifiers + Adobe I/O Events
  type: Webhooks
  url: asyncapi/adobe-pdf-services-webhooks.yml
- group: start
  href: https://artifacts.apis.io/adobe/sandbox/adobe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/adobe-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/adobe/changelog/adobe-changelog.yml
  title: Adobe PDF Services release notes
  type: ChangeLog
  url: changelog/adobe-changelog.yml
- group: build
  href: https://artifacts.apis.io/adobe/cli/adobe-cli.yml
  title: Adobe I/O Extensible CLI (aio) and AEM CLI
  type: CLI
  url: cli/adobe-cli.yml
- group: design
  href: https://artifacts.apis.io/adobe/components/adobe-components.yml
  title: PDF Embed, React Spectrum, Spectrum Web Components, Express Add-on SDK
  type: Components
  url: components/adobe-components.yml
- group: commercial
  href: https://artifacts.apis.io/adobe/plans/adobe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adobe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adobe/rate-limits/adobe-rate-limits.yml
  title: Adobe PDF Services published rate limits and usage limits
  type: RateLimits
  url: rate-limits/adobe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adobe/finops/adobe-finops.yml
  title: ''
  type: FinOps
  url: finops/adobe-finops.yml
- group: docs
  href: https://artifacts.apis.io/adobe/openapi/_original/adobe-pdf-services-api-openapi-official.json
  title: Adobe PDF Services API (official, 49 operations)
  type: OpenAPI
  url: openapi/_original/adobe-pdf-services-api-openapi-official.json
- group: docs
  href: https://artifacts.apis.io/adobe/openapi/_original/adobe-substance-3d-api-openapi.yml
  title: Adobe Substance 3D API - Firefly Services (official)
  type: OpenAPI
  url: openapi/_original/adobe-substance-3d-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/adobe/openapi/_original/adobe-cc-libraries-api-openapi.json
  title: Adobe Creative Cloud Libraries API (official, Swagger 2.0)
  type: OpenAPI
  url: openapi/_original/adobe-cc-libraries-api-openapi.json
- group: agent
  href: https://artifacts.apis.io/adobe/agentic-access/adobe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adobe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adobe/security/adobe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adobe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adobe/security/adobe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adobe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adobe/authentication/adobe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adobe-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/adobe
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-auto-tag-pdf-workflow.yml
  title: Adobe Auto-tag a PDF For Accessibility
  type: Arazzo
  url: arazzo/adobe-auto-tag-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-combine-pdfs-workflow.yml
  title: Adobe Combine Two PDFs Into One
  type: Arazzo
  url: arazzo/adobe-combine-pdfs-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-compress-pdf-workflow.yml
  title: Adobe Compress a PDF
  type: Arazzo
  url: arazzo/adobe-compress-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-create-pdf-workflow.yml
  title: Adobe Create PDF From Source File
  type: Arazzo
  url: arazzo/adobe-create-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-delete-pages-workflow.yml
  title: Adobe Delete Pages From a PDF
  type: Arazzo
  url: arazzo/adobe-delete-pages-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-download-and-cleanup-asset-workflow.yml
  title: Adobe Download Then Clean Up an Asset
  type: Arazzo
  url: arazzo/adobe-download-and-cleanup-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-export-pdf-workflow.yml
  title: Adobe Export PDF To Another Format
  type: Arazzo
  url: arazzo/adobe-export-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-extract-pdf-workflow.yml
  title: Adobe Extract Content From a PDF
  type: Arazzo
  url: arazzo/adobe-extract-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-generate-document-workflow.yml
  title: Adobe Generate a Document From a Template
  type: Arazzo
  url: arazzo/adobe-generate-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-inspect-pdf-properties-workflow.yml
  title: Adobe Inspect PDF Properties
  type: Arazzo
  url: arazzo/adobe-inspect-pdf-properties-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-ocr-pdf-workflow.yml
  title: Adobe OCR a Scanned PDF
  type: Arazzo
  url: arazzo/adobe-ocr-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-protect-pdf-workflow.yml
  title: Adobe Protect a PDF With a Password
  type: Arazzo
  url: arazzo/adobe-protect-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-remove-protection-workflow.yml
  title: Adobe Remove Protection From a PDF
  type: Arazzo
  url: arazzo/adobe-remove-protection-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-rotate-pages-workflow.yml
  title: Adobe Rotate Pages In a PDF
  type: Arazzo
  url: arazzo/adobe-rotate-pages-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe/arazzo/adobe-split-pdf-workflow.yml
  title: Adobe Split a PDF
  type: Arazzo
  url: arazzo/adobe-split-pdf-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adobe
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.adobe.com/
- group: docs
  title: Adobe Developer API catalog
  type: Documentation
  url: https://developer.adobe.com/apis/
- group: docs
  title: Adobe PDF Services API reference
  type: APIReference
  url: https://developer.adobe.com/document-services/docs/apis/
- group: commercial
  title: Adobe Document Services API pricing
  type: Pricing
  url: https://developer.adobe.com/document-services/pricing/main/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/adobe
- group: start
  title: ''
  type: Console
  url: https://developer.adobe.com/console/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.adobe.com/developer-console/docs/guides/authentication/
- group: operate
  title: ''
  type: Support
  url: https://developer.adobe.com/developer-support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adobe.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.adobe.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adobe.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adobe.com/privacy/policy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.adobe.com/developer-console/docs/guides/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdobeDocs/
- group: build
  title: ''
  type: SDKs
  url: https://developer.adobe.com/apis
- group: start
  title: ''
  type: Signup
  url: https://developer.adobe.com/console/
- group: start
  title: ''
  type: Login
  url: https://developer.adobe.com/console/
- group: docs
  href: https://artifacts.apis.io/adobe/openapi/_original/adobe-pdf-services-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/adobe-pdf-services-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/adobe/json-schema/adobe-pdf-services-asset-upload-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/adobe-pdf-services-asset-upload-request-schema.json
- group: design
  href: https://artifacts.apis.io/adobe/json-ld/adobe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-context.jsonld
- group: design
  href: https://artifacts.apis.io/adobe/rules/adobe-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/adobe-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adobe/vocabulary/adobe-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/adobe-vocabulary.yaml
- group: agent
  title: Adobe Express Developer MCP Server (local stdio)
  type: MCPServer
  url: https://developer.adobe.com/express/add-ons/docs/guides/getting-started/local-development/mcp-server
- group: operate
  title: Adobe PDF Services licensing and usage limits
  type: RateLimits
  url: https://developer.adobe.com/document-services/docs/overview/limits/
- group: operate
  title: Adobe Firefly API changelog
  type: ChangeLog
  url: https://developer.adobe.com/firefly-services/docs/firefly-api/getting-started/changelog/
- group: operate
  href: https://artifacts.apis.io/adobe/deprecation/adobe-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/adobe-deprecation-policy.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adobe
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/photoshop/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/firefly-services/docs/photoshop/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/photoshop/uxp/2022/
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/developer-console/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.adobe.com/firefly-services/docs/photoshop/api/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/firefly-services/docs/guides/sdks/
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/products/photoshop.html
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/creative-cloud/
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/creativecloud.html
- group: company
  title: ''
  type: Blog
  url: https://medium.com/adobetech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Adobe-CEP
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/adobe-status/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adobe/commerce-upgrade-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adobe/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adobe/ai-repo-harness-guide
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adobe/adobe-commerce-partnerships-ai-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adobe/adobe-retail-partnerships-ai-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adobe/aio-cli-plugin-ffcpe
created: '2024-01-01'
description: Adobe provides APIs and developer resources for its creative, document, and experience cloud platforms. Developers can integrate with PDF services, Creative Cloud, generative AI (Firefly), analytics, e-commerce, e-signatures, and many other Adobe products and services.
examples:
- key_count: 6
  name: Adobe Autotagpdf Example
  slug: adobe-autotagpdf-example
- key_count: 6
  name: Adobe Combinepdf Example
  slug: adobe-combinepdf-example
- key_count: 6
  name: Adobe Compresspdf Example
  slug: adobe-compresspdf-example
- key_count: 6
  name: Adobe Createpdf Example
  slug: adobe-createpdf-example
- key_count: 6
  name: Adobe Deletepages Example
  slug: adobe-deletepages-example
- key_count: 6
  name: Adobe Exportpdf Example
  slug: adobe-exportpdf-example
- key_count: 6
  name: Adobe Extractpdf Example
  slug: adobe-extractpdf-example
- key_count: 6
  name: Adobe Generatedocument Example
  slug: adobe-generatedocument-example
- key_count: 6
  name: Adobe Getasset Example
  slug: adobe-getasset-example
- key_count: 6
  name: Adobe Getjobstatus Example
  slug: adobe-getjobstatus-example
- key_count: 6
  name: Adobe Getpdfproperties Example
  slug: adobe-getpdfproperties-example
- key_count: 6
  name: Adobe Insertpages Example
  slug: adobe-insertpages-example
- key_count: 6
  name: Adobe Linearizepdf Example
  slug: adobe-linearizepdf-example
- key_count: 6
  name: Adobe Ocrpdf Example
  slug: adobe-ocrpdf-example
- key_count: 2
  name: Adobe Pdf Services Asset Download Response Example
  slug: adobe-pdf-services-asset-download-response-example
- key_count: 1
  name: Adobe Pdf Services Asset Reference Example
  slug: adobe-pdf-services-asset-reference-example
- key_count: 1
  name: Adobe Pdf Services Asset Upload Request Example
  slug: adobe-pdf-services-asset-upload-request-example
- key_count: 2
  name: Adobe Pdf Services Asset Upload Response Example
  slug: adobe-pdf-services-asset-upload-response-example
- key_count: 3
  name: Adobe Pdf Services Auto Tag Request Example
  slug: adobe-pdf-services-auto-tag-request-example
- key_count: 1
  name: Adobe Pdf Services Combine Pdf Request Example
  slug: adobe-pdf-services-combine-pdf-request-example
- key_count: 2
  name: Adobe Pdf Services Compress Pdf Request Example
  slug: adobe-pdf-services-compress-pdf-request-example
- key_count: 6
  name: Adobe Pdf Services Create Pdf Request Example
  slug: adobe-pdf-services-create-pdf-request-example
- key_count: 2
  name: Adobe Pdf Services Delete Pages Request Example
  slug: adobe-pdf-services-delete-pages-request-example
- key_count: 4
  name: Adobe Pdf Services Document Generation Request Example
  slug: adobe-pdf-services-document-generation-request-example
- key_count: 1
  name: Adobe Pdf Services Error Response Example
  slug: adobe-pdf-services-error-response-example
- key_count: 3
  name: Adobe Pdf Services Export Pdf Request Example
  slug: adobe-pdf-services-export-pdf-request-example
- key_count: 6
  name: Adobe Pdf Services Extract Pdf Request Example
  slug: adobe-pdf-services-extract-pdf-request-example
- key_count: 2
  name: Adobe Pdf Services Insert Pages Request Example
  slug: adobe-pdf-services-insert-pages-request-example
- key_count: 3
  name: Adobe Pdf Services Job Status Response Example
  slug: adobe-pdf-services-job-status-response-example
- key_count: 1
  name: Adobe Pdf Services Linearize Pdf Request Example
  slug: adobe-pdf-services-linearize-pdf-request-example
- key_count: 3
  name: Adobe Pdf Services Ocr Request Example
  slug: adobe-pdf-services-ocr-request-example
- key_count: 2
  name: Adobe Pdf Services Page Range Example
  slug: adobe-pdf-services-page-range-example
- key_count: 2
  name: Adobe Pdf Services Pdf Properties Request Example
  slug: adobe-pdf-services-pdf-properties-request-example
- key_count: 4
  name: Adobe Pdf Services Protect Pdf Request Example
  slug: adobe-pdf-services-protect-pdf-request-example
- key_count: 2
  name: Adobe Pdf Services Remove Protection Request Example
  slug: adobe-pdf-services-remove-protection-request-example
- key_count: 2
  name: Adobe Pdf Services Reorder Pages Request Example
  slug: adobe-pdf-services-reorder-pages-request-example
- key_count: 2
  name: Adobe Pdf Services Replace Pages Request Example
  slug: adobe-pdf-services-replace-pages-request-example
- key_count: 2
  name: Adobe Pdf Services Rotate Pages Request Example
  slug: adobe-pdf-services-rotate-pages-request-example
- key_count: 2
  name: Adobe Pdf Services Split Pdf Request Example
  slug: adobe-pdf-services-split-pdf-request-example
- key_count: 6
  name: Adobe Protectpdf Example
  slug: adobe-protectpdf-example
- key_count: 6
  name: Adobe Removeprotection Example
  slug: adobe-removeprotection-example
- key_count: 6
  name: Adobe Reorderpages Example
  slug: adobe-reorderpages-example
- key_count: 6
  name: Adobe Replacepages Example
  slug: adobe-replacepages-example
- key_count: 6
  name: Adobe Rotatepages Example
  slug: adobe-rotatepages-example
- key_count: 6
  name: Adobe Splitpdf Example
  slug: adobe-splitpdf-example
- key_count: 6
  name: Adobe Uploadasset Example
  slug: adobe-uploadasset-example
features:
- PDF creation, conversion, and manipulation via REST API
- AI-powered PDF content extraction into structured JSON
- Generative AI image creation and editing with Firefly
- E-signature workflows with Acrobat Sign
- Digital analytics and marketing insights
- Customer data platform with Experience Platform
- Content management with Experience Manager
- Marketing automation with Marketo Engage
- E-commerce platform with Adobe Commerce
- Work management and project tracking with Workfront
- Event-driven integrations with I/O Events
- Stock asset search and licensing
finops:
- has_sources: true
  method: derived
  name: Adobe Finops
  primary_unit: ''
  service_category: ''
  slug: adobe-finops
  template: true
image: /assets/icons/adobe.png
integrations:
- Microsoft 365 and Teams integration
- Salesforce CRM integration
- Adobe Creative Cloud libraries
- Workfront and Jira project management
- SAP and Oracle ERP systems
- Shopify and Magento marketplaces
- Google Analytics and Tag Manager
- Slack and Microsoft Teams notifications
json_schemas:
- name: ABActivity
  property_count: 24
  slug: adobe-abactivity
- name: ABTActivity
  property_count: 23
  slug: adobe-abtactivity
- name: External
  property_count: 4
  slug: adobe-accessibility-checker-external
- name: Internal
  property_count: 4
  slug: adobe-accessibility-checker-internal
- name: AccessibilityCheckerJobStatus
  property_count: 0
  slug: adobe-accessibility-checker-job-status
- name: AcquisitionRun
  property_count: 11
  slug: adobe-acquisition-run
- name: ActionsRequest
  property_count: 3
  slug: adobe-actions-request
- name: External
  property_count: 4
  slug: adobe-add-watermark-external
- name: Internal
  property_count: 5
  slug: adobe-add-watermark-internal
- name: AddWatermarkJobStatus
  property_count: 0
  slug: adobe-add-watermark-job-status
- name: AgreementCreationInfo
  property_count: 44
  slug: adobe-agreement-creation-info
- name: AgreementInfo
  property_count: 44
  slug: adobe-agreement-info
- name: albumPayload
  property_count: 6
  slug: adobe-album-payload
- name: AnalyticsDateRange
  property_count: 11
  slug: adobe-analytics-date-range
- name: AnalyticsProject
  property_count: 15
  slug: adobe-analytics-project
- name: ApplyAutoToneRequest
  property_count: 2
  slug: adobe-apply-auto-tone-request
- name: ApplyEditsRequest
  property_count: 3
  slug: adobe-apply-edits-request
- name: ApplyPresetFromXmpContentRequest
  property_count: 3
  slug: adobe-apply-preset-from-xmp-content-request
- name: ApplyPresetRequest
  property_count: 2
  slug: adobe-apply-preset-request
- name: ArchiveStatus
  property_count: 6
  slug: adobe-archive-status
- name: AssetDownloadResponse
  property_count: 2
  slug: adobe-assetdownloadresponse
- name: AssetReference
  property_count: 1
  slug: adobe-assetreference
- name: AssetUploadRequest
  property_count: 1
  slug: adobe-assetuploadrequest
- name: AssetUploadResponse
  property_count: 2
  slug: adobe-assetuploadresponse
- name: Audience
  property_count: 12
  slug: adobe-audience
- name: AutoAllocateActivity
  property_count: 25
  slug: adobe-auto-allocate-activity
- name: AutoCropRequest
  property_count: 6
  slug: adobe-auto-crop-request
- name: AutoStraightenImageRequest
  property_count: 3
  slug: adobe-auto-straighten-image-request
- name: External
  property_count: 4
  slug: adobe-auto-tag-pdfexternal
- name: Internal
  property_count: 4
  slug: adobe-auto-tag-pdfinternal
- name: AutoTagPDFJobStatus
  property_count: 0
  slug: adobe-auto-tag-pdfjob-status
- name: AutoTargetActivity
  property_count: 23
  slug: adobe-auto-target-activity
- name: AutoTagRequest
  property_count: 3
  slug: adobe-autotagrequest
- name: batchPatchRequest
  property_count: 14
  slug: adobe-batch-patch-request
- name: batchRequest
  property_count: 14
  slug: adobe-batch-request
- name: batchResponse
  property_count: 22
  slug: adobe-batch-response
- name: BlockedFeaturesDTO
  property_count: 2
  slug: adobe-blocked-features-dto
- name: BlockedFeatures
  property_count: 2
  slug: adobe-blocked-features
- name: BookmarksPayload
  property_count: 1
  slug: adobe-bookmarks-payload
- name: calculatedMetricsSaveRequestData
  property_count: 12
  slug: adobe-calculated-metrics-save-request-data
- name: Callback
  property_count: 9
  slug: adobe-callback
- name: classificationsCreateExportRequestData
  property_count: 13
  slug: adobe-classifications-create-export-request-data
- name: ClientFeaturesDTO
  property_count: 1
  slug: adobe-client-features-dto
- name: ClientSelfServiceSettings
  property_count: 15
  slug: adobe-client-self-service-settings
- name: CollectionJobStatus
  property_count: 6
  slug: adobe-collection-job-status
- name: CombinePDFRequest
  property_count: 1
  slug: adobe-combinepdfrequest
- name: CompressPDFRequest
  property_count: 2
  slug: adobe-compresspdfrequest
- name: Connection
  property_count: 22
  slug: adobe-connection
- name: ContentFragmentListResult
  property_count: 2
  slug: adobe-content-fragment-list-result
- name: ContentFragmentModelListResult
  property_count: 2
  slug: adobe-content-fragment-model-list-result
- name: ContentFragmentModel
  property_count: 17
  slug: adobe-content-fragment-model
- name: ContentFragmentPublishRequest
  property_count: 8
  slug: adobe-content-fragment-publish-request
- name: ContentFragmentReferences
  property_count: 3
  slug: adobe-content-fragment-references
- name: ContentFragment
  property_count: 20
  slug: adobe-content-fragment
- name: ContentFragmentTreeResult
  property_count: 2
  slug: adobe-content-fragment-tree-result
- name: ContentFragmentVariation
  property_count: 11
  slug: adobe-content-fragment-variation
- name: ContentSourceSearchRequest
  property_count: 5
  slug: adobe-content-source-search-request
- name: ContentSourceSearchResponse
  property_count: 4
  slug: adobe-content-source-search-response
- name: CreateAcquisitionContentSourceRequest
  property_count: 3
  slug: adobe-create-acquisition-content-source-request
- name: CreateArchiveRequest
  property_count: 4
  slug: adobe-create-archive-request
- name: CreateArtboardRequest
  property_count: 3
  slug: adobe-create-artboard-request
- name: CreateCompositeRequest
  property_count: 4
  slug: adobe-create-composite-request
- name: CreateFoldersCommandResult
  property_count: 6
  slug: adobe-create-folders-command-result
- name: CreateRenditionRequest
  property_count: 3
  slug: adobe-create-rendition-request
- name: CreateVariationRequest
  property_count: 3
  slug: adobe-create-variation-request
- name: CreateVariationStatusResponse
  property_count: 5
  slug: adobe-create-variation-status-response
- name: CreatePDFRequest
  property_count: 6
  slug: adobe-createpdfrequest
- name: CriteriaCart
  property_count: 16
  slug: adobe-criteria-cart
- name: CriteriaCategory
  property_count: 20
  slug: adobe-criteria-category
- name: CriteriaCustom
  property_count: 16
  slug: adobe-criteria-custom
- name: CriteriaItem
  property_count: 19
  slug: adobe-criteria-item
- name: CriteriaPopularity
  property_count: 20
  slug: adobe-criteria-popularity
- name: CriteriaProfileAttribute
  property_count: 19
  slug: adobe-criteria-profile-attribute
- name: CustomScriptDetails
  property_count: 8
  slug: adobe-custom-script-details
- name: dataSetRequest
  property_count: 10
  slug: adobe-data-set-request
- name: dataSetResponse
  property_count: 23
  slug: adobe-data-set-response
- name: datasetPatchRequestV2
  property_count: 4
  slug: adobe-dataset-patch-request-v2
- name: DbLibraryBookmarks
  property_count: 2
  slug: adobe-db-library-bookmarks
- name: DbLibraryElementData
  property_count: 18
  slug: adobe-db-library-element-data
- name: DbLibraryInfo
  property_count: 31
  slug: adobe-db-library-info
- name: DeleteFoldersByPathRequest
  property_count: 3
  slug: adobe-delete-folders-by-path-request
- name: DeleteFoldersCommandResult
  property_count: 6
  slug: adobe-delete-folders-command-result
- name: DeleteProgramMembersRequest
  property_count: 1
  slug: adobe-delete-program-members-request
- name: DeletePagesRequest
  property_count: 2
  slug: adobe-deletepagesrequest
- name: DocumentInfoRequest
  property_count: 2
  slug: adobe-document-info-request
- name: DocumentGenerationRequest
  property_count: 4
  slug: adobe-documentgenerationrequest
- name: External
  property_count: 4
  slug: adobe-electronic-seal-external
- name: Internal
  property_count: 4
  slug: adobe-electronic-seal-internal
- name: ElectronicSealPDFJobStatus
  property_count: 0
  slug: adobe-electronic-seal-pdfjob-status
- name: ElementListPayload
  property_count: 3
  slug: adobe-element-list-payload
- name: ErrorResponse
  property_count: 1
  slug: adobe-errorresponse
- name: Images expand payload
  property_count: 7
  slug: adobe-expand-image-request-v3
- name: ExportRenditionRequest
  property_count: 3
  slug: adobe-export-rendition-request
- name: ExportPDFRequest
  property_count: 3
  slug: adobe-exportpdfrequest
- name: ExtractPDFRequest
  property_count: 6
  slug: adobe-extractpdfrequest
- name: FetchedAgreementInfo
  property_count: 44
  slug: adobe-fetched-agreement-info
- name: FetchedMegaSignInfo
  property_count: 26
  slug: adobe-fetched-mega-sign-info
- name: Fill images payload
  property_count: 8
  slug: adobe-fill-image-request-v3
- name: FindAndReplace
  property_count: 8
  slug: adobe-find-and-replace
- name: FolderJobStatus
  property_count: 3
  slug: adobe-folder-job-status
- name: FolderListing
  property_count: 3
  slug: adobe-folder-listing
- name: Generating images from prompt
  property_count: 12
  slug: adobe-generate-images-request-v3
- name: GenerateManifestRequest
  property_count: 8
  slug: adobe-generate-manifest-request
- name: Generate object composite from prompt request
  property_count: 9
  slug: adobe-generate-object-composite-request-v3
- name: Generating similar images from a reference image
  property_count: 4
  slug: adobe-generate-similar-images-request-v3
- name: GenerateVariationRequest
  property_count: 2
  slug: adobe-generate-variation-request
- name: GenerateVariationResponse
  property_count: 3
  slug: adobe-generate-variation-response
- name: External
  property_count: 3
  slug: adobe-get-form-data-external
- name: Internal
  property_count: 2
  slug: adobe-get-form-data-internal
- name: GetFormDataJobStatus
  property_count: 0
  slug: adobe-get-form-data-job-status
- name: External
  property_count: 4
  slug: adobe-html-to-pdf-external
- name: Internal
  property_count: 9
  slug: adobe-html-to-pdf-internal
- name: HtmlToPdfJobStatus
  property_count: 0
  slug: adobe-html-to-pdf-job-status
- name: ImageGenerateRequestV3
  property_count: 8
  slug: adobe-image-generate-request-v3
- name: ImportFromUrlRequest
  property_count: 4
  slug: adobe-import-from-url-request
- name: ImportJobAcceptedStatus
  property_count: 6
  slug: adobe-import-job-accepted-status
- name: ImportJobResult
  property_count: 2
  slug: adobe-import-job-result
- name: InsertPagesRequest
  property_count: 2
  slug: adobe-insertpagesrequest
- name: iso8601DateTime
  property_count: 0
  slug: adobe-iso8601-date-time
- name: JobResult
  property_count: 0
  slug: adobe-job-result
- name: JobStatusFailed
  property_count: 4
  slug: adobe-job-status-failed
- name: JobStatusResponse
  property_count: 3
  slug: adobe-jobstatusresponse
- name: JsonSchema
  property_count: 0
  slug: adobe-json-schema
- name: LibrariesInfo
  property_count: 4
  slug: adobe-libraries-info
- name: LibraryElementsInfo
  property_count: 4
  slug: adobe-library-elements-info
- name: LinearizePDFRequest
  property_count: 1
  slug: adobe-linearizepdfrequest
- name: ListOperationRequest
  property_count: 2
  slug: adobe-list-operation-request
- name: Lightroom Job Status Response
  property_count: 5
  slug: adobe-lr-job-api-response
- name: MaskBodyPartsRequest
  property_count: 3
  slug: adobe-mask-body-parts-request
- name: MegaSignInfo
  property_count: 26
  slug: adobe-mega-sign-info
- name: MergeDataRequest
  property_count: 3
  slug: adobe-merge-data-request
- name: MergeDataRequestV4
  property_count: 3
  slug: adobe-merge-data-request-v4
- name: MetadataJSONPatch
  property_count: 0
  slug: adobe-metadata-jsonpatch
- name: Metadata
  property_count: 3
  slug: adobe-metadata
- name: OCRRequest
  property_count: 3
  slug: adobe-ocrrequest
- name: PageConnection
  property_count: 11
  slug: adobe-page-connection
- name: PageImsUser
  property_count: 11
  slug: adobe-page-ims-user
- name: External
  property_count: 4
  slug: adobe-page-manipulation-external
- name: Internal
  property_count: 3
  slug: adobe-page-manipulation-internal
- name: PageManipulationJobStatus
  property_count: 0
  slug: adobe-page-manipulation-job-status
- name: PageRange
  property_count: 2
  slug: adobe-pagerange
- name: ParentReferencesList
  property_count: 2
  slug: adobe-parent-references-list
- name: partialSuccessEvent
  property_count: 6
  slug: adobe-partial-success-event
- name: PatchAcquisitionContentSourceRequest
  property_count: 2
  slug: adobe-patch-acquisition-content-source-request
- name: Adobe PDF Services Job
  property_count: 3
  slug: adobe-pdf-job
- name: AssetDownloadResponse
  property_count: 2
  slug: adobe-pdf-services-asset-download-response
- name: AssetReference
  property_count: 1
  slug: adobe-pdf-services-asset-reference
- name: AssetUploadRequest
  property_count: 1
  slug: adobe-pdf-services-asset-upload-request
- name: AssetUploadResponse
  property_count: 2
  slug: adobe-pdf-services-asset-upload-response
- name: AutoTagRequest
  property_count: 3
  slug: adobe-pdf-services-auto-tag-request
- name: CombinePDFRequest
  property_count: 1
  slug: adobe-pdf-services-combine-pdf-request
- name: CompressPDFRequest
  property_count: 2
  slug: adobe-pdf-services-compress-pdf-request
- name: CreatePDFRequest
  property_count: 6
  slug: adobe-pdf-services-create-pdf-request
- name: DeletePagesRequest
  property_count: 2
  slug: adobe-pdf-services-delete-pages-request
- name: DocumentGenerationRequest
  property_count: 4
  slug: adobe-pdf-services-document-generation-request
- name: ErrorResponse
  property_count: 1
  slug: adobe-pdf-services-error-response
- name: ExportPDFRequest
  property_count: 3
  slug: adobe-pdf-services-export-pdf-request
- name: ExtractPDFRequest
  property_count: 6
  slug: adobe-pdf-services-extract-pdf-request
- name: InsertPagesRequest
  property_count: 2
  slug: adobe-pdf-services-insert-pages-request
- name: JobStatusResponse
  property_count: 3
  slug: adobe-pdf-services-job-status-response
- name: LinearizePDFRequest
  property_count: 1
  slug: adobe-pdf-services-linearize-pdf-request
- name: OCRRequest
  property_count: 3
  slug: adobe-pdf-services-ocr-request
- name: PageRange
  property_count: 2
  slug: adobe-pdf-services-page-range
- name: PDFPropertiesRequest
  property_count: 2
  slug: adobe-pdf-services-pdf-properties-request
- name: ProtectPDFRequest
  property_count: 4
  slug: adobe-pdf-services-protect-pdf-request
- name: RemoveProtectionRequest
  property_count: 2
  slug: adobe-pdf-services-remove-protection-request
- name: ReorderPagesRequest
  property_count: 2
  slug: adobe-pdf-services-reorder-pages-request
- name: ReplacePagesRequest
  property_count: 2
  slug: adobe-pdf-services-replace-pages-request
- name: RotatePagesRequest
  property_count: 2
  slug: adobe-pdf-services-rotate-pages-request
- name: SplitPDFRequest
  property_count: 2
  slug: adobe-pdf-services-split-pdf-request
- name: PDFPropertiesRequest
  property_count: 2
  slug: adobe-pdfpropertiesrequest
- name: External
  property_count: 4
  slug: adobe-pdfto-image-external
- name: Internal
  property_count: 4
  slug: adobe-pdfto-image-internal
- name: External
  property_count: 4
  slug: adobe-pdfto-markdown-external
- name: Internal
  property_count: 3
  slug: adobe-pdfto-markdown-internal
- name: PDFToMarkdownJobStatus
  property_count: 0
  slug: adobe-pdfto-markdown-job-status
- name: PDFTOImageJobStatus
  property_count: 0
  slug: adobe-pdftoimage-job-status
- name: PostLibraryElementsPayload
  property_count: 9
  slug: adobe-post-library-elements-payload
- name: ProtectPDFRequest
  property_count: 4
  slug: adobe-protectpdfrequest
- name: RefineMaskRequest
  property_count: 3
  slug: adobe-refine-mask-request
- name: RemoveBackgroundV2Request
  property_count: 6
  slug: adobe-remove-background-v2-request
- name: RemoveProtectionRequest
  property_count: 2
  slug: adobe-removeprotectionrequest
- name: ReorderPagesRequest
  property_count: 2
  slug: adobe-reorderpagesrequest
- name: ReplacePagesRequest
  property_count: 2
  slug: adobe-replacepagesrequest
- name: reportSuiteCreateRequestData
  property_count: 10
  slug: adobe-report-suite-create-request-data
- name: reportSuiteSaveMarketingChannelCostRequestData
  property_count: 11
  slug: adobe-report-suite-save-marketing-channel-cost-request-data
- name: reportSuiteSaveVideoSettingsRequestData
  property_count: 11
  slug: adobe-report-suite-save-video-settings-request-data
- name: rest_base.FileFrameIO
  property_count: 3
  slug: adobe-rest-base-file-frame-io
- name: rest_base.FileNextFrameIO
  property_count: 4
  slug: adobe-rest-base-file-next-frame-io
- name: rest_base.FileURL
  property_count: 2
  slug: adobe-rest-base-file-url
- name: rest_base.Space
  property_count: 6
  slug: adobe-rest-base-space
- name: restv1.ComposeSceneRequest
  property_count: 18
  slug: adobe-restv1-compose-scene-request
- name: restv1beta.ComposeSceneResponse
  property_count: 7
  slug: adobe-restv1beta-compose-scene-response
- name: restv1beta.CreateSceneRequest
  property_count: 5
  slug: adobe-restv1beta-create-scene-request
- name: restv1beta.CreateSceneResponse
  property_count: 7
  slug: adobe-restv1beta-create-scene-response
- name: restv1beta.ModelConvertRequest
  property_count: 4
  slug: adobe-restv1beta-model-convert-request
- name: restv1beta.ModelConvertResponse
  property_count: 7
  slug: adobe-restv1beta-model-convert-response
- name: restv1beta.RenderModelRequest
  property_count: 9
  slug: adobe-restv1beta-render-model-request
- name: restv1beta.RenderSceneRequest
  property_count: 9
  slug: adobe-restv1beta-render-scene-request
- name: RotatePagesRequest
  property_count: 2
  slug: adobe-rotatepagesrequest
- name: SearchOperationResponse
  property_count: 4
  slug: adobe-search-operation-response
- name: segmentsSaveRequestData
  property_count: 9
  slug: adobe-segments-save-request-data
- name: External
  property_count: 4
  slug: adobe-set-form-data-external
- name: Internal
  property_count: 3
  slug: adobe-set-form-data-internal
- name: SetFormDataJobStatus
  property_count: 0
  slug: adobe-set-form-data-job-status
- name: SplitPDFRequest
  property_count: 2
  slug: adobe-splitpdfrequest
- name: SubmitResult
  property_count: 4
  slug: adobe-submit-result
- name: SuccessAssetIdsQueryParam
  property_count: 4
  slug: adobe-success-asset-ids-query-param
- name: Success
  property_count: 2
  slug: adobe-success
- name: SuccessVideoAsset
  property_count: 10
  slug: adobe-success-video-asset
- name: SyncCompaniesRequest
  property_count: 3
  slug: adobe-sync-companies-request
- name: SyncCustomObjectsRequest
  property_count: 3
  slug: adobe-sync-custom-objects-request
- name: SyncPersonsRequest
  property_count: 4
  slug: adobe-sync-persons-request
- name: SyncProgramMembersRequest
  property_count: 1
  slug: adobe-sync-program-members-request
- name: TaggedDocumentDetailsResponse
  property_count: 4
  slug: adobe-tagged-document-details-response
- name: TokenRequest
  property_count: 3
  slug: adobe-token-request
- name: TokenResponse
  property_count: 3
  slug: adobe-token-response
- name: Token
  property_count: 2
  slug: adobe-token
- name: TransferResults
  property_count: 2
  slug: adobe-transfer-results
- name: UpdateAcquisitionContentSourceRequest
  property_count: 2
  slug: adobe-update-acquisition-content-source-request
- name: USSSearchPayload
  property_count: 20
  slug: adobe-usssearch-payload
- name: utcDateTime
  property_count: 0
  slug: adobe-utc-date-time
- name: WebhookInfo
  property_count: 15
  slug: adobe-webhook-info
json_structures:
- name: Adobe Pdf Services Asset Download Response Structure
  property_count: 2
  slug: adobe-pdf-services-asset-download-response-structure
- name: Adobe Pdf Services Asset Reference Structure
  property_count: 1
  slug: adobe-pdf-services-asset-reference-structure
- name: Adobe Pdf Services Asset Upload Request Structure
  property_count: 1
  slug: adobe-pdf-services-asset-upload-request-structure
- name: Adobe Pdf Services Asset Upload Response Structure
  property_count: 2
  slug: adobe-pdf-services-asset-upload-response-structure
- name: Adobe Pdf Services Auto Tag Request Structure
  property_count: 3
  slug: adobe-pdf-services-auto-tag-request-structure
- name: Adobe Pdf Services Combine Pdf Request Structure
  property_count: 1
  slug: adobe-pdf-services-combine-pdf-request-structure
- name: Adobe Pdf Services Compress Pdf Request Structure
  property_count: 2
  slug: adobe-pdf-services-compress-pdf-request-structure
- name: Adobe Pdf Services Create Pdf Request Structure
  property_count: 6
  slug: adobe-pdf-services-create-pdf-request-structure
- name: Adobe Pdf Services Delete Pages Request Structure
  property_count: 2
  slug: adobe-pdf-services-delete-pages-request-structure
- name: Adobe Pdf Services Document Generation Request Structure
  property_count: 4
  slug: adobe-pdf-services-document-generation-request-structure
- name: Adobe Pdf Services Error Response Structure
  property_count: 1
  slug: adobe-pdf-services-error-response-structure
- name: Adobe Pdf Services Export Pdf Request Structure
  property_count: 3
  slug: adobe-pdf-services-export-pdf-request-structure
- name: Adobe Pdf Services Extract Pdf Request Structure
  property_count: 6
  slug: adobe-pdf-services-extract-pdf-request-structure
- name: Adobe Pdf Services Insert Pages Request Structure
  property_count: 2
  slug: adobe-pdf-services-insert-pages-request-structure
- name: Adobe Pdf Services Job Status Response Structure
  property_count: 3
  slug: adobe-pdf-services-job-status-response-structure
- name: Adobe Pdf Services Linearize Pdf Request Structure
  property_count: 1
  slug: adobe-pdf-services-linearize-pdf-request-structure
- name: Adobe Pdf Services Ocr Request Structure
  property_count: 3
  slug: adobe-pdf-services-ocr-request-structure
- name: Adobe Pdf Services Page Range Structure
  property_count: 2
  slug: adobe-pdf-services-page-range-structure
- name: Adobe Pdf Services Pdf Properties Request Structure
  property_count: 2
  slug: adobe-pdf-services-pdf-properties-request-structure
- name: Adobe Pdf Services Protect Pdf Request Structure
  property_count: 4
  slug: adobe-pdf-services-protect-pdf-request-structure
- name: Adobe Pdf Services Remove Protection Request Structure
  property_count: 2
  slug: adobe-pdf-services-remove-protection-request-structure
- name: Adobe Pdf Services Reorder Pages Request Structure
  property_count: 2
  slug: adobe-pdf-services-reorder-pages-request-structure
- name: Adobe Pdf Services Replace Pages Request Structure
  property_count: 2
  slug: adobe-pdf-services-replace-pages-request-structure
- name: Adobe Pdf Services Rotate Pages Request Structure
  property_count: 2
  slug: adobe-pdf-services-rotate-pages-request-structure
- name: Adobe Pdf Services Split Pdf Request Structure
  property_count: 2
  slug: adobe-pdf-services-split-pdf-request-structure
- name: Adobe Structure
  property_count: 0
  slug: adobe-structure
jsonld:
- class_count: 45
  name: Adobe Context
  property_count: 51
  slug: adobe-context
- class_count: 0
  name: Adobe Pdf Services Context
  property_count: 0
  slug: adobe-pdf-services-context
layout: provider
mcp_servers:
- description: Adobe ships BOTH halves of an MCP surface. Six hosted remote HTTP endpoints across AEM Cloud, Adobe Analytics, Customer Journey Analytics and Creative Cloud answer JSON-RPC today (all auth-gated behin
  name: Adobe MCP servers (AEM, Analytics, CJA, Creative Cloud, Express)
  slug: adobe-mcp-servers-aem-analytics-cja-creative-cloud-express
- description: ''
  name: Adobe Express Developer MCP Server (local stdio)
  slug: adobe-express-developer-mcp-server-local-stdio
modified: '2026-11-11'
name: Adobe
nav: Providers
network: true
overview: 'Adobe publishes 68 API contracts, indexed on the [APIs.io](https://apis.io/) network as 120 APIs, including Acrobat Sign API, Analytics API, Firefly API, and 117 more. Tagged areas include E-Signature, Adobe, Fortune 1000, Analytics, and Creative Cloud.


  The Adobe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Adobe''s developer surface includes sandbox, changelog, CLI, authentication, developer portal, documentation, API reference, and 98 more developer resources.'
plans:
- name: Adobe Plans Pricing
  plan_count: 2
  slug: adobe-plans-pricing
press:
- date: ''
  title: Adobe
  url: https://www.facebook.com/Adobe/
- date: ''
  title: Adobe Inc.
  url: https://en.wikipedia.org/wiki/Adobe_Inc.
- date: ''
  title: Adobe (@adobe) · San Jose, CA
  url: https://www.instagram.com/adobe/?hl=en
- date: ''
  title: 'Adobe: Creative, marketing and document management ...'
  url: https://www.adobe.com/
- date: ''
  title: Adobe (@Adobe) / Posts / X
  url: https://x.com/Adobe
random_paper: 27
rate_limits:
- limit_count: 10
  name: Adobe Rate Limits
  slug: adobe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Adobe — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: adobe-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Adobe API Rules
  rule_count: 62
  severity_counts:
    error: 20
    hint: 0
    info: 12
    warn: 30
  slug: adobe-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Adobe API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: adobe-spectral-rules
scopes:
- name: Adobe Scopes
  scope_count: 25
  slug: adobe-scopes
  summary_line: 25 scopes · authorizationCode/implicit
score:
  band: exemplar
  composite: 83.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 17.9
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 74.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 83.4
  coverage:
    artifact_dirs: 52
    catalog_earned: 84.0
    catalog_earned_first_party: 20.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 45.5
    contract_quality: 72.9
    developer_ergonomics: 97.7
    discoverability: 71.7
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 83.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 96.0
      derived: 0
      marker_coverage: 0.0
      total: 104
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/adobe/adobe-2026-07-25T181652.png
security:
- kind: authentication
  name: Adobe Authentication
  slug: adobe-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Adobe Domain Security
  slug: adobe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Vulnerability Disclosure
  slug: adobe-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Adobe Trust Center
  slug: adobe-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, CSA STAR, GDPR, C5 (Germany), IRAP (Australia), TISAX
skill_count: 3
skills:
- name: adobe-aem-content-fragment-safe-update
  slug: adobe-aem-content-fragment-safe-update
- name: adobe-pdf-services-async-job-lifecycle
  slug: adobe-pdf-services-async-job-lifecycle
- name: adobe-pdf-services-webhook-notifications
  slug: adobe-pdf-services-webhook-notifications
slug: adobe
tags:
- E-Signature
- Adobe
- Fortune 1000
- Analytics
- Creative Cloud
- Digital Asset Management
- Document Services
- E-Commerce
- Experience Cloud
- Generative AI
- Marketing
- PDF
- Work Management
- Image Generation
- Artificial Intelligence
- Image Editing
- Photoshop
- Plugins
- REST API
- Scripting
- Cloud
- Creative
- Design
- Documents
- Photography
- Software-as-a-Service
- Video
use_cases:
- Automating document workflows with PDF Services API
- Extracting data from invoices and forms with PDF Extract
- Generating creative assets at scale with Firefly API
- Embedding e-signature capabilities into business applications
- Building personalized customer experiences with Experience Platform
- Automating marketing campaigns and lead management
- Managing digital content and assets across channels
- Building and managing e-commerce storefronts
website: https://www.adobe.com/
---
