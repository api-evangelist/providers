---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: convertfilefast-com Agentic Access
  operation_count: 69
  slug: convertfilefast-com-agentic-access
  summary_line: 69 operations · 65 acting
api_count: 1
apis:
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Billing API from convertfilefast-com — 5 operation(s) for billing.
  name: convertfilefast-com Billing API
  phrasing_intents:
  - id: get_billing_status_v2_billing_status_get
    intent: Check my plan and credits
    question: Which plan am I on and how many credits do I have left?
  - id: create_subscription_checkout_v2_billing_checkout_subscription_post
    intent: Subscribe to a plan
    question: How do I sign up for a paid plan?
  - id: create_credit_checkout_v2_billing_checkout_credits_post
    intent: Buy a credit pack
    question: How do I buy more credits?
  - id: create_billing_portal_link_v2_billing_portal_post
    intent: Open the billing portal
    question: How do I manage my subscription and payment methods myself?
  - id: get_auto_recharge_status_v2_billing_auto_recharge_get
    intent: Check auto recharge settings
    question: Is auto recharge turned on and what triggered my last recharge attempt?
  - id: update_auto_recharge_settings_v2_billing_auto_recharge_post
    intent: Turn auto recharge on or off
    question: How do I stop auto recharge from topping up my credits?
  phrasing_ops: 6
  slug: convertfilefast-com-billing-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Conversion API from convertfilefast-com — 2 operation(s) for conversion.
  name: convertfilefast-com Conversion API
  phrasing_intents:
  - id: convert_file_v1_convert_post
    intent: Convert an uploaded file to PDF
    question: How do I convert an Excel, Word or PowerPoint file to PDF?
  - id: convert_from_url_v1_convert_from_url_post
    intent: Convert a file from a URL to PDF
    question: Can I convert a Word document hosted on a public URL to PDF?
  phrasing_ops: 2
  slug: convertfilefast-com-conversion-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Data Conversion API from convertfilefast-com — 4 operation(s) for data conversion.
  name: convertfilefast-com Data Conversion API
  phrasing_intents:
  - id: json_to_csv_v2_convert_json_to_csv_post
    intent: Convert a JSON array to CSV
    question: How do I turn a JSON array of objects into a CSV file?
  - id: csv_to_json_endpoint_v2_convert_csv_to_json_post
    intent: Convert a CSV file to JSON
    question: How do I convert a CSV file into a JSON array of objects?
  - id: csv_to_xlsx_endpoint_v2_convert_csv_to_xlsx_post
    intent: Convert a CSV file to an Excel workbook
    question: How do I turn a CSV file into an Excel XLSX workbook?
  - id: xlsx_to_csv_endpoint_v2_convert_xlsx_to_csv_post
    intent: Convert an Excel workbook to CSV
    question: How do I export an Excel workbook to CSV?
  phrasing_ops: 4
  slug: convertfilefast-com-data-conversion-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Documents to PDF API from convertfilefast-com — 10 operation(s) for documents to pdf.
  name: convertfilefast-com Documents to PDF API
  phrasing_intents:
  - id: docx_to_pdf_v2_convert_docx_to_pdf_post
    intent: Convert a Word document to PDF
    question: How do I turn a Word document into a PDF?
  - id: docx_to_txt_v2_convert_docx_to_txt_post
    intent: Extract text from a Word document
    question: How do I pull the plain text out of a Word document?
  - id: xlsx_to_pdf_v2_convert_xlsx_to_pdf_post
    intent: Convert an Excel spreadsheet to PDF
    question: How do I convert an Excel file to PDF?
  - id: pptx_to_pdf_v2_convert_pptx_to_pdf_post
    intent: Convert a PowerPoint presentation to PDF
    question: How do I turn a PowerPoint presentation into a PDF?
  - id: ppt_to_pdf_v2_convert_ppt_to_pdf_post
    intent: Convert a legacy PowerPoint file to PDF
    question: How do I convert an older PPT file to PDF?
  - id: doc_to_pdf_v2_convert_doc_to_pdf_post
    intent: Convert a legacy Word document to PDF
    question: How do I convert an older .doc Word file to PDF?
  - id: rtf_to_pdf_v2_convert_rtf_to_pdf_post
    intent: Convert a Rich Text Format file to PDF
    question: How do I convert an RTF file to PDF?
  - id: odt_to_pdf_v2_convert_odt_to_pdf_post
    intent: Convert an OpenDocument Text file to PDF
    question: How do I convert an ODT file to PDF?
  phrasing_ops: 10
  slug: convertfilefast-com-documents-to-pdf-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Documents to Text API from convertfilefast-com — 1 operation(s) for documents to text.
  name: convertfilefast-com Documents to Text API
  phrasing_intents:
  - id: docx_to_txt_v2_convert_docx_to_txt_post
    intent: Convert a DOCX file to plain text
    question: How do I extract plain text from a Word document?
  phrasing_ops: 1
  slug: convertfilefast-com-documents-to-text-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Feedback API from convertfilefast-com — 1 operation(s) for feedback.
  name: convertfilefast-com Feedback API
  phrasing_intents:
  - id: submit_feedback_v2_feedback_post
    intent: Report a bug or quality issue
    question: How do I report a bug in the file conversion service?
  phrasing_ops: 1
  slug: convertfilefast-com-feedback-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Health API from convertfilefast-com — 1 operation(s) for health.
  name: convertfilefast-com Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the ConvertFileFast service up?
  phrasing_ops: 1
  slug: convertfilefast-com-health-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The HTML to PDF API from convertfilefast-com — 3 operation(s) for html to pdf.
  name: convertfilefast-com HTML to PDF API
  phrasing_intents:
  - id: html_to_pdf_v2_convert_html_to_pdf_post
    intent: Convert HTML to PDF
    question: How do I turn a web page rendered as HTML into a PDF?
  - id: markdown_to_pdf_v2_convert_markdown_to_pdf_post
    intent: Convert Markdown to PDF
    question: How do I convert a Markdown document to PDF?
  - id: url_to_pdf_v2_convert_url_to_pdf_post
    intent: Convert a web page URL to PDF
    question: How do I capture a live web page as a PDF?
  phrasing_ops: 3
  slug: convertfilefast-com-html-to-pdf-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Image Conversion API from convertfilefast-com — 16 operation(s) for image conversion.
  name: convertfilefast-com Image Conversion API
  phrasing_intents:
  - id: jpg_to_png_v2_convert_jpg_to_png_post
    intent: Convert a JPG to PNG
    question: How do I turn a JPEG image into a PNG?
  - id: png_to_jpg_v2_convert_png_to_jpg_post
    intent: Convert a PNG image to JPG
    question: Can I turn a PNG screenshot into a JPG file?
  - id: heic_to_jpg_v2_convert_heic_to_jpg_post
    intent: Convert HEIC to JPG
    question: How do I convert HEIC photos from an iPhone to JPG?
  - id: heic_to_png_v2_convert_heic_to_png_post
    intent: Convert HEIC to PNG
    question: How do I turn HEIC photos into PNGs?
  - id: webp_to_jpg_v2_convert_webp_to_jpg_post
    intent: Convert WebP to JPG
    question: How do I convert WebP images to JPG?
  - id: webp_to_png_v2_convert_webp_to_png_post
    intent: Convert WebP to PNG
    question: How do I turn WebP images into PNGs?
  - id: avif_to_jpg_v2_convert_avif_to_jpg_post
    intent: Convert AVIF to JPG
    question: How do I convert AVIF images to JPG?
  - id: avif_to_png_v2_convert_avif_to_png_post
    intent: Convert AVIF to PNG
    question: How do I turn AVIF images into PNGs?
  phrasing_ops: 16
  slug: convertfilefast-com-image-conversion-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Image Operations API from convertfilefast-com — 2 operation(s) for image operations.
  name: convertfilefast-com Image Operations API
  phrasing_intents:
  - id: resize_image_v2_image_resize_post
    intent: Resize an image to a width and height
    question: How do I resize an image to fit a specific width and height?
  - id: compress_image_v2_image_compress_post
    intent: Compress an image to reduce file size
    question: How do I shrink an image's file size without changing its dimensions?
  phrasing_ops: 2
  slug: convertfilefast-com-image-operations-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Images to PDF API from convertfilefast-com — 9 operation(s) for images to pdf.
  name: convertfilefast-com Images to PDF API
  phrasing_intents:
  - id: jpg_to_pdf_v2_convert_jpg_to_pdf_post
    intent: Convert a JPG to PDF
    question: How do I turn a JPG image into a PDF?
  - id: png_to_pdf_v2_convert_png_to_pdf_post
    intent: Convert a PNG to PDF
    question: How do I convert a PNG image into a PDF?
  - id: heic_to_pdf_v2_convert_heic_to_pdf_post
    intent: Convert a HEIC image to PDF
    question: How do I convert a HEIC photo into a PDF?
  - id: webp_to_pdf_v2_convert_webp_to_pdf_post
    intent: Convert a WebP image to PDF
    question: How do I turn a WebP image into a PDF?
  - id: avif_to_pdf_v2_convert_avif_to_pdf_post
    intent: Convert an AVIF image to PDF
    question: How do I convert an AVIF image into a PDF?
  - id: svg_to_pdf_v2_convert_svg_to_pdf_post
    intent: Convert an SVG to PDF
    question: How do I turn an SVG vector graphic into a PDF?
  - id: bmp_to_pdf_v2_convert_bmp_to_pdf_post
    intent: Convert a BMP image to PDF
    question: How do I convert a BMP image into a PDF?
  - id: tiff_to_pdf_v2_convert_tiff_to_pdf_post
    intent: Convert a TIFF image to PDF
    question: How do I convert a TIFF image into a PDF?
  phrasing_ops: 9
  slug: convertfilefast-com-images-to-pdf-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The Information API from convertfilefast-com — 1 operation(s) for information.
  name: convertfilefast-com Information API
  phrasing_intents:
  - id: api_info_v1_info_get
    intent: Get supported formats and limits
    question: Which file formats can I convert to PDF?
  phrasing_ops: 1
  slug: convertfilefast-com-information-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The PDF Operations API from convertfilefast-com — 7 operation(s) for pdf operations.
  name: convertfilefast-com PDF Operations API
  phrasing_intents:
  - id: merge_pdfs_v2_pdf_merge_post
    intent: Merge several PDFs into one
    question: How do I combine multiple PDF files into a single PDF?
  - id: split_pdf_v2_pdf_split_post
    intent: Split a PDF into individual pages
    question: How do I extract specific pages from a PDF as separate files?
  - id: compress_pdf_v2_pdf_compress_post
    intent: Compress a PDF to reduce its size
    question: How do I shrink a large PDF file?
  - id: rotate_pdf_v2_pdf_rotate_post
    intent: Rotate pages in a PDF
    question: How do I rotate every page in a PDF by 90 degrees?
  - id: protect_pdf_v2_pdf_protect_post
    intent: Password-protect a PDF
    question: How do I add a password to protect a PDF?
  - id: unlock_pdf_v2_pdf_unlock_post
    intent: Remove password protection from a PDF
    question: How do I unlock a password-protected PDF?
  - id: extract_text_from_pdf_v2_pdf_extract_text_post
    intent: Extract text and tables from a PDF
    question: How do I pull the text out of a scanned PDF?
  phrasing_ops: 7
  slug: convertfilefast-com-pdf-operations-api
