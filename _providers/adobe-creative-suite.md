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
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Adobe Creative Suite Agentic Access
  operation_count: 39
  slug: adobe-creative-suite-agentic-access
  summary_line: 39 operations · 29 acting
api_count: 4
apis:
- description: 'The Adobe Illustrator API enables programmatic creation and manipulation of vector graphics through scripting and plugin interfaces. It exposes the Illustrator object model so developers can automate '
  name: Adobe Illustrator API
  slug: illustrator-api
- description: The Adobe InDesign API allows developers to automate document layout and publishing workflows through scripting and UXP plugins. It exposes InDesign's document model for tasks such as batch exporting,
  name: Adobe InDesign API
  slug: indesign-api
- description: The Adobe Premiere Pro API gives developers access to video editing automation through scripting and panel extensions. It allows integration with external media asset management systems, automated seq
  name: Adobe Premiere Pro API
  slug: premiere-pro-api
- description: 'The Adobe After Effects API enables scripting and plugin development for motion graphics and visual effects workflows. Developers can automate rendering, manipulate compositions programmatically, and '
  name: Adobe After Effects API
  slug: after-effects-api
- description: 'The Adobe Creative Cloud Libraries API provides access to shared design assets stored in Creative Cloud Libraries, including colors, character styles, graphics, and components. It allows applications '
  name: Adobe Creative Cloud Libraries API
  slug: creative-cloud-libraries-api
- description: The Adobe Analytics API provides programmatic access to Adobe Analytics report suites for retrieving, segmenting, and analyzing web and app behavioral data. It supports both the Reporting API for quer
  name: Adobe Analytics API
  slug: analytics-api
- description: The Adobe Experience Manager Assets API provides access to the AEM digital asset management system for uploading, retrieving, and managing assets stored in AEM as a Cloud Service. It enables integrati
  name: Adobe Experience Manager Assets API
  slug: experience-manager-assets-api
- description: The Adobe Acrobat Sign API enables sending, tracking, and managing electronic signature agreements programmatically. It supports creating agreements from documents or templates, managing signers and r
  name: Adobe Acrobat Sign API
  slug: acrobat-sign-api
- description: The Adobe Fonts API provides access to the Adobe Fonts library for discovering and embedding web fonts in applications and websites. It allows querying font families, retrieving font metadata, and gen
  name: Adobe Fonts API
  slug: fonts-api
- description: The Adobe Express Embed SDK allows developers to embed Adobe Express editing capabilities directly into their own web applications. It provides a customizable in-app editing experience for images, vid
  name: Adobe Express Embed SDK
  slug: express-embed-sdk
- description: Adobe UXP (Unified Extensibility Platform) is the modern plugin and scripting platform used across Adobe creative applications including Photoshop, InDesign, Illustrator, and XD. It provides a JavaScr
  name: Adobe UXP
  slug: uxp
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Auto-tag PDFs for accessibility compliance
  name: Adobe Creative Suite Accessibility API
  phrasing_intents:
  - id: autoTagPDF
    intent: Auto-tag a PDF for accessibility
    question: How do I make an existing PDF accessible to screen readers?
  phrasing_ops: 1
  slug: adobe-creative-suite-accessibility-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Artboard creation and management
  name: Adobe Creative Suite Artboard API
  phrasing_intents:
  - id: createArtboard
    intent: Create artboards in a PSD file
    question: How do I add several artboards of different sizes to a PSD file?
  phrasing_ops: 1
  slug: adobe-creative-suite-artboard-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Upload and manage input/output assets for PDF operations
  name: Adobe Creative Suite Assets API
  phrasing_intents:
  - id: uploadAsset
    intent: Upload a file for PDF processing
    question: How do I upload a file so I can convert it to PDF?
  - id: getAsset
    intent: Download an uploaded asset
    question: Where do I get the file content of an asset I uploaded?
  - id: deleteAsset
    intent: Delete an uploaded asset
    question: How do I delete an asset I uploaded before the 24-hour auto-delete?
  phrasing_ops: 3
  slug: adobe-creative-suite-assets-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Combine multiple PDFs into one
  name: Adobe Creative Suite Combine PDF API
  phrasing_intents:
  - id: combinePDFs
    intent: Combine several PDFs into one
    question: How do I merge several PDFs into a single document?
  phrasing_ops: 1
  slug: adobe-creative-suite-combine-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Reduce PDF file size
  name: Adobe Creative Suite Compress PDF API
  phrasing_intents:
  - id: compressPDF
    intent: Compress a PDF to reduce its file size
    question: How do I shrink a large PDF without losing too much quality?
  phrasing_ops: 1
  slug: adobe-creative-suite-compress-pdf-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Create PDF documents from other formats
  name: Adobe Creative Suite Create PDF API
  phrasing_intents:
  - id: createPDF
    intent: Convert a Word, Excel, PowerPoint or HTML file to PDF
    question: How do I turn a Word document into a PDF with Adobe PDF Services?
  phrasing_ops: 1
  slug: adobe-creative-suite-create-pdf-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Background removal and masking operations
  name: Adobe Creative Suite Cutout API
  phrasing_intents:
  - id: removeBackground
    intent: Remove the background from an image
    question: How do I cut out the background from a photo using Sensei AI?
  - id: productCrop
    intent: Crop an image to focus on the product
    question: How do I automatically crop a product photo so the item is centered?
  - id: straightenImage
    intent: Straighten a tilted image
    question: How do I fix a photo that's tilted on its side?
  phrasing_ops: 3
  slug: adobe-creative-suite-cutout-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Document-level operations
  name: Adobe Creative Suite Document API
  phrasing_intents:
  - id: applyDocumentOperations
    intent: Resize, flatten or convert a PSD document
    question: How do I resize a PSD document without a desktop install?
  phrasing_ops: 1
  slug: adobe-creative-suite-document-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Generate documents from templates and data
  name: Adobe Creative Suite Document Generation API
  phrasing_intents:
  - id: generateDocument
    intent: Generate a PDF or Word document from a template
    question: How do I merge customer data into a Word template and get a PDF back?
  phrasing_ops: 1
  slug: adobe-creative-suite-document-generation-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Export PDF documents to other formats
  name: Adobe Creative Suite Export PDF API
  phrasing_intents:
  - id: exportPDF
    intent: Export a PDF to Word, Excel or PowerPoint
    question: How do I convert a scanned PDF into an editable Word document?
  phrasing_ops: 1
  slug: adobe-creative-suite-export-pdf-api
- baseURL: https://firefly-api.adobe.io/v3
  baseurl_source: contract
  description: Expand images beyond their original boundaries
  name: Adobe Creative Suite Generative Expand API
  phrasing_intents:
  - id: expandImageAsync
    intent: Expand an image beyond its boundaries
    question: How do I extend a photo beyond its original edges with AI?
  phrasing_ops: 1
  slug: adobe-creative-suite-generative-expand-api
- baseURL: https://firefly-api.adobe.io/v3
  baseurl_source: contract
  description: Fill selected regions of images with AI-generated content
  name: Adobe Creative Suite Generative Fill API
  phrasing_intents:
  - id: fillImageAsync
    intent: Fill a masked region of an image with AI
    question: How do I fill a masked area of an existing image with AI-generated content?
  phrasing_ops: 1
  slug: adobe-creative-suite-generative-fill-api
