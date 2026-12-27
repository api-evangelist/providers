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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The DataSourceFields API from Templafy — 2 operation(s) for datasourcefields.
  name: Templafy DataSourceFields API
  phrasing_intents:
  - id: getDataSourcesByDataSourceIdFieldsByFieldId
    intent: Get a data source field
    question: What type and validation does a field on a data source have?
  - id: patchDataSourcesByDataSourceIdFieldsByFieldId
    intent: Update a data source field
    question: Can I make an existing data source field required?
  - id: deleteDataSourcesByDataSourceIdFieldsByFieldId
    intent: Delete a data source field
    question: How do I remove a field from a data source?
  - id: postDataSourcesByDataSourceIdFields
    intent: Add a field to a data source
    question: How do I add a new field to a data source?
  phrasing_ops: 4
  slug: templafy-datasourcefields-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The DataSourceItemFields API from Templafy — 1 operation(s) for datasourceitemfields.
  name: Templafy DataSourceItemFields API
  phrasing_intents:
  - id: putDataSourcesByDataSourceIdItemsByItemIdFieldsByFieldId
    intent: Update a field on a data source item
    question: How do I change a field value on a data source item?
  - id: deleteDataSourcesByDataSourceIdItemsByItemIdFieldsByFieldId
    intent: Delete a field from a data source item
    question: How do I remove a field from a data source item?
  phrasing_ops: 2
  slug: templafy-datasourceitemfields-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The DataSourceItems API from Templafy — 2 operation(s) for datasourceitems.
  name: Templafy DataSourceItems API
  phrasing_intents:
  - id: getDataSourcesByDataSourceIdItems
    intent: List items in a data source
    question: What items are stored in a data source?
  - id: postDataSourcesByDataSourceIdItems
    intent: Create an item in a data source
    question: How do I add a new item to a data source?
  - id: getDataSourcesByDataSourceIdItemsByItemId
    intent: Get one data source item
    question: What are the fields of a single data source item?
  - id: patchDataSourcesByDataSourceIdItemsByItemId
    intent: Update a data source item
    question: Can I change the fields of an existing data source item?
  - id: deleteDataSourcesByDataSourceIdItemsByItemId
    intent: Delete a data source item
    question: How do I remove an item from a data source?
  phrasing_ops: 5
  slug: templafy-datasourceitems-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Documents API from Templafy — 3 operation(s) for documents.
  name: Templafy Documents API
  phrasing_intents:
  - id: postLibrariesBySpaceIdDocumentsAssetsByAssetIdGenerate
    intent: Generate a document from a template
    question: How do I generate a Word document from a template in a space?
  - id: getLibrariesBySpaceIdDocumentsFoldersByFolderIdAssets
    intent: List document templates in a folder
    question: Which document templates are in a folder?
  - id: postLibrariesBySpaceIdDocumentsFoldersByFolderIdAssets
    intent: Upload a document template
    question: How do I upload a Word template to a folder?
  - id: getLibrariesBySpaceIdDocumentsAssetsByAssetId
    intent: Get a document template
    question: How do I view one document template's details?
  - id: patchLibrariesBySpaceIdDocumentsAssetsByAssetId
    intent: Update a document template
    question: How do I rename or retag a document template?
  - id: deleteLibrariesBySpaceIdDocumentsAssetsByAssetId
    intent: Delete a document template
    question: How do I delete a document template?
  phrasing_ops: 6
  slug: templafy-documents-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The EmailElements API from Templafy — 2 operation(s) for emailelements.
  name: Templafy EmailElements API
  phrasing_intents:
  - id: getLibrariesBySpaceIdEmailElementsFoldersByFolderIdAssets
    intent: List email elements in a folder
    question: Which email elements live in a particular folder?
  - id: postLibrariesBySpaceIdEmailElementsFoldersByFolderIdAssets
    intent: Upload an email element file
    question: How do I add a Word document as an email element?
  - id: getLibrariesBySpaceIdEmailElementsAssetsByAssetId
    intent: Get an email element
    question: What are the details of a specific email element?
  - id: patchLibrariesBySpaceIdEmailElementsAssetsByAssetId
    intent: Update an email element
    question: Can I rename or retag an existing email element?
  - id: deleteLibrariesBySpaceIdEmailElementsAssetsByAssetId
    intent: Delete an email element
    question: How do I remove an email element?
  phrasing_ops: 5
  slug: templafy-emailelements-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Folders API from Templafy — 3 operation(s) for folders.
  name: Templafy Folders API
  phrasing_intents:
  - id: getLibrariesBySpaceIdByLibraryTypeFoldersByFolderId
    intent: Get a library folder
    question: How do I look up one folder in a library?
  - id: patchLibrariesBySpaceIdByLibraryTypeFoldersByFolderId
    intent: Rename or move a library folder
    question: How do I rename a folder in a library?
  - id: deleteLibrariesBySpaceIdByLibraryTypeFoldersByFolderId
    intent: Delete a library folder
    question: How do I delete a folder from a library?
  - id: getLibrariesBySpaceIdByLibraryTypeFoldersByFolderIdFolders
    intent: List a folder's direct subfolders
    question: Which folders sit directly inside a given folder?
  - id: postLibrariesBySpaceIdByLibraryTypeFoldersByFolderIdFolders
    intent: Create a folder inside a library folder
    question: How do I create a new folder inside an existing library folder?
  - id: getLibrariesBySpaceIdByLibraryTypeFoldersByFolderIdSecurity
    intent: List who has access to a library folder
    question: Who has access to a particular folder in a library?
  - id: putLibrariesBySpaceIdByLibraryTypeFoldersByFolderIdSecurity
    intent: Set who can access a library folder
    question: How do I restrict a folder to certain users or groups?
  phrasing_ops: 7
  slug: templafy-folders-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Images API from Templafy — 2 operation(s) for images.
  name: Templafy Images API
  phrasing_intents:
  - id: getLibrariesBySpaceIdImagesFoldersByFolderIdAssets
    intent: List image assets in a folder
    question: Which images are stored in a folder without its subfolders?
  - id: postLibrariesBySpaceIdImagesFoldersByFolderIdAssets
    intent: Upload an image to a folder
    question: How do I upload a logo into a folder?
  - id: getLibrariesBySpaceIdImagesAssetsByAssetId
    intent: Get an image asset
    question: What are the details of a specific image?
  - id: patchLibrariesBySpaceIdImagesAssetsByAssetId
    intent: Update an image asset
    question: How do I rename or retag an existing image?
  - id: deleteLibrariesBySpaceIdImagesAssetsByAssetId
    intent: Delete an image asset
    question: How do I remove an image from a folder?
  phrasing_ops: 5
  slug: templafy-images-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Libraries API from Templafy — 2 operation(s) for libraries.
  name: Templafy Libraries API
  phrasing_intents:
  - id: getLibraries
    intent: List all libraries across spaces
    question: Which libraries exist across every space?
  - id: getLibrariesBySpaceIdByLibraryType
    intent: Get a library in a space by type
    question: How do I get the library in a space by type?
  phrasing_ops: 2
  slug: templafy-libraries-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Links API from Templafy — 2 operation(s) for links.
  name: Templafy Links API
  phrasing_intents:
  - id: getLibrariesBySpaceIdLinksFoldersByFolderIdAssets
    intent: List link assets in a folder
    question: Which links are in a folder of my library?
  - id: postLibrariesBySpaceIdLinksFoldersByFolderIdAssets
    intent: Add a link to a folder
    question: How do I add a web link to a library folder?
  - id: getLibrariesBySpaceIdLinksAssetsByAssetId
    intent: Get a link asset
    question: What URL does a particular link point to?
  - id: patchLibrariesBySpaceIdLinksAssetsByAssetId
    intent: Update a link
    question: How do I change the URL of an existing link?
  - id: deleteLibrariesBySpaceIdLinksAssetsByAssetId
    intent: Delete a link
    question: How do I remove a link from my library?
  phrasing_ops: 5
  slug: templafy-links-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Presentations API from Templafy — 3 operation(s) for presentations.
  name: Templafy Presentations API
  phrasing_intents:
  - id: postLibrariesBySpaceIdPresentationsAssetsByAssetIdGenerate
    intent: Generate a presentation from a template
    question: How do I generate a PowerPoint from a presentation template?
  - id: getLibrariesBySpaceIdPresentationsFoldersByFolderIdAssets
    intent: List presentation templates in a folder
    question: Which presentation templates are in a folder?
  - id: postLibrariesBySpaceIdPresentationsFoldersByFolderIdAssets
    intent: Upload a presentation template
    question: How do I upload a PowerPoint as a presentation template?
  - id: getLibrariesBySpaceIdPresentationsAssetsByAssetId
    intent: Get a presentation template or slide
    question: How do I fetch a presentation template by its ID?
  - id: patchLibrariesBySpaceIdPresentationsAssetsByAssetId
    intent: Update a presentation template
    question: How do I replace the PowerPoint file of a presentation template?
  - id: deleteLibrariesBySpaceIdPresentationsAssetsByAssetId
    intent: Delete a presentation template
    question: How do I delete a presentation template?
  phrasing_ops: 6
  slug: templafy-presentations-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The SlideElements API from Templafy — 2 operation(s) for slideelements.
  name: Templafy SlideElements API
  phrasing_intents:
  - id: getLibrariesBySpaceIdSlideElementsFoldersByFolderIdAssets
    intent: List slide element decks in a folder
    question: Which slide element decks are in a folder?
  - id: postLibrariesBySpaceIdSlideElementsFoldersByFolderIdAssets
    intent: Upload a slide element deck
    question: How do I upload a PowerPoint slide element deck?
  - id: getLibrariesBySpaceIdSlideElementsAssetsByAssetId
    intent: Get a slide element deck
    question: Can I fetch one slide element deck by its ID?
  - id: patchLibrariesBySpaceIdSlideElementsAssetsByAssetId
    intent: Update a slide element deck
    question: Can I rename or retag a slide element deck?
  - id: deleteLibrariesBySpaceIdSlideElementsAssetsByAssetId
    intent: Delete a slide element deck
    question: How do I delete a slide element deck?
  phrasing_ops: 5
  slug: templafy-slideelements-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Slides API from Templafy — 2 operation(s) for slides.
  name: Templafy Slides API
  phrasing_intents:
  - id: getLibrariesBySpaceIdSlidesFoldersByFolderIdAssets
    intent: List slide decks in a slide folder
    question: Which PowerPoint slide decks are in a slide folder?
  - id: postLibrariesBySpaceIdSlidesFoldersByFolderIdAssets
    intent: Upload a slide deck to a slide folder
    question: How do I upload a PowerPoint slide deck to a slide folder?
  - id: getLibrariesBySpaceIdSlidesAssetsByAssetId
    intent: Get a slide deck or slide
    question: How do I open a slide deck or slide by its identifier?
  - id: patchLibrariesBySpaceIdSlidesAssetsByAssetId
    intent: Update a slide deck
    question: How do I rename or retag a slide deck?
  - id: deleteLibrariesBySpaceIdSlidesAssetsByAssetId
    intent: Delete a slide deck
    question: How do I delete a slide deck from a slide folder?
  phrasing_ops: 5
  slug: templafy-slides-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Spaces API from Templafy — 1 operation(s) for spaces.
  name: Templafy Spaces API
  phrasing_intents:
  - id: getSpaces
    intent: List active spaces
    question: Which active spaces exist in Templafy?
  phrasing_ops: 1
  slug: templafy-spaces-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Spreadsheets API from Templafy — 3 operation(s) for spreadsheets.
  name: Templafy Spreadsheets API
  phrasing_intents:
  - id: postLibrariesBySpaceIdSpreadsheetsAssetsByAssetIdGenerate
    intent: Generate a spreadsheet from a template
    question: How do I fill a spreadsheet template with data and get it back as a file?
  - id: getLibrariesBySpaceIdSpreadsheetsFoldersByFolderIdAssets
    intent: List spreadsheet templates in a folder
    question: Which spreadsheet templates live in a folder?
  - id: postLibrariesBySpaceIdSpreadsheetsFoldersByFolderIdAssets
    intent: Upload a spreadsheet template
    question: How do I upload a new spreadsheet template to a folder?
  - id: getLibrariesBySpaceIdSpreadsheetsAssetsByAssetId
    intent: Get a spreadsheet template
    question: What are the details of one spreadsheet template?
  - id: patchLibrariesBySpaceIdSpreadsheetsAssetsByAssetId
    intent: Update a spreadsheet template
    question: How do I change the file of an existing spreadsheet template?
  - id: deleteLibrariesBySpaceIdSpreadsheetsAssetsByAssetId
    intent: Delete a spreadsheet template
    question: How do I remove a spreadsheet template?
  phrasing_ops: 6
  slug: templafy-spreadsheets-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The TextElements API from Templafy — 3 operation(s) for textelements.
  name: Templafy TextElements API
  phrasing_intents:
  - id: postLibrariesBySpaceIdTextElementsAssetsByAssetIdGenerate
    intent: Generate a text element from a template
    question: How do I generate a branded text element from a template using data?
  - id: getLibrariesBySpaceIdTextElementsFoldersByFolderIdAssets
    intent: List text elements in a folder
    question: Which text elements are in a folder of my template library?
  - id: postLibrariesBySpaceIdTextElementsFoldersByFolderIdAssets
    intent: Upload a text element file
    question: How do I upload a docx file as a text element?
  - id: getLibrariesBySpaceIdTextElementsAssetsByAssetId
    intent: Get a text element
    question: How do I retrieve one text element by its ID?
  - id: patchLibrariesBySpaceIdTextElementsAssetsByAssetId
    intent: Update a text element
    question: How do I rename or retag an existing text element?
  - id: deleteLibrariesBySpaceIdTextElementsAssetsByAssetId
    intent: Delete a text element
    question: How do I delete a text element from my library?
  phrasing_ops: 6
  slug: templafy-textelements-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Pdfs API from Templafy — 2 operation(s) for pdfs.
  name: Templafy Pdfs API
  phrasing_intents:
  - id: getLibrariesBySpaceIdPdfsFoldersByFolderIdAssets
    intent: List PDFs in a folder
    question: Which PDFs live in a folder of my Templafy library?
  - id: postLibrariesBySpaceIdPdfsFoldersByFolderIdAssets
    intent: Upload a PDF to a folder
    question: How do I add a PDF file to a folder in my library?
  - id: getLibrariesBySpaceIdPdfsAssetsByAssetId
    intent: Get a PDF asset
    question: Can I retrieve a PDF asset by its ID?
  - id: patchLibrariesBySpaceIdPdfsAssetsByAssetId
    intent: Update a PDF asset
    question: Can I change the name or tags of a PDF asset?
  - id: deleteLibrariesBySpaceIdPdfsAssetsByAssetId
    intent: Delete a PDF asset
    question: How do I remove a PDF from my library?
  phrasing_ops: 5
  slug: templafy-pdfs-api