- baseURL: https://api.convertfilefast.com
  baseurl_source: declared
  description: The PDF to Others API from convertfilefast-com — 6 operation(s) for pdf to others.
  name: convertfilefast-com PDF to Others API
  phrasing_intents:
  - id: pdf_to_jpg_v2_convert_pdf_to_jpg_post
    intent: Convert a PDF to JPEG images
    question: How do I turn a PDF page into a JPEG image?
  - id: pdf_to_png_v2_convert_pdf_to_png_post
    intent: Convert a PDF to PNG images
    question: Can I convert a PDF into PNG images instead of JPG?
  - id: pdf_to_txt_v2_convert_pdf_to_txt_post
    intent: Extract text from a PDF
    question: How do I pull plain text out of a scanned PDF?
  - id: pdf_to_docx_v2_convert_pdf_to_docx_post
    intent: Convert a PDF to a Word DOCX document
    question: Can I turn a PDF into an editable Word document?
  - id: pdf_to_xlsx_v2_convert_pdf_to_xlsx_post
    intent: Extract PDF tables into an Excel workbook
    question: How do I turn the tables in a PDF into an Excel spreadsheet?
  - id: pdf_to_csv_v2_convert_pdf_to_csv_post
    intent: Extract PDF tables into a CSV file
    question: Can I export the tables from a PDF as CSV?
  phrasing_ops: 6
  slug: convertfilefast-com-pdf-to-others-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/convertfilefast-com/capabilities/convertfilefast-com-capability-edges.yml
  title: convertfilefast-com Business Capability Map
  type: CapabilityMap
  url: capabilities/convertfilefast-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/convertfilefast-com/agentic-access/convertfilefast-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convertfilefast-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/rules/convertfilefast-com-rules.yml
  title: ''
  type: Spectral
  url: rules/convertfilefast-com-rules.yml
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/json-ld/convertfilefast-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convertfilefast-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/vocabulary/convertfilefast-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convertfilefast-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/convertfilefast-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/data-model/convertfilefast-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/convertfilefast-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/conventions/convertfilefast-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convertfilefast-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convertfilefast-com/authentication/convertfilefast-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convertfilefast-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/errors/convertfilefast-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convertfilefast-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/convertfilefast-com/conformance/convertfilefast-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convertfilefast-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convertfilefast-com/llms/convertfilefast-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convertfilefast-com-llms.txt
- group: build
  href: https://artifacts.apis.io/convertfilefast-com/mcp/convertfilefast-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/convertfilefast-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/convertfilefast-com/mcp/convertfilefast-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convertfilefast-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/convertfilefast-com/well-known/convertfilefast-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convertfilefast-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/convertfilefast-com/hosts/convertfilefast-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convertfilefast-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/convertfilefast-com/vendors/convertfilefast-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convertfilefast-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/convertfilefast-com/packages/convertfilefast-com-packages.yml
  title: ''
  type: SDKs
  url: packages/convertfilefast-com-packages.yml