- baseURL: https://firefly-api.adobe.io/v3
  baseurl_source: contract
  description: Text-to-image and image variation generation operations
  name: Adobe Creative Suite Image Generation API
  phrasing_intents:
  - id: generateImagesAsync
    intent: Generate images from a text prompt
    question: How do I generate an image from a text prompt with Firefly?
  - id: generateSimilarImagesAsync
    intent: Generate images similar to a reference image
    question: How do I create variations of an existing image?
  phrasing_ops: 2
  slug: adobe-creative-suite-image-generation-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: PSD layer management operations
  name: Adobe Creative Suite Layers API
  phrasing_intents:
  - id: manageLayers
    intent: Read, add, modify or delete layers in a PSD
    question: How do I change the opacity of a layer in a PSD document?
  phrasing_ops: 1
  slug: adobe-creative-suite-layers-api
- baseURL: https://stock.adobe.io/Rest
  baseurl_source: contract
  description: License stock assets for use in projects
  name: Adobe Creative Suite License API
  phrasing_intents:
  - id: getLicenseHistory
    intent: List my stock asset license history
    question: Which stock assets have I licensed recently?
  - id: licenseImage
    intent: License a stock photo
    question: How do I license a stock photo for a commercial project?
  - id: licenseVector
    intent: License a stock vector or illustration
    question: Can I license a vector file in its original AI or EPS format?
  - id: licenseVideo
    intent: License a stock video clip
    question: How do I license a stock video for a commercial video?
  - id: getLicenseStats
    intent: Get my stock licensing stats
    question: How many stock assets have I licensed this month?
  phrasing_ops: 5
  slug: adobe-creative-suite-license-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Optimize PDFs for fast web viewing
  name: Adobe Creative Suite Linearize PDF API
  phrasing_intents:
  - id: linearizePDF
    intent: Linearize a PDF for fast web view
    question: How do I make a PDF display its first page while the rest downloads?
  phrasing_ops: 1
  slug: adobe-creative-suite-linearize-pdf-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Alpha mask creation operations
  name: Adobe Creative Suite Mask API
  phrasing_intents:
  - id: createMask
    intent: Create an alpha mask for an image
    question: How do I isolate the subject of an image from its background with AI?
  phrasing_ops: 1
  slug: adobe-creative-suite-mask-api
- baseURL: https://stock.adobe.io/Rest
  baseurl_source: contract
  description: Member profile and licensing operations
  name: Adobe Creative Suite Member API
  phrasing_intents:
  - id: getMemberProfile
    intent: Get my Adobe Stock member profile
    question: How many license credits do I have left on my Adobe Stock account?
  phrasing_ops: 1
  slug: adobe-creative-suite-member-api
- baseURL: https://firefly-api.adobe.io/v3
  baseurl_source: contract
  description: Composite AI-generated objects into existing images
  name: Adobe Creative Suite Object Composite API
  phrasing_intents:
  - id: generateObjectCompositeAsync
    intent: Generate and composite an object into a scene
    question: How do I add a generated object to an existing scene image?
  phrasing_ops: 1
  slug: adobe-creative-suite-object-composite-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Apply optical character recognition to scanned PDFs
  name: Adobe Creative Suite OCR API
  phrasing_intents:
  - id: ocrPDF
    intent: Make scanned PDF text searchable with OCR
    question: How do I make text in a scanned PDF searchable?
  phrasing_ops: 1
  slug: adobe-creative-suite-ocr-api
- baseURL: https://pdf-services.adobe.io
  baseurl_source: contract
  description: Check operation job status
  name: Adobe Creative Suite Operations API
  phrasing_intents:
  - id: getOperationStatus
    intent: Check a PDF Services job
    question: Has my PDF conversion job finished?
  phrasing_ops: 1
  slug: adobe-creative-suite-operations-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Rendition and export operations
  name: Adobe Creative Suite Rendition API
  phrasing_intents:
  - id: createRendition
    intent: Generate image renditions from a PSD
    question: How do I export a PSD as JPEG, PNG and TIFF at different sizes?
  phrasing_ops: 1
  slug: adobe-creative-suite-rendition-api
- baseURL: https://stock.adobe.io/Rest
  baseurl_source: contract
  description: Search and discover stock content
  name: Adobe Creative Suite Search API
  phrasing_intents:
  - id: searchStockFiles
    intent: Search Adobe Stock for images and videos
    question: How do I find photos of a city skyline in Adobe Stock?
  - id: getStockFileMetadata
    intent: Get metadata for one stock file
    question: Who created a particular stock image and what are its keywords?
  - id: getCategoryTree
    intent: Get the Adobe Stock category hierarchy
    question: What categories organize Adobe Stock content?
  phrasing_ops: 3
  slug: adobe-creative-suite-search-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Smart object editing operations
  name: Adobe Creative Suite Smart Object API
  phrasing_intents:
  - id: editSmartObject
    intent: Replace a smart object's image
    question: How do I swap the image inside a smart object layer?
  phrasing_ops: 1
  slug: adobe-creative-suite-smart-object-api
- baseURL: https://firefly-api.adobe.io/v3
  baseurl_source: contract
  description: Asynchronous job status polling
  name: Adobe Creative Suite Status API
  phrasing_intents:
  - id: getGenerationStatus
    intent: Check a Firefly generation job
    question: Has my Firefly image generation finished?
  - id: getJobStatus
    intent: Check a Photoshop API job
    question: Is my Photoshop operation still running?
  phrasing_ops: 2
  slug: adobe-creative-suite-status-api
- baseURL: https://image.adobe.io
  baseurl_source: declared
  description: Text layer editing operations
  name: Adobe Creative Suite Text API
  phrasing_intents:
  - id: editTextLayers
    intent: Edit text layer content and styling
    question: How do I change the text on a named text layer in a PSD?
  phrasing_ops: 1
  slug: adobe-creative-suite-text-api
- baseURL: https://firefly-api.adobe.io/v3
  baseurl_source: contract
  description: Generate video from text prompts
  name: Adobe Creative Suite Video Generation API
  phrasing_intents:
  - id: generateVideoAsync
    intent: Generate a video from a text prompt
    question: Can I generate a short video clip from a text prompt?
  phrasing_ops: 1
  slug: adobe-creative-suite-video-generation-api
arazzos:
- description: Expand an image beyond its original boundaries with AI and poll the job to completion.
  name: Adobe Firefly Generative Expand Image
  slug: adobe-creative-suite-firefly-expand-image-workflow
- description: Generate variations similar to a reference image and poll the async job to completion.
  name: Adobe Firefly Generate Similar Images
  slug: adobe-creative-suite-firefly-generate-similar-workflow
- description: Fill a masked region of an image with AI-generated content and poll the job to completion.
  name: Adobe Firefly Generative Fill
  slug: adobe-creative-suite-firefly-generative-fill-workflow
- description: Composite an AI-generated object into a scene image and poll the async job to completion.
  name: Adobe Firefly Object Composite
  slug: adobe-creative-suite-firefly-object-composite-workflow
- description: Submit a text-to-image Firefly job, poll until it finishes, and return the generated image URLs.
  name: Adobe Firefly Text-to-Image Generation
  slug: adobe-creative-suite-firefly-text-to-image-workflow
- description: Submit a text-to-video Firefly job, poll until it finishes, and return the generated video URLs.
  name: Adobe Firefly Text-to-Video Generation
  slug: adobe-creative-suite-firefly-text-to-video-workflow
- description: Upload a PDF, auto-tag it for accessibility, poll the job, and get the tagged output download URI.
  name: Adobe PDF Services Auto-tag PDF for Accessibility
  slug: adobe-creative-suite-pdf-autotag-accessibility-workflow