- baseURL: https://api.templafy.com/v3
  baseurl_source: declared
  description: The Data Sources API from Templafy — 2 operation(s) for data sources.
  name: Templafy Data Sources API
  phrasing_intents:
  - id: getDataSources
    intent: List data sources and their field schemas
    question: Which data sources exist and what fields do they have?
  - id: postDataSources
    intent: Create a data source
    question: How do I create a new data source to hold my data items?
  - id: getDataSourcesById
    intent: Get a data source and its field schema
    question: What fields does a specific data source have?
  - id: patchDataSourcesById
    intent: Update a data source's description
    question: Can I change the description of an existing data source?
  - id: deleteDataSourcesById
    intent: Delete a data source
    question: How do I delete a data source I no longer need?
  phrasing_ops: 5
  slug: templafy-data-sources-api
artifact_total: 41
collections:
- collection_type: open
  name: Templafy Public DataSourceFields API
  slug: open-templafy-datasourcefields-api
- collection_type: open
  name: Templafy Public DataSourceFields DataSourceItemFields API
  slug: open-templafy-datasourceitemfields-api
- collection_type: open
  name: Templafy Public DataSourceFields DataSourceItems API
  slug: open-templafy-datasourceitems-api
- collection_type: open
  name: Templafy Public DataSourceFields DataSources API
  slug: open-templafy-datasources-api