- group: build
  href: https://artifacts.apis.io/convertfilefast-com/packages/convertfilefast-com-packages.yml
  title: ''
  type: Packages
  url: packages/convertfilefast-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.convertfilefast.com/login
- group: auth
  href: https://artifacts.apis.io/convertfilefast-com/security/convertfilefast-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convertfilefast-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convertfilefast.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.convertfilefast.com/en/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.convertfilefast.com/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.convertfilefast.com/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.convertfilefast.com/en/docs
- group: operate
  title: ''
  type: Support
  url: https://www.convertfilefast.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.convertfilefast.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convertfilefast.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convertfilefast.com/privacy
- group: commercial
  href: https://artifacts.apis.io/convertfilefast-com/terms/convertfilefast-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convertfilefast-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convertfilefast-com/privacy/convertfilefast-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convertfilefast-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convertfilefast-com/eligibility/convertfilefast-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convertfilefast-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/convertfilefast-com/data-license/convertfilefast-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convertfilefast-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://convertfilefast.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Convert File Fast provides a RESTful API that enables developers to convert a wide variety of file formats—including documents, spreadsheets, presentations, images, and PDFs—into other formats quickly and reliably. Supporting over 60 conversion types, the service offers high performance with average conversion times under two seconds, a free tier with 10 conversions per month, and scalable pricing for higher volumes. The platform is built for easy integration via standard HTTP requests and includes comprehensive documentation, SDKs, and a native MCP server for AI agents.