- description: Upload two PDFs, combine them into one, poll the job, and get the merged output download URI.
  name: Adobe PDF Services Combine PDFs
  slug: adobe-creative-suite-pdf-combine-workflow
- description: Upload a PDF, compress it at a chosen level, poll the job, and get the compressed download URI.
  name: Adobe PDF Services Compress PDF
  slug: adobe-creative-suite-pdf-compress-workflow
- description: Upload an Office or HTML source, convert it to PDF, poll the job, and get the output download URI.
  name: Adobe PDF Services Create PDF from Office
  slug: adobe-creative-suite-pdf-create-from-office-workflow
- description: Upload a PDF, export it to a target Office format, poll the job, and get the output download URI.
  name: Adobe PDF Services Export PDF to Word
  slug: adobe-creative-suite-pdf-export-to-word-workflow
- description: Upload a Word template, merge JSON data into it, poll the job, get the output, and delete the template.
  name: Adobe PDF Services Generate Document from Template
  slug: adobe-creative-suite-pdf-generate-document-workflow
- description: Upload a PDF, linearize it for fast web view, poll the job, and get the optimized download URI.
  name: Adobe PDF Services Linearize PDF
  slug: adobe-creative-suite-pdf-linearize-workflow
- description: Upload a scanned PDF, apply OCR, poll the job, and get the searchable output download URI.
  name: Adobe PDF Services OCR PDF
  slug: adobe-creative-suite-pdf-ocr-workflow
- description: Submit a Sensei alpha-mask job, poll until it finishes, and return the mask output URL.
  name: Adobe Photoshop Create Alpha Mask
  slug: adobe-creative-suite-photoshop-create-mask-workflow
- description: Submit a rendition job from a PSD, poll until it finishes, and return the rendered output URL.
  name: Adobe Photoshop Create Rendition
  slug: adobe-creative-suite-photoshop-create-rendition-workflow
- description: Submit a PSD text-layer edit job, poll until it finishes, and return the edited output URL.
  name: Adobe Photoshop Edit Text Layers
  slug: adobe-creative-suite-photoshop-edit-text-layers-workflow
- description: Submit a Sensei product-crop job, poll until it finishes, and return the cropped output URL.
  name: Adobe Photoshop Product Crop
  slug: adobe-creative-suite-photoshop-product-crop-workflow
- description: Submit a Sensei background-removal job, poll until it finishes, and return the cutout output URL.
  name: Adobe Photoshop Remove Background
  slug: adobe-creative-suite-photoshop-remove-background-workflow
- description: Check the member download quota, license an image only when quota remains, and record the license history.
  name: Adobe Stock License Image with Quota Check
  slug: adobe-creative-suite-stock-license-with-quota-check-workflow
- description: Search Adobe Stock for photos, inspect the top match metadata, and license it for download.
  name: Adobe Stock Search and License Image
  slug: adobe-creative-suite-stock-search-and-license-image-workflow
- description: Search Adobe Stock for video clips and license the top match for download.
  name: Adobe Stock Search and License Video
  slug: adobe-creative-suite-stock-search-and-license-video-workflow
artifact_total: 358
collections:
- collection_type: postman
  name: Adobe Creative Suite Adobe Firefly API
  slug: postman-adobe-creative-suite-firefly
- collection_type: postman
  name: Adobe Creative Suite Adobe PDF Services API
  slug: postman-adobe-creative-suite-pdf-services
- collection_type: postman
  name: Adobe Creative Suite Adobe Photoshop API
  slug: postman-adobe-creative-suite-photoshop
- collection_type: postman
  name: Adobe Creative Suite Adobe Stock API
  slug: postman-adobe-creative-suite-stock
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility API
  slug: open-adobe-creative-suite-accessibility-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Artboard API
  slug: open-adobe-creative-suite-artboard-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Assets API
  slug: open-adobe-creative-suite-assets-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Combine PDF API
  slug: open-adobe-creative-suite-combine-pdf-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Compress PDF API
  slug: open-adobe-creative-suite-compress-pdf-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Create PDF API
  slug: open-adobe-creative-suite-create-pdf-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Cutout API
  slug: open-adobe-creative-suite-cutout-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Document API
  slug: open-adobe-creative-suite-document-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Document Generation API
  slug: open-adobe-creative-suite-document-generation-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Export PDF API
  slug: open-adobe-creative-suite-export-pdf-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly API
  slug: open-adobe-creative-suite-firefly
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Generative Expand API
  slug: open-adobe-creative-suite-generative-expand-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Generative Fill API
  slug: open-adobe-creative-suite-generative-fill-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Image Generation API
  slug: open-adobe-creative-suite-image-generation-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Layers API
  slug: open-adobe-creative-suite-layers-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility License API
  slug: open-adobe-creative-suite-license-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Linearize PDF API
  slug: open-adobe-creative-suite-linearize-pdf-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Mask API
  slug: open-adobe-creative-suite-mask-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Member API
  slug: open-adobe-creative-suite-member-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Object Composite API
  slug: open-adobe-creative-suite-object-composite-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility OCR API
  slug: open-adobe-creative-suite-ocr-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Operations API
  slug: open-adobe-creative-suite-operations-api
- collection_type: open
  name: Adobe Creative Suite Adobe PDF Services API
  slug: open-adobe-creative-suite-pdf-services
- collection_type: open
  name: Adobe Creative Suite Adobe Photoshop API
  slug: open-adobe-creative-suite-photoshop
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Rendition API
  slug: open-adobe-creative-suite-rendition-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Search API
  slug: open-adobe-creative-suite-search-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Smart Object API
  slug: open-adobe-creative-suite-smart-object-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Status API
  slug: open-adobe-creative-suite-status-api
- collection_type: open
  name: Adobe Creative Suite Adobe Stock API
  slug: open-adobe-creative-suite-stock
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Text API
  slug: open-adobe-creative-suite-text-api
- collection_type: open
  name: Adobe Creative Suite Adobe Firefly Accessibility Video Generation API
  slug: open-adobe-creative-suite-video-generation-api
common:
- group: commercial
  href: https://artifacts.apis.io/adobe-creative-suite/plans/adobe-creative-suite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adobe-creative-suite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adobe-creative-suite/rate-limits/adobe-creative-suite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adobe-creative-suite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adobe-creative-suite/finops/adobe-creative-suite-finops.yml
  title: ''
  type: FinOps
  url: finops/adobe-creative-suite-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/