- collection_type: open
  name: Templafy Public DataSourceFields Documents API
  slug: open-templafy-documents-api
- collection_type: open
  name: Templafy Public DataSourceFields EmailElements API
  slug: open-templafy-emailelements-api
- collection_type: open
  name: Templafy Public DataSourceFields Folders API
  slug: open-templafy-folders-api
- collection_type: open
  name: Templafy Public DataSourceFields Images API
  slug: open-templafy-images-api
- collection_type: open
  name: Templafy Public DataSourceFields Libraries API
  slug: open-templafy-libraries-api
- collection_type: open
  name: Templafy Public DataSourceFields Links API
  slug: open-templafy-links-api
- collection_type: open
  name: Templafy Public DataSourceFields Pdfs API
  slug: open-templafy-pdfs-api
- collection_type: open
  name: Templafy Public DataSourceFields Presentations API
  slug: open-templafy-presentations-api
- collection_type: open
  name: Templafy Public DataSourceFields SlideElements API
  slug: open-templafy-slideelements-api
- collection_type: open
  name: Templafy Public DataSourceFields Slides API
  slug: open-templafy-slides-api
- collection_type: open
  name: Templafy Public DataSourceFields Spaces API
  slug: open-templafy-spaces-api
- collection_type: open
  name: Templafy Public DataSourceFields Spreadsheets API
  slug: open-templafy-spreadsheets-api