image: https://www.convertfilefast.com/logo.png
json_schemas:
- name: AutoRechargeUpdateRequest
  property_count: 2
  slug: convertfilefast-com-auto-recharge-update-request
- name: Body_avif_to_pdf_v2_convert_avif_to_pdf_post
  property_count: 3
  slug: convertfilefast-com-body-avif-to-pdf-v2-convert-avif-to-pdf-post
- name: Body_bmp_to_pdf_v2_convert_bmp_to_pdf_post
  property_count: 3
  slug: convertfilefast-com-body-bmp-to-pdf-v2-convert-bmp-to-pdf-post
- name: Body_compress_image_v2_image_compress_post
  property_count: 6
  slug: convertfilefast-com-body-compress-image-v2-image-compress-post
- name: Body_convert_file_v1_convert_post
  property_count: 1
  slug: convertfilefast-com-body-convert-file-v1-convert-post
- name: Body_csv_to_json_endpoint_v2_convert_csv_to_json_post
  property_count: 3
  slug: convertfilefast-com-body-csv-to-json-endpoint-v2-convert-csv-to-json-post
- name: Body_csv_to_pdf_v2_convert_csv_to_pdf_post
  property_count: 2
  slug: convertfilefast-com-body-csv-to-pdf-v2-convert-csv-to-pdf-post