- group: other
  href: https://artifacts.apis.io/adobe-creative-suite/capabilities/adobe-creative-suite-capability-edges.yml
  title: Adobe Creative Suite Business Capability Map
  type: CapabilityMap
  url: capabilities/adobe-creative-suite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adobe-creative-suite/agentic-access/adobe-creative-suite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adobe-creative-suite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adobe-creative-suite/security/adobe-creative-suite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adobe-creative-suite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adobe-creative-suite/security/adobe-creative-suite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adobe-creative-suite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adobe-creative-suite/authentication/adobe-creative-suite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adobe-creative-suite-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/adobe-creative-suite/overview
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-firefly-expand-image-workflow.yml
  title: Adobe Firefly Generative Expand Image
  type: Arazzo
  url: arazzo/adobe-creative-suite-firefly-expand-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-firefly-generate-similar-workflow.yml
  title: Adobe Firefly Generate Similar Images
  type: Arazzo
  url: arazzo/adobe-creative-suite-firefly-generate-similar-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-firefly-generative-fill-workflow.yml
  title: Adobe Firefly Generative Fill
  type: Arazzo
  url: arazzo/adobe-creative-suite-firefly-generative-fill-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-firefly-object-composite-workflow.yml
  title: Adobe Firefly Object Composite
  type: Arazzo
  url: arazzo/adobe-creative-suite-firefly-object-composite-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-firefly-text-to-image-workflow.yml
  title: Adobe Firefly Text-to-Image Generation
  type: Arazzo
  url: arazzo/adobe-creative-suite-firefly-text-to-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-firefly-text-to-video-workflow.yml
  title: Adobe Firefly Text-to-Video Generation
  type: Arazzo
  url: arazzo/adobe-creative-suite-firefly-text-to-video-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-autotag-accessibility-workflow.yml
  title: Adobe PDF Services Auto-tag PDF for Accessibility
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-autotag-accessibility-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-combine-workflow.yml
  title: Adobe PDF Services Combine PDFs
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-combine-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-compress-workflow.yml
  title: Adobe PDF Services Compress PDF
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-compress-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-create-from-office-workflow.yml
  title: Adobe PDF Services Create PDF from Office
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-create-from-office-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-export-to-word-workflow.yml
  title: Adobe PDF Services Export PDF to Word
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-export-to-word-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-generate-document-workflow.yml
  title: Adobe PDF Services Generate Document from Template
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-generate-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-linearize-workflow.yml
  title: Adobe PDF Services Linearize PDF
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-linearize-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-pdf-ocr-workflow.yml
  title: Adobe PDF Services OCR PDF
  type: Arazzo
  url: arazzo/adobe-creative-suite-pdf-ocr-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-photoshop-create-mask-workflow.yml
  title: Adobe Photoshop Create Alpha Mask
  type: Arazzo
  url: arazzo/adobe-creative-suite-photoshop-create-mask-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-photoshop-create-rendition-workflow.yml
  title: Adobe Photoshop Create Rendition
  type: Arazzo
  url: arazzo/adobe-creative-suite-photoshop-create-rendition-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-photoshop-edit-text-layers-workflow.yml
  title: Adobe Photoshop Edit Text Layers
  type: Arazzo
  url: arazzo/adobe-creative-suite-photoshop-edit-text-layers-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-photoshop-product-crop-workflow.yml
  title: Adobe Photoshop Product Crop
  type: Arazzo
  url: arazzo/adobe-creative-suite-photoshop-product-crop-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-photoshop-remove-background-workflow.yml
  title: Adobe Photoshop Remove Background
  type: Arazzo
  url: arazzo/adobe-creative-suite-photoshop-remove-background-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-stock-license-with-quota-check-workflow.yml
  title: Adobe Stock License Image with Quota Check
  type: Arazzo
  url: arazzo/adobe-creative-suite-stock-license-with-quota-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-stock-search-and-license-image-workflow.yml
  title: Adobe Stock Search and License Image
  type: Arazzo
  url: arazzo/adobe-creative-suite-stock-search-and-license-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/arazzo/adobe-creative-suite-stock-search-and-license-video-workflow.yml
  title: Adobe Stock Search and License Video
  type: Arazzo
  url: arazzo/adobe-creative-suite-stock-search-and-license-video-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-creative-suite/json-ld/adobe-creative-suite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-creative-suite-context.jsonld
- group: docs
  href: https://artifacts.apis.io/adobe-creative-suite/json-schema/adobe-creative-suite-image-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/adobe-creative-suite-image-job-schema.json
- group: docs
  href: https://artifacts.apis.io/adobe-creative-suite/json-schema/adobe-creative-suite-firefly-generation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/adobe-creative-suite-firefly-generation-schema.json
- group: docs
  href: https://artifacts.apis.io/adobe-creative-suite/json-schema/adobe-creative-suite-stock-file-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/adobe-creative-suite-stock-file-schema.json
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.adobe.com/console/home
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.adobe.com/developer-console/docs/guides/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/developer-console/docs/
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.adobe.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adobe
- group: operate
  title: ''
  type: Community
  url: https://community.adobe.com/t5/developers/ct-p/developers
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/adobe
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
  type: ChangeLog
  url: https://developer.adobe.com/developer-console/docs/release-notes/
- group: operate
  title: ''
  type: Support
  url: https://developer.adobe.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adobe.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adobe.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adobe.com/privacy.html
created: '2024-01-01'
description: Adobe Creative Suite is a collection of professional software applications for graphic design, video editing, web development, and photography.
examples:
- key_count: 2
  name: Adobe Creative Suite Firefly Async Job Submitted Example
  slug: adobe-creative-suite-firefly-async-job-submitted-example
- key_count: 3
  name: Adobe Creative Suite Firefly Error Response Example
  slug: adobe-creative-suite-firefly-error-response-example
- key_count: 5
  name: Adobe Creative Suite Firefly Generate Similar Request Example
  slug: adobe-creative-suite-firefly-generate-similar-request-example
- key_count: 0
  name: Adobe Creative Suite Firefly Generation Example
  slug: adobe-creative-suite-firefly-generation-example
- key_count: 6
  name: Adobe Creative Suite Firefly Generation Status Example
  slug: adobe-creative-suite-firefly-generation-status-example
- key_count: 7
  name: Adobe Creative Suite Firefly Image Expand Request Example
  slug: adobe-creative-suite-firefly-image-expand-request-example
- key_count: 6
  name: Adobe Creative Suite Firefly Image Fill Request Example
  slug: adobe-creative-suite-firefly-image-fill-request-example
- key_count: 8
  name: Adobe Creative Suite Firefly Image Generate Request Example
  slug: adobe-creative-suite-firefly-image-generate-request-example
- key_count: 2
  name: Adobe Creative Suite Firefly Image Size Example
  slug: adobe-creative-suite-firefly-image-size-example
- key_count: 1
  name: Adobe Creative Suite Firefly Input Image Reference Example
  slug: adobe-creative-suite-firefly-input-image-reference-example
- key_count: 7
  name: Adobe Creative Suite Firefly Object Composite Request Example
  slug: adobe-creative-suite-firefly-object-composite-request-example
- key_count: 3
  name: Adobe Creative Suite Firefly Output Image Example
  slug: adobe-creative-suite-firefly-output-image-example
- key_count: 3
  name: Adobe Creative Suite Firefly Style Options Example
  slug: adobe-creative-suite-firefly-style-options-example
- key_count: 4
  name: Adobe Creative Suite Firefly Video Generate Request Example
  slug: adobe-creative-suite-firefly-video-generate-request-example
- key_count: 8
  name: Adobe Creative Suite Image Job Example
  slug: adobe-creative-suite-image-job-example
- key_count: 4
  name: Adobe Creative Suite Pdf Services Asset Example
  slug: adobe-creative-suite-pdf-services-asset-example
- key_count: 1
  name: Adobe Creative Suite Pdf Services Asset Reference Example
  slug: adobe-creative-suite-pdf-services-asset-reference-example
- key_count: 1
  name: Adobe Creative Suite Pdf Services Asset Upload Request Example
  slug: adobe-creative-suite-pdf-services-asset-upload-request-example
- key_count: 2
  name: Adobe Creative Suite Pdf Services Asset Upload Response Example
  slug: adobe-creative-suite-pdf-services-asset-upload-response-example
- key_count: 3
  name: Adobe Creative Suite Pdf Services Auto Tag Request Example
  slug: adobe-creative-suite-pdf-services-auto-tag-request-example