- collection_type: open
  name: Templafy Public DataSourceFields TextElements API
  slug: open-templafy-textelements-api
common:
- group: commercial
  href: https://artifacts.apis.io/templafy/plans/templafy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/templafy-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.templafy.com/home/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.templafy.com/feed/
- group: other
  href: https://artifacts.apis.io/templafy/overlays/templafy-public-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/templafy-public-api-v3-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.templafy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.templafy.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://support.templafy.com/hc/en-us/sections/360003936298-Templafy-API
- group: docs
  title: ''
  type: APIReference
  url: https://api.templafy.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.templafy.com/hc/en-us/articles/9982927949341-Templafy-Public-API
- group: operate
  title: ''
  type: Support
  url: https://support.templafy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.templafy.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/templafy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.templafy.com/home/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.templafy.com/home/legal/templafy-saas-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.templafy.com/home/platform/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.templafy.com/
- group: operate
  href: https://artifacts.apis.io/templafy/lifecycle/templafy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/templafy-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.templafy.com/home/platform/security/
- group: auth
  href: https://artifacts.apis.io/templafy/security/templafy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/templafy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/templafy/security/templafy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/templafy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/templafy/authentication/templafy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/templafy-authentication.yml
- group: design
  href: https://artifacts.apis.io/templafy/conventions/templafy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/templafy-conventions.yml