- name: Body_csv_to_xlsx_endpoint_v2_convert_csv_to_xlsx_post
  property_count: 2
  slug: convertfilefast-com-body-csv-to-xlsx-endpoint-v2-convert-csv-to-xlsx-post
- name: Body_doc_to_pdf_v2_convert_doc_to_pdf_post
  property_count: 2
  slug: convertfilefast-com-body-doc-to-pdf-v2-convert-doc-to-pdf-post
- name: Body_docx_to_pdf_v2_convert_docx_to_pdf_post
  property_count: 2
  slug: convertfilefast-com-body-docx-to-pdf-v2-convert-docx-to-pdf-post
- name: Body_docx_to_txt_v2_convert_docx_to_txt_post
  property_count: 2
  slug: convertfilefast-com-body-docx-to-txt-v2-convert-docx-to-txt-post
- name: Body_extract_text_from_pdf_v2_pdf_extract_text_post
  property_count: 4
  slug: convertfilefast-com-body-extract-text-from-pdf-v2-pdf-extract-text-post
- name: Body_heic_to_jpg_v2_convert_heic_to_jpg_post
  property_count: 3
  slug: convertfilefast-com-body-heic-to-jpg-v2-convert-heic-to-jpg-post
- name: Body_heic_to_pdf_v2_convert_heic_to_pdf_post
  property_count: 3
  slug: convertfilefast-com-body-heic-to-pdf-v2-convert-heic-to-pdf-post
- name: Body_heic_to_png_v2_convert_heic_to_png_post
  property_count: 3
  slug: convertfilefast-com-body-heic-to-png-v2-convert-heic-to-png-post
- name: Body_jpg_to_pdf_v2_convert_jpg_to_pdf_post
  property_count: 3
  slug: convertfilefast-com-body-jpg-to-pdf-v2-convert-jpg-to-pdf-post
- name: Body_jpg_to_png_v2_convert_jpg_to_png_post
  property_count: 3
  slug: convertfilefast-com-body-jpg-to-png-v2-convert-jpg-to-png-post
- name: Body_jpg_to_webp_v2_convert_jpg_to_webp_post
  property_count: 3
  slug: convertfilefast-com-body-jpg-to-webp-v2-convert-jpg-to-webp-post