- key_count: 1
  name: Adobe Creative Suite Pdf Services Combine Pdf Request Example
  slug: adobe-creative-suite-pdf-services-combine-pdf-request-example
- key_count: 2
  name: Adobe Creative Suite Pdf Services Compress Pdf Request Example
  slug: adobe-creative-suite-pdf-services-compress-pdf-request-example
- key_count: 2
  name: Adobe Creative Suite Pdf Services Create Pdf Request Example
  slug: adobe-creative-suite-pdf-services-create-pdf-request-example
- key_count: 4
  name: Adobe Creative Suite Pdf Services Document Generation Request Example
  slug: adobe-creative-suite-pdf-services-document-generation-request-example
- key_count: 3
  name: Adobe Creative Suite Pdf Services Export Pdf Request Example
  slug: adobe-creative-suite-pdf-services-export-pdf-request-example
- key_count: 1
  name: Adobe Creative Suite Pdf Services Linearize Pdf Request Example
  slug: adobe-creative-suite-pdf-services-linearize-pdf-request-example
- key_count: 2
  name: Adobe Creative Suite Pdf Services Ocr Request Example
  slug: adobe-creative-suite-pdf-services-ocr-request-example
- key_count: 3
  name: Adobe Creative Suite Pdf Services Operation Status Example
  slug: adobe-creative-suite-pdf-services-operation-status-example
- key_count: 1
  name: Adobe Creative Suite Pdf Services Operation Submitted Example
  slug: adobe-creative-suite-pdf-services-operation-submitted-example
- key_count: 2
  name: Adobe Creative Suite Pdf Services Page Range Example
  slug: adobe-creative-suite-pdf-services-page-range-example
- key_count: 2
  name: Adobe Creative Suite Photoshop Cutout Request Example
  slug: adobe-creative-suite-photoshop-cutout-request-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Document Operations Example
  slug: adobe-creative-suite-photoshop-document-operations-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Document Operations Request Example
  slug: adobe-creative-suite-photoshop-document-operations-request-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Job Input Example
  slug: adobe-creative-suite-photoshop-job-input-example
- key_count: 6
  name: Adobe Creative Suite Photoshop Job Output Example
  slug: adobe-creative-suite-photoshop-job-output-example
- key_count: 6
  name: Adobe Creative Suite Photoshop Job Status Example
  slug: adobe-creative-suite-photoshop-job-status-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Job Submitted Example
  slug: adobe-creative-suite-photoshop-job-submitted-example
- key_count: 10
  name: Adobe Creative Suite Photoshop Layer Example
  slug: adobe-creative-suite-photoshop-layer-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Layer Manage Request Example
  slug: adobe-creative-suite-photoshop-layer-manage-request-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Mask Request Example
  slug: adobe-creative-suite-photoshop-mask-request-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Product Crop Request Example
  slug: adobe-creative-suite-photoshop-product-crop-request-example
- key_count: 4
  name: Adobe Creative Suite Photoshop Render Output Example
  slug: adobe-creative-suite-photoshop-render-output-example
- key_count: 2
  name: Adobe Creative Suite Photoshop Rendition Create Request Example
  slug: adobe-creative-suite-photoshop-rendition-create-request-example
- key_count: 2
  name: Adobe Creative Suite Photoshop Straighten Request Example
  slug: adobe-creative-suite-photoshop-straighten-request-example
- key_count: 3
  name: Adobe Creative Suite Photoshop Text Edit Request Example
  slug: adobe-creative-suite-photoshop-text-edit-request-example
- key_count: 4
  name: Adobe Creative Suite Stock Category Example
  slug: adobe-creative-suite-stock-category-example
- key_count: 2
  name: Adobe Creative Suite Stock Error Response Example
  slug: adobe-creative-suite-stock-error-response-example
- key_count: 10
  name: Adobe Creative Suite Stock File Example
  slug: adobe-creative-suite-stock-file-example
- key_count: 2
  name: Adobe Creative Suite Stock License History Result Example
  slug: adobe-creative-suite-stock-license-history-result-example
- key_count: 2
  name: Adobe Creative Suite Stock License Reference Example
  slug: adobe-creative-suite-stock-license-reference-example
- key_count: 4
  name: Adobe Creative Suite Stock License Request Example
  slug: adobe-creative-suite-stock-license-request-example
- key_count: 3
  name: Adobe Creative Suite Stock License Response Example
  slug: adobe-creative-suite-stock-license-response-example
- key_count: 2
  name: Adobe Creative Suite Stock License Stats Response Example
  slug: adobe-creative-suite-stock-license-stats-response-example
- key_count: 1
  name: Adobe Creative Suite Stock Member Profile Example
  slug: adobe-creative-suite-stock-member-profile-example
- key_count: 2
  name: Adobe Creative Suite Stock Search Result Example
  slug: adobe-creative-suite-stock-search-result-example
- key_count: 10
  name: Adobe Creative Suite Stock Stock File Example
  slug: adobe-creative-suite-stock-stock-file-example
- key_count: 1
  name: Adobe Creative Suite Stock Stock File Response Example
  slug: adobe-creative-suite-stock-stock-file-response-example
features:
- description: Photoshop and Lightroom APIs for cloud-based image editing, background removal, and rendition generation.
  name: Cloud Image Processing
- description: Adobe Firefly API for text-to-image generation, generative fill, and style transfer.
  name: Generative AI
- description: Create, convert, extract, compress, and protect PDF documents programmatically.
  name: PDF Document Services
- description: Acrobat Sign API for creating and managing electronic signature workflows.
  name: Electronic Signatures
- description: Search, preview, and license photos, vectors, and videos from Adobe Stock.
  name: Stock Asset Licensing
- description: Sync colors, styles, and design assets across Adobe applications.
  name: Creative Cloud Libraries
- description: Adobe Fonts API for web font delivery and typography management.
  name: Font Delivery
- description: Premiere Pro and After Effects scripting for video production automation.
  name: Video Editing Automation
- description: Illustrator scripting for vector artwork creation and batch processing.
  name: Vector Graphics Automation
- description: InDesign Server and scripting for document layout automation.
  name: Desktop Publishing
- description: Adobe Express Embed SDK for integrating creative editing into web apps.
  name: Embeddable Creative Tools
- description: UXP framework for building modern plugins across Creative Cloud apps.
  name: Plugin Development
finops:
- has_sources: true
  method: generated
  name: Adobe Creative Suite Finops
  primary_unit: ''
  service_category: Creative SaaS (Discontinued)
  slug: adobe-creative-suite-finops
  template: false
image: /assets/icons/adobe-creative-suite.png
json_schemas:
- name: ArtboardRequest
  property_count: 3
  slug: adobe-creative-suite-artboardrequest
- name: Asset
  property_count: 4
  slug: adobe-creative-suite-asset
- name: AssetReference
  property_count: 1
  slug: adobe-creative-suite-assetreference
- name: AssetUploadRequest
  property_count: 1
  slug: adobe-creative-suite-assetuploadrequest
- name: AssetUploadResponse
  property_count: 2
  slug: adobe-creative-suite-assetuploadresponse
- name: AsyncJobSubmitted
  property_count: 2
  slug: adobe-creative-suite-asyncjobsubmitted
- name: AutoTagRequest
  property_count: 3
  slug: adobe-creative-suite-autotagrequest
- name: Category
  property_count: 4
  slug: adobe-creative-suite-category