- group: design
  href: https://artifacts.apis.io/templafy/errors/templafy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/templafy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/templafy/lifecycle/templafy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/templafy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/templafy/conformance/templafy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/templafy-conformance.yml
- group: design
  href: https://artifacts.apis.io/templafy/data-model/templafy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/templafy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/templafy/mcp/templafy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/templafy-mcp.yml
- group: build
  href: https://artifacts.apis.io/templafy/packages/templafy-packages.yml
  title: ''
  type: Packages
  url: packages/templafy-packages.yml
- group: build
  href: https://artifacts.apis.io/templafy/packages/templafy-packages.yml
  title: ''
  type: SDKs
  url: packages/templafy-packages.yml
- group: agent
  href: https://artifacts.apis.io/templafy/llms/templafy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/templafy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/templafy/terms/templafy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/templafy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/templafy/privacy/templafy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/templafy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/templafy/compliance/templafy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/templafy-compliance.yml
- group: other
  href: https://artifacts.apis.io/templafy/eligibility/templafy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/templafy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/templafy/ai-preferences/templafy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/templafy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/templafy/data-license/templafy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/templafy-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/templafy/document-agent-plugins
created: '2026-07-17'
description: Templafy is an enterprise document-generation and content-enablement platform that helps large organizations keep every document, presentation, email, and spreadsheet on-brand and compliant. Its REST Public API automates template and digital-asset management across spaces, libraries, and folders, maintains structured data sources, and generates documents, presentations, spreadsheets, and text elements from templates. Authentication uses a scoped API key sent as an HTTP bearer token created in the Templafy Admin Center; the API is versioned in the URI path (v1-v4 plus an unstable channel) with per-version stability levels, returns RFC 7807/9457 Problem Details errors, and paginates lists with pageNumber/pageSize.
finops:
- has_sources: true
  method: derived
  name: Templafy Finops
  primary_unit: user
  service_category: ''
  slug: templafy-finops
  template: false
image: https://www.templafy.com/wp-content/uploads/2024/06/Logo_black.png
layout: provider
modified: '2026-10-06'
name: Templafy
nav: Providers
network: true
overview: 'Templafy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including DataSourceFields API, DataSourceItemFields API, DataSourceItems API, and 14 more. Tagged areas include Company, Document Generation, Templates, Content Management, and Digital Asset Management.


  The Templafy catalog on APIs.io includes 1 Spectral governance ruleset.


  Templafy''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, authentication, and 30 more developer resources.'
plans:
- name: Templafy Plans Pricing
  plan_count: 3
  slug: templafy-plans-pricing
- name: Templafy Price Estimates
  plan_count: 0
  slug: templafy-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Templafy API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: templafy-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.41
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 60.1
    developer_ergonomics: 69.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 60.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/templafy/templafy-2026-08-17T082310.png
security:
- kind: authentication
  name: Templafy Authentication
  slug: templafy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Templafy Domain Security
  slug: templafy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Templafy Trust Center
  slug: templafy-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, GDPR
slug: templafy
tags:
- Company
- Document Generation
- Templates
- Content Management
- Digital Asset Management
- Document Automation
- Productivity
- Enterprise
- Software-as-a-Service
website: https://www.templafy.com/
---