- name: Body_json_to_csv_v2_convert_json_to_csv_post
  property_count: 3
  slug: convertfilefast-com-body-json-to-csv-v2-convert-json-to-csv-post
- name: Body_pdf_to_jpg_v2_convert_pdf_to_jpg_post
  property_count: 5
  slug: convertfilefast-com-body-pdf-to-jpg-v2-convert-pdf-to-jpg-post
- name: Body_pdf_to_png_v2_convert_pdf_to_png_post
  property_count: 5
  slug: convertfilefast-com-body-pdf-to-png-v2-convert-pdf-to-png-post
- name: Body_pptx_to_pdf_v2_convert_pptx_to_pdf_post
  property_count: 2
  slug: convertfilefast-com-body-pptx-to-pdf-v2-convert-pptx-to-pdf-post
- name: Body_resize_image_v2_image_resize_post
  property_count: 6
  slug: convertfilefast-com-body-resize-image-v2-image-resize-post
- name: Body_submit_feedback_v2_feedback_post
  property_count: 4
  slug: convertfilefast-com-body-submit-feedback-v2-feedback-post
- name: Body_tiff_to_jpg_v2_convert_tiff_to_jpg_post
  property_count: 3
  slug: convertfilefast-com-body-tiff-to-jpg-v2-convert-tiff-to-jpg-post
- name: Body_tiff_to_pdf_v2_convert_tiff_to_pdf_post
  property_count: 3
  slug: convertfilefast-com-body-tiff-to-pdf-v2-convert-tiff-to-pdf-post
- name: Body_tiff_to_png_v2_convert_tiff_to_png_post
  property_count: 3
  slug: convertfilefast-com-body-tiff-to-png-v2-convert-tiff-to-png-post
- name: Body_webp_to_pdf_v2_convert_webp_to_pdf_post
  property_count: 3
  slug: convertfilefast-com-body-webp-to-pdf-v2-convert-webp-to-pdf-post
- name: Body_xlsx_to_csv_endpoint_v2_convert_xlsx_to_csv_post
  property_count: 3
  slug: convertfilefast-com-body-xlsx-to-csv-endpoint-v2-convert-xlsx-to-csv-post
- name: Body_xlsx_to_pdf_v2_convert_xlsx_to_pdf_post
  property_count: 2
  slug: convertfilefast-com-body-xlsx-to-pdf-v2-convert-xlsx-to-pdf-post
- name: ConvertFromUrlRequest
  property_count: 1
  slug: convertfilefast-com-convert-from-url-request
- name: CreditCheckoutRequest
  property_count: 2
  slug: convertfilefast-com-credit-checkout-request
- name: SubscriptionCheckoutRequest
  property_count: 3
  slug: convertfilefast-com-subscription-checkout-request
jsonld:
- class_count: 62
  name: Convertfilefast Com Context
  property_count: 34
  slug: convertfilefast-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.convertfilefast.com requiring an API key.
  name: convertfilefast-com MCP Server
  slug: convertfilefast-com-mcp-yml
modified: '2026-10-30'
name: convertfilefast-com
nav: Providers
network: true
overview: 'convertfilefast-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Billing API, Conversion API, Data Conversion API, and 11 more. Tagged areas include Company, File Conversion, PDF, and Developer Tools.


  The convertfilefast-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  convertfilefast-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: convertfilefast-com API Rules
  rule_count: 17
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 5
  slug: convertfilefast-com-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.15
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/convertfilefast-com/convertfilefast-com-2026-11-03T125236.png
security:
- kind: authentication
  name: convertfilefast-com Authentication
  slug: convertfilefast-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: convertfilefast-com Domain Security
  slug: convertfilefast-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: convert-file
  slug: convertfilefast-com-convert_file
  url: https://artifacts.apis.io/convertfilefast-com/skills/convertfilefast-com-convert_file.md
slug: convertfilefast-com
tags:
- Company
- File Conversion
- PDF
- Developer Tools
website: https://convertfilefast.com/
---