- name: CombinePDFRequest
  property_count: 1
  slug: adobe-creative-suite-combinepdfrequest
- name: CompressPDFRequest
  property_count: 2
  slug: adobe-creative-suite-compresspdfrequest
- name: CreatePDFRequest
  property_count: 2
  slug: adobe-creative-suite-createpdfrequest
- name: CutoutRequest
  property_count: 2
  slug: adobe-creative-suite-cutoutrequest
- name: DocumentGenerationRequest
  property_count: 4
  slug: adobe-creative-suite-documentgenerationrequest
- name: DocumentOperations
  property_count: 3
  slug: adobe-creative-suite-documentoperations
- name: DocumentOperationsRequest
  property_count: 3
  slug: adobe-creative-suite-documentoperationsrequest
- name: ErrorResponse
  property_count: 3
  slug: adobe-creative-suite-errorresponse
- name: ExportPDFRequest
  property_count: 3
  slug: adobe-creative-suite-exportpdfrequest
- name: AsyncJobSubmitted
  property_count: 2
  slug: adobe-creative-suite-firefly-async-job-submitted
- name: ErrorResponse
  property_count: 3
  slug: adobe-creative-suite-firefly-error-response
- name: GenerateSimilarRequest
  property_count: 5
  slug: adobe-creative-suite-firefly-generate-similar-request
- name: Adobe Firefly Generation Request and Response
  property_count: 0
  slug: adobe-creative-suite-firefly-generation
- name: GenerationStatus
  property_count: 6
  slug: adobe-creative-suite-firefly-generation-status
- name: ImageExpandRequest
  property_count: 7
  slug: adobe-creative-suite-firefly-image-expand-request
- name: ImageFillRequest
  property_count: 6
  slug: adobe-creative-suite-firefly-image-fill-request
- name: ImageGenerateRequest
  property_count: 8
  slug: adobe-creative-suite-firefly-image-generate-request
- name: ImageSize
  property_count: 2
  slug: adobe-creative-suite-firefly-image-size
- name: InputImageReference
  property_count: 1
  slug: adobe-creative-suite-firefly-input-image-reference
- name: ObjectCompositeRequest
  property_count: 7
  slug: adobe-creative-suite-firefly-object-composite-request
- name: OutputImage
  property_count: 3
  slug: adobe-creative-suite-firefly-output-image
- name: StyleOptions
  property_count: 3
  slug: adobe-creative-suite-firefly-style-options
- name: VideoGenerateRequest
  property_count: 4
  slug: adobe-creative-suite-firefly-video-generate-request
- name: GenerateSimilarRequest
  property_count: 5
  slug: adobe-creative-suite-generatesimilarrequest
- name: GenerationStatus
  property_count: 6
  slug: adobe-creative-suite-generationstatus
- name: Adobe Creative Suite Image Job
  property_count: 8
  slug: adobe-creative-suite-image-job
- name: ImageExpandRequest
  property_count: 7
  slug: adobe-creative-suite-imageexpandrequest
- name: ImageFillRequest
  property_count: 6
  slug: adobe-creative-suite-imagefillrequest
- name: ImageGenerateRequest
  property_count: 8
  slug: adobe-creative-suite-imagegeneraterequest
- name: ImageSize
  property_count: 2
  slug: adobe-creative-suite-imagesize
- name: InputImageReference
  property_count: 1
  slug: adobe-creative-suite-inputimagereference
- name: JobError
  property_count: 3
  slug: adobe-creative-suite-joberror
- name: JobInput
  property_count: 3
  slug: adobe-creative-suite-jobinput
- name: JobOutput
  property_count: 6
  slug: adobe-creative-suite-joboutput
- name: JobStatus
  property_count: 6
  slug: adobe-creative-suite-jobstatus
- name: JobSubmitted
  property_count: 3
  slug: adobe-creative-suite-jobsubmitted
- name: Layer
  property_count: 10
  slug: adobe-creative-suite-layer
- name: LayerManageRequest
  property_count: 3
  slug: adobe-creative-suite-layermanagerequest
- name: LicenseHistoryResult
  property_count: 2
  slug: adobe-creative-suite-licensehistoryresult
- name: LicenseReference
  property_count: 2
  slug: adobe-creative-suite-licensereference
- name: LicenseRequest
  property_count: 4
  slug: adobe-creative-suite-licenserequest
- name: LicenseResponse
  property_count: 3
  slug: adobe-creative-suite-licenseresponse
- name: LicenseStatsResponse
  property_count: 2
  slug: adobe-creative-suite-licensestatsresponse
- name: LinearizePDFRequest
  property_count: 1
  slug: adobe-creative-suite-linearizepdfrequest
- name: MaskRequest
  property_count: 3
  slug: adobe-creative-suite-maskrequest
- name: MemberProfile
  property_count: 1
  slug: adobe-creative-suite-memberprofile
- name: ObjectCompositeRequest
  property_count: 7
  slug: adobe-creative-suite-objectcompositerequest
- name: OCRRequest
  property_count: 2
  slug: adobe-creative-suite-ocrrequest
- name: OperationStatus
  property_count: 3
  slug: adobe-creative-suite-operationstatus
- name: OperationSubmitted
  property_count: 1
  slug: adobe-creative-suite-operationsubmitted
- name: OutputImage
  property_count: 3
  slug: adobe-creative-suite-outputimage
- name: PageRange
  property_count: 2
  slug: adobe-creative-suite-pagerange
- name: AssetReference
  property_count: 1
  slug: adobe-creative-suite-pdf-services-asset-reference
- name: Asset
  property_count: 4
  slug: adobe-creative-suite-pdf-services-asset
- name: AssetUploadRequest
  property_count: 1
  slug: adobe-creative-suite-pdf-services-asset-upload-request
- name: AssetUploadResponse
  property_count: 2
  slug: adobe-creative-suite-pdf-services-asset-upload-response
- name: AutoTagRequest
  property_count: 3
  slug: adobe-creative-suite-pdf-services-auto-tag-request
- name: CombinePDFRequest
  property_count: 1
  slug: adobe-creative-suite-pdf-services-combine-pdf-request
- name: CompressPDFRequest
  property_count: 2
  slug: adobe-creative-suite-pdf-services-compress-pdf-request
- name: CreatePDFRequest
  property_count: 2
  slug: adobe-creative-suite-pdf-services-create-pdf-request
- name: DocumentGenerationRequest
  property_count: 4
  slug: adobe-creative-suite-pdf-services-document-generation-request
- name: ExportPDFRequest
  property_count: 3
  slug: adobe-creative-suite-pdf-services-export-pdf-request
- name: LinearizePDFRequest
  property_count: 1
  slug: adobe-creative-suite-pdf-services-linearize-pdf-request
- name: OCRRequest
  property_count: 2
  slug: adobe-creative-suite-pdf-services-ocr-request
- name: OperationStatus
  property_count: 3
  slug: adobe-creative-suite-pdf-services-operation-status
- name: OperationSubmitted
  property_count: 1
  slug: adobe-creative-suite-pdf-services-operation-submitted
- name: PageRange
  property_count: 2
  slug: adobe-creative-suite-pdf-services-page-range
- name: CutoutRequest
  property_count: 2
  slug: adobe-creative-suite-photoshop-cutout-request
- name: DocumentOperationsRequest
  property_count: 3
  slug: adobe-creative-suite-photoshop-document-operations-request
- name: DocumentOperations
  property_count: 3
  slug: adobe-creative-suite-photoshop-document-operations
- name: JobInput
  property_count: 3
  slug: adobe-creative-suite-photoshop-job-input
- name: JobOutput
  property_count: 6
  slug: adobe-creative-suite-photoshop-job-output
- name: JobStatus
  property_count: 6
  slug: adobe-creative-suite-photoshop-job-status
- name: JobSubmitted
  property_count: 3
  slug: adobe-creative-suite-photoshop-job-submitted
- name: LayerManageRequest
  property_count: 3
  slug: adobe-creative-suite-photoshop-layer-manage-request
- name: Layer
  property_count: 10
  slug: adobe-creative-suite-photoshop-layer
- name: MaskRequest
  property_count: 3
  slug: adobe-creative-suite-photoshop-mask-request
- name: ProductCropRequest
  property_count: 3
  slug: adobe-creative-suite-photoshop-product-crop-request
- name: RenderOutput
  property_count: 4
  slug: adobe-creative-suite-photoshop-render-output
- name: RenditionCreateRequest
  property_count: 2
  slug: adobe-creative-suite-photoshop-rendition-create-request
- name: StraightenRequest
  property_count: 2
  slug: adobe-creative-suite-photoshop-straighten-request
- name: TextEditRequest
  property_count: 3
  slug: adobe-creative-suite-photoshop-text-edit-request
- name: ProductCropRequest
  property_count: 3
  slug: adobe-creative-suite-productcroprequest
- name: RenderOutput
  property_count: 4
  slug: adobe-creative-suite-renderoutput
- name: RenditionCreateRequest
  property_count: 2
  slug: adobe-creative-suite-renditioncreaterequest
- name: SearchResult
  property_count: 2
  slug: adobe-creative-suite-searchresult
- name: SmartObjectRequest
  property_count: 3
  slug: adobe-creative-suite-smartobjectrequest
- name: Category
  property_count: 4
  slug: adobe-creative-suite-stock-category
- name: ErrorResponse
  property_count: 2
  slug: adobe-creative-suite-stock-error-response
- name: Adobe Stock File
  property_count: 23
  slug: adobe-creative-suite-stock-file
- name: LicenseHistoryResult
  property_count: 2
  slug: adobe-creative-suite-stock-license-history-result
- name: LicenseReference
  property_count: 2
  slug: adobe-creative-suite-stock-license-reference
- name: LicenseRequest
  property_count: 4
  slug: adobe-creative-suite-stock-license-request
- name: LicenseResponse
  property_count: 3
  slug: adobe-creative-suite-stock-license-response
- name: LicenseStatsResponse
  property_count: 2
  slug: adobe-creative-suite-stock-license-stats-response
- name: MemberProfile
  property_count: 1
  slug: adobe-creative-suite-stock-member-profile
- name: SearchResult
  property_count: 2
  slug: adobe-creative-suite-stock-search-result
- name: StockFileResponse
  property_count: 1
  slug: adobe-creative-suite-stock-stock-file-response
- name: StockFile
  property_count: 18
  slug: adobe-creative-suite-stock-stock-file
- name: StockFile
  property_count: 18
  slug: adobe-creative-suite-stockfile
- name: StockFileResponse
  property_count: 1
  slug: adobe-creative-suite-stockfileresponse
- name: StraightenRequest
  property_count: 2
  slug: adobe-creative-suite-straightenrequest
- name: StyleOptions
  property_count: 3
  slug: adobe-creative-suite-styleoptions
- name: StylePreset
  property_count: 0
  slug: adobe-creative-suite-stylepreset
- name: TextEditRequest
  property_count: 3
  slug: adobe-creative-suite-texteditrequest
- name: VideoGenerateRequest
  property_count: 4
  slug: adobe-creative-suite-videogeneraterequest
json_structures:
- name: Adobe Creative Suite Firefly Async Job Submitted Structure
  property_count: 2
  slug: adobe-creative-suite-firefly-async-job-submitted-structure
- name: Adobe Creative Suite Firefly Error Response Structure
  property_count: 3
  slug: adobe-creative-suite-firefly-error-response-structure
- name: Adobe Creative Suite Firefly Generate Similar Request Structure
  property_count: 5
  slug: adobe-creative-suite-firefly-generate-similar-request-structure
- name: Adobe Creative Suite Firefly Generation Status Structure
  property_count: 6
  slug: adobe-creative-suite-firefly-generation-status-structure
- name: Adobe Creative Suite Firefly Generation Structure
  property_count: 0
  slug: adobe-creative-suite-firefly-generation-structure
- name: Adobe Creative Suite Firefly Image Expand Request Structure
  property_count: 7
  slug: adobe-creative-suite-firefly-image-expand-request-structure
- name: Adobe Creative Suite Firefly Image Fill Request Structure
  property_count: 6
  slug: adobe-creative-suite-firefly-image-fill-request-structure
- name: Adobe Creative Suite Firefly Image Generate Request Structure
  property_count: 8
  slug: adobe-creative-suite-firefly-image-generate-request-structure
- name: Adobe Creative Suite Firefly Image Size Structure
  property_count: 2
  slug: adobe-creative-suite-firefly-image-size-structure
- name: Adobe Creative Suite Firefly Input Image Reference Structure
  property_count: 1
  slug: adobe-creative-suite-firefly-input-image-reference-structure
- name: Adobe Creative Suite Firefly Object Composite Request Structure
  property_count: 7
  slug: adobe-creative-suite-firefly-object-composite-request-structure
- name: Adobe Creative Suite Firefly Output Image Structure
  property_count: 3
  slug: adobe-creative-suite-firefly-output-image-structure
- name: Adobe Creative Suite Firefly Style Options Structure
  property_count: 3
  slug: adobe-creative-suite-firefly-style-options-structure
- name: Adobe Creative Suite Firefly Video Generate Request Structure
  property_count: 4
  slug: adobe-creative-suite-firefly-video-generate-request-structure
- name: Adobe Creative Suite Image Job Structure
  property_count: 8
  slug: adobe-creative-suite-image-job-structure
- name: Adobe Creative Suite Pdf Services Asset Reference Structure
  property_count: 1
  slug: adobe-creative-suite-pdf-services-asset-reference-structure
- name: Adobe Creative Suite Pdf Services Asset Structure
  property_count: 4
  slug: adobe-creative-suite-pdf-services-asset-structure
- name: Adobe Creative Suite Pdf Services Asset Upload Request Structure
  property_count: 1
  slug: adobe-creative-suite-pdf-services-asset-upload-request-structure
- name: Adobe Creative Suite Pdf Services Asset Upload Response Structure
  property_count: 2
  slug: adobe-creative-suite-pdf-services-asset-upload-response-structure
- name: Adobe Creative Suite Pdf Services Auto Tag Request Structure
  property_count: 3
  slug: adobe-creative-suite-pdf-services-auto-tag-request-structure
- name: Adobe Creative Suite Pdf Services Combine Pdf Request Structure
  property_count: 1
  slug: adobe-creative-suite-pdf-services-combine-pdf-request-structure
- name: Adobe Creative Suite Pdf Services Compress Pdf Request Structure
  property_count: 2
  slug: adobe-creative-suite-pdf-services-compress-pdf-request-structure
- name: Adobe Creative Suite Pdf Services Create Pdf Request Structure
  property_count: 2
  slug: adobe-creative-suite-pdf-services-create-pdf-request-structure
- name: Adobe Creative Suite Pdf Services Document Generation Request Structure
  property_count: 4
  slug: adobe-creative-suite-pdf-services-document-generation-request-structure
- name: Adobe Creative Suite Pdf Services Export Pdf Request Structure
  property_count: 3
  slug: adobe-creative-suite-pdf-services-export-pdf-request-structure
- name: Adobe Creative Suite Pdf Services Linearize Pdf Request Structure
  property_count: 1
  slug: adobe-creative-suite-pdf-services-linearize-pdf-request-structure
- name: Adobe Creative Suite Pdf Services Ocr Request Structure
  property_count: 2
  slug: adobe-creative-suite-pdf-services-ocr-request-structure
- name: Adobe Creative Suite Pdf Services Operation Status Structure
  property_count: 3
  slug: adobe-creative-suite-pdf-services-operation-status-structure
- name: Adobe Creative Suite Pdf Services Operation Submitted Structure
  property_count: 1
  slug: adobe-creative-suite-pdf-services-operation-submitted-structure
- name: Adobe Creative Suite Pdf Services Page Range Structure
  property_count: 2
  slug: adobe-creative-suite-pdf-services-page-range-structure
- name: Adobe Creative Suite Photoshop Cutout Request Structure
  property_count: 2
  slug: adobe-creative-suite-photoshop-cutout-request-structure
- name: Adobe Creative Suite Photoshop Document Operations Request Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-document-operations-request-structure
- name: Adobe Creative Suite Photoshop Document Operations Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-document-operations-structure
- name: Adobe Creative Suite Photoshop Job Input Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-job-input-structure
- name: Adobe Creative Suite Photoshop Job Output Structure
  property_count: 6
  slug: adobe-creative-suite-photoshop-job-output-structure
- name: Adobe Creative Suite Photoshop Job Status Structure
  property_count: 6
  slug: adobe-creative-suite-photoshop-job-status-structure
- name: Adobe Creative Suite Photoshop Job Submitted Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-job-submitted-structure
- name: Adobe Creative Suite Photoshop Layer Manage Request Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-layer-manage-request-structure
- name: Adobe Creative Suite Photoshop Layer Structure
  property_count: 10
  slug: adobe-creative-suite-photoshop-layer-structure
- name: Adobe Creative Suite Photoshop Mask Request Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-mask-request-structure
- name: Adobe Creative Suite Photoshop Product Crop Request Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-product-crop-request-structure
- name: Adobe Creative Suite Photoshop Render Output Structure
  property_count: 4
  slug: adobe-creative-suite-photoshop-render-output-structure
- name: Adobe Creative Suite Photoshop Rendition Create Request Structure
  property_count: 2
  slug: adobe-creative-suite-photoshop-rendition-create-request-structure
- name: Adobe Creative Suite Photoshop Straighten Request Structure
  property_count: 2
  slug: adobe-creative-suite-photoshop-straighten-request-structure
- name: Adobe Creative Suite Photoshop Text Edit Request Structure
  property_count: 3
  slug: adobe-creative-suite-photoshop-text-edit-request-structure
- name: Adobe Creative Suite Stock Category Structure
  property_count: 4
  slug: adobe-creative-suite-stock-category-structure
- name: Adobe Creative Suite Stock Error Response Structure
  property_count: 2
  slug: adobe-creative-suite-stock-error-response-structure
- name: Adobe Creative Suite Stock File Structure
  property_count: 23
  slug: adobe-creative-suite-stock-file-structure
- name: Adobe Creative Suite Stock License History Result Structure
  property_count: 2
  slug: adobe-creative-suite-stock-license-history-result-structure
- name: Adobe Creative Suite Stock License Reference Structure
  property_count: 2
  slug: adobe-creative-suite-stock-license-reference-structure
- name: Adobe Creative Suite Stock License Request Structure
  property_count: 4
  slug: adobe-creative-suite-stock-license-request-structure
- name: Adobe Creative Suite Stock License Response Structure
  property_count: 3
  slug: adobe-creative-suite-stock-license-response-structure
- name: Adobe Creative Suite Stock License Stats Response Structure
  property_count: 2
  slug: adobe-creative-suite-stock-license-stats-response-structure
- name: Adobe Creative Suite Stock Member Profile Structure
  property_count: 1
  slug: adobe-creative-suite-stock-member-profile-structure
- name: Adobe Creative Suite Stock Search Result Structure
  property_count: 2
  slug: adobe-creative-suite-stock-search-result-structure
- name: Adobe Creative Suite Stock Stock File Response Structure
  property_count: 1
  slug: adobe-creative-suite-stock-stock-file-response-structure
- name: Adobe Creative Suite Stock Stock File Structure
  property_count: 18
  slug: adobe-creative-suite-stock-stock-file-structure
- name: Adobe Creative Suite Structure
  property_count: 0
  slug: adobe-creative-suite-structure
jsonld:
- class_count: 56
  name: Adobe Creative Suite Context
  property_count: 99
  slug: adobe-creative-suite-context
layout: provider
modified: '2026-05-19'
name: Adobe Creative Suite
nav: Providers
network: true
overview: 'Adobe Creative Suite publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Accessibility API, Artboard API, Assets API, and 35 more. Tagged areas include Creative, Design, Graphics, Photography, and Video.


  The Adobe Creative Suite catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Adobe Creative Suite''s developer surface includes authentication, developer portal, signup flow, getting-started guide, documentation, engineering blog, Stack Overflow tag, and 44 more developer resources.'
plans:
- name: Adobe Creative Suite Plans Pricing
  plan_count: 1
  slug: adobe-creative-suite-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Adobe Creative Suite Rate Limits
  slug: adobe-creative-suite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Adobe Creative Suite — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: adobe-creative-suite-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Adobe Creative Suite API Rules
  rule_count: 22
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 7
  slug: adobe-creative-suite-spectral-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.5
    catalog_earned_first_party: 0.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 76.4
    developer_ergonomics: 64.0
    discoverability: 69.6
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/adobe-creative-suite/adobe-creative-suite-2026-06-20T164857.png
security:
- kind: authentication
  name: Adobe Creative Suite Authentication
  slug: adobe-creative-suite-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Adobe Creative Suite Domain Security
  slug: adobe-creative-suite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Creative Suite Vulnerability Disclosure
  slug: adobe-creative-suite-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: adobe-creative-suite
solutions:
- description: Complete suite of 20+ creative applications with API access.
  name: Adobe Creative Cloud
- description: Generative AI APIs combining Firefly, Photoshop, and Lightroom.
  name: Adobe Firefly Services
- description: PDF Services, Document Generation, and Acrobat Sign APIs.
  name: Adobe Acrobat Services
- description: Embeddable creative tools with quick actions and templates.
  name: Adobe Express
tags:
- Creative
- Design
- Graphics
- Photography
- Video
use_cases:
- description: Automate background removal, cropping, and enhancement for e-commerce.
  name: Product Photography Automation
- description: Generate personalized visual content using Firefly and template automation.
  name: Content Personalization at Scale
- description: PDF creation, conversion, signing, and archiving workflows.
  name: Document Workflow Automation
- description: Centralize brand assets in Creative Cloud Libraries for consistent usage.
  name: Brand Asset Management
- description: Automate video editing, rendering, and export with Premiere Pro APIs.
  name: Video Production Pipeline
- description: Automate layout, typesetting, and print-ready output with InDesign.
  name: Print Production
- description: Generate icon sets, components, and design tokens from data.
  name: Design System Generation
- description: Export optimized SVGs, images, and fonts for web applications.
  name: Web Asset Pipeline
website: https://www.adobe.com/
---
