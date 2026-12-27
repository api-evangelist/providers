---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted MCP server exposing thirds.ai tools (create_brand_kit, create_template, edit_template, publish_template, render, create_batch, get_status, and more) over Streamable HTTP with bearer-token auth.
  name: thirds.ai MCP Server
  slug: thirdsai-mcp-server
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Batches API from thirds.ai — 5 operation(s) for batches.
  name: thirds.ai Batches API
  phrasing_intents:
  - id: createBatch
    intent: Render a batch of branded files
    question: How do I render a saved template once for each row of data?
  - id: getBatch
    intent: Check a render batch's status
    question: Has my render batch finished?
  - id: retryBatch
    intent: Retry rows in a render batch
    question: How do I re-render the rows that failed or were cancelled in a batch?
  - id: cancelBatch
    intent: Cancel rows in a render batch
    question: How do I stop a render batch's pending rows?
  - id: getBatchArchive
    intent: Download a render batch's succeeded files
    question: Where do I download the ZIP of the files that succeeded in my batch?
  phrasing_ops: 5
  slug: thirds-ai-batches-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Brand Kits API from thirds.ai — 4 operation(s) for brand kits.
  name: thirds.ai Brand Kits API
  phrasing_intents:
  - id: createBrandKit
    intent: Create a brand kit
    question: How do I create a new brand kit?
  - id: listBrandKits
    intent: List brand kits
    question: Which brand kits does my account have?
  - id: getBrandKit
    intent: Get a brand kit
    question: What colours and tone guidance does a brand kit have?
  - id: updateBrandKit
    intent: Update a brand kit
    question: Can I change the colours of an existing brand kit?
  - id: archiveBrandKit
    intent: Archive a brand kit
    question: How do I archive a brand kit?
  - id: createBrandAsset
    intent: Add a logo or font to a brand kit
    question: How do I upload a logo to a brand kit?
  - id: readBrandAsset
    intent: Read a brand kit's logo or font
    question: Can I download the current logo of a brand kit?
  - id: replaceBrandAsset
    intent: Replace a brand kit's logo or font
    question: How do I replace a logo in a brand kit?
  phrasing_ops: 8
  slug: thirds-ai-brand-kits-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Carousels API from thirds.ai — 4 operation(s) for carousels.
  name: thirds.ai Carousels API
  phrasing_intents:
  - id: createCarousel
    intent: Render a carousel from a template
    question: How do I turn a saved template into a set of images?
  - id: getCarousel
    intent: Check a carousel's status
    question: Has my carousel finished rendering?
  - id: retryCarousel
    intent: Retry failed carousel pages
    question: Can I re-run the pages of a carousel that failed?
  - id: getCarouselArchive
    intent: Download a carousel's ZIP archive
    question: How do I download the finished carousel pages as a ZIP?
  phrasing_ops: 4
  slug: thirds-ai-carousels-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Downloads API from thirds.ai — 1 operation(s) for downloads.
  name: thirds.ai Downloads API
  phrasing_intents:
  - id: getDownload
    intent: Download a finished PDF or image
    question: How do I download the PDF or image a signed link produces?
  phrasing_ops: 1
  slug: thirds-ai-downloads-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Image API from thirds.ai — 2 operation(s) for image.
  name: thirds.ai Image API
  phrasing_intents:
  - id: createImage
    intent: Render a static image from HTML
    question: How do I turn HTML into a PNG or JPEG image?
  - id: listImageHistory
    intent: List image jobs
    question: Which image jobs has my account created recently?
  - id: getImage
    intent: Check a static image's status
    question: Has my rendered image finished yet?
  - id: deleteImage
    intent: Delete an image file or failed render
    question: How do I remove a failed image render from history?
  phrasing_ops: 4
  slug: thirds-ai-image-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Image Assets API from thirds.ai — 3 operation(s) for image assets.
  name: thirds.ai Image Assets API
  phrasing_intents:
  - id: previewImageUrl
    intent: Preview an image from a URL
    question: How do I check what an image at a public URL looks like before using it?
  - id: uploadImage
    intent: Upload a private image asset
    question: How do I store a private PNG or JPEG for use in templates?
  - id: readImageContent
    intent: Download an owned image asset
    question: How do I retrieve the bytes of an image I uploaded?
  phrasing_ops: 3
  slug: thirds-ai-image-assets-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Image Packs API from thirds.ai — 4 operation(s) for image packs.
  name: thirds.ai Image Packs API
  phrasing_intents:
  - id: createImagePack
    intent: Render a template version at sizes
    question: How do I render a saved template version at several sizes?
  - id: getImagePack
    intent: Check an image pack's status
    question: Has my image pack finished rendering?
  - id: retryImagePack
    intent: Retry failed image pack members
    question: How do I re-run the sizes that failed in an image pack?
  - id: getImagePackArchive
    intent: Download an image pack's ZIP
    question: How do I download the ZIP of an image pack?
  phrasing_ops: 4
  slug: thirds-ai-image-packs-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Keys API from thirds.ai — 2 operation(s) for keys.
  name: thirds.ai Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I get a new API key for my account?
  - id: listApiKeys
    intent: List API keys
    question: Which API keys does my account have?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I disable an API key I no longer use?
  - id: updateApiKey
    intent: Set an API key's overage cap
    question: Can I cap how many overage credits a key can use each month?
  phrasing_ops: 4
  slug: thirds-ai-keys-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Me API from thirds.ai — 1 operation(s) for me.
  name: thirds.ai Me API
  phrasing_intents:
  - id: requestAccountEmail
    intent: Add an email to an account
    question: How do I add a new email to my account?
  phrasing_ops: 1
  slug: thirds-ai-me-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from thirds.ai — 1 operation(s) for openapi.json.
  name: thirds.ai Openapi.json API
  phrasing_intents:
  - id: getOpenApiDocument
    intent: Get the API contract as OpenAPI JSON
    question: Where can I download the OpenAPI document for the thirds.ai API?
  phrasing_ops: 1
  slug: thirds-ai-openapi-json-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Pdf API from thirds.ai — 2 operation(s) for pdf.
  name: thirds.ai PDF API
  phrasing_intents:
  - id: createPdf
    intent: Render a PDF from HTML or a template
    question: How do I generate a branded PDF from raw HTML?
  - id: listPdfHistory
    intent: List PDF render jobs
    question: Which PDFs has my account rendered recently?
  - id: getPdf
    intent: Check a PDF render job's status
    question: Has my PDF render finished yet?
  - id: deletePdf
    intent: Delete a PDF file or failed render
    question: How do I remove a finished PDF from storage?
  phrasing_ops: 4
  slug: thirds-ai-pdf-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Public Stats API from thirds.ai — 1 operation(s) for public stats.
  name: thirds.ai Public Stats API
  phrasing_intents:
  - id: getPublicStats
    intent: Read the public uptime and usage stats
    question: How many successful files and playground runs has thirds-ai had?
  phrasing_ops: 1
  slug: thirds-ai-public-stats-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Template Builds API from thirds.ai — 7 operation(s) for template builds.
  name: thirds.ai Template Builds API
  phrasing_intents:
  - id: createTemplateBuild
    intent: Start a template build
    question: How do I turn a brand kit and input into a template conversation?
  - id: getTemplateBuild
    intent: Get a template build
    question: What is the status of a template build?
  - id: listTemplateMessages
    intent: List a template build's messages
    question: What messages has my template build generated?
  - id: editTemplateBuild
    intent: Edit a template build
    question: How do I change the working template in a build?
  - id: getTemplateBuildDraft
    intent: Get a template build's draft
    question: What is the current working draft of my template build?
  - id: getTemplateMessageDraft
    intent: Get a completed message draft
    question: What did a completed message in my template build produce?
  - id: cancelTemplateMessage
    intent: Cancel a pending template message
    question: How do I cancel a pending message in a template build?
  - id: publishTemplateBuild
    intent: Publish a template build
    question: How do I save the current working template as a version?
  phrasing_ops: 8
  slug: thirds-ai-template-builds-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Templates API from thirds.ai — 6 operation(s) for templates.
  name: thirds.ai Templates API
  phrasing_intents:
  - id: createTemplate
    intent: Create a saved template
    question: How do I save a new template from an HTML source?
  - id: listTemplates
    intent: List saved templates
    question: Which saved templates do I have in my account?
  - id: previewTemplate
    intent: Preview a template with data
    question: Can I see how a template renders with my data before saving it?
  - id: adaptTemplate
    intent: Adapt HTML to many canvas sizes
    question: How do I make one HTML source fit several canvas sizes?
  - id: getTemplate
    intent: Get a saved template
    question: What source and schema does a saved template have?
  - id: renameTemplate
    intent: Rename a saved template
    question: Can I rename a saved template?
  - id: archiveTemplate
    intent: Archive a saved template
    question: How do I archive a template I no longer use?
  - id: createTemplateVersion
    intent: Publish a new version of a template
    question: How do I edit a template by publishing a new version?
  phrasing_ops: 10
  slug: thirds-ai-templates-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Testimonials API from thirds.ai — 1 operation(s) for testimonials.
  name: thirds.ai Testimonials API
  phrasing_intents:
  - id: submitTestimonial
    intent: Submit a testimonial for review
    question: Can a visitor submit a testimonial for the owner to review?
  phrasing_ops: 1
  slug: thirds-ai-testimonials-api
- baseURL: https://thirds.ai/v1
  baseurl_source: declared
  description: The Webhooks API from thirds.ai — 8 operation(s) for webhooks.
  name: thirds.ai Webhooks API
  phrasing_intents:
  - id: testWebhook
    intent: Send a test event to a webhook
    question: How do I check that a webhook destination will receive render.succeeded events?
  - id: listWebhookDeliveries
    intent: List recent webhook attempts
    question: Which attempts have been made to deliver to a webhook?
  - id: createWebhook
    intent: Register a webhook destination
    question: How do I get render events sent to my own HTTPS endpoint?
  - id: listWebhooks
    intent: List webhook destinations
    question: What webhook destinations does my account have?
  - id: getWebhook
    intent: Read a webhook destination
    question: What events does a given webhook receive?
  - id: deleteWebhook
    intent: Delete a webhook destination
    question: How do I stop render events going to a webhook for good?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: disableWebhook
    intent: Disable a webhook destination
    question: How do I pause deliveries to a webhook without deleting it?
  phrasing_ops: 10
  slug: thirds-ai-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Thirds Ai Webhooks
  slug: thirds-ai-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://thirds.ai/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/thirds-ai/capabilities/thirds-ai-capability-edges.yml
  title: thirds.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/thirds-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/thirds-ai/overlays/thirds-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thirds-ai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/thirds-ai/security/thirds-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirds-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thirds-ai/authentication/thirds-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thirds-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://thirds.ai
- group: docs
  title: ''
  type: Documentation
  url: https://thirds.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://thirds.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://thirds.ai/support
- group: company
  title: ''
  type: Blog
  url: https://thirds.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thirds.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thirds.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://thirds.ai/changelog
- group: agent
  href: https://artifacts.apis.io/thirds-ai/llms/thirds-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thirds-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/thirds-ai/conventions/thirds-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thirds-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/thirds-ai/conventions/thirds-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thirds-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/thirds-ai/conformance/thirds-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thirds-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/thirds-ai/lifecycle/thirds-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thirds-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/thirds-ai/plans/thirds-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thirds-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thirds-ai/rate-limits/thirds-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thirds-ai-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/thirds-ai/sandbox/thirds-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thirds-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/thirds-ai/errors/thirds-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thirds-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thirds-ai/data-model/thirds-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thirds-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/thirds-ai/asyncapi/thirds-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thirds-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/thirds-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/thirds-ai/security/thirds-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thirds-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thirds-ai/security/thirds-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/thirds-ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/thirds-ai/terms/thirds-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thirds-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thirds-ai/privacy/thirds-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thirds-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thirds-ai/eligibility/thirds-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thirds-ai-eligibility.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://thirds.ai/mcp
created: '2026-09-18'
description: Turn one design into content at scale. thirds.ai makes editable templates from a text prompt, HTML, a picture, or gallery and renders PDFs and images via a web app, REST API, or hosted MCP server. Outputs are PDF, PNG, JPEG, and WebP.
finops:
- has_sources: true
  method: derived
  name: thirds.ai Finops
  primary_unit: credit
  service_category: ''
  slug: thirds-ai-finops
  template: false
layout: provider
mcp_servers:
- description: Official hosted MCP server exposing thirds.ai PDF/image rendering, template, brand-kit and batch tools over Streamable HTTP with bearer-token auth. Uses the caller's existing account, credits and temp
  name: thirds.ai MCP Server
  slug: thirds-ai-mcp-server
modified: '2026-10-06'
name: thirds.ai
nav: Providers
network: true
overview: 'thirds.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Batches API, Brand Kits API, Carousels API, and 14 more. Tagged areas include PDF Automation, Image Automation, Document Generation, HTML to PDF, and HTML to Image.


  The thirds.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  thirds.ai''s developer surface includes authentication, documentation, pricing, support, engineering blog, changelog, sandbox, and 24 more developer resources.'
plans:
- name: thirds.ai Plans Pricing
  plan_count: 9
  slug: thirds-ai-plans-pricing
- name: thirds.ai Price Estimates
  plan_count: 0
  slug: thirds-ai-price-estimates
random_paper: 21
rate_limits:
- limit_count: 5
  name: thirds.ai Rate Limits
  slug: thirds-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: thirds.ai API Rules
  rule_count: 59
  severity_counts:
    error: 41
    hint: 0
    info: 8
    warn: 10
  slug: thirds-ai-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.37
  coverage:
    artifact_dirs: 35
    catalog_earned: 66.5
    catalog_earned_first_party: 24.0
    catalog_gap: 48.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 20.3
    discoverability: 71.7
    operational_transparency: 45.2
  previous_composite: 43.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thirds-ai/thirds-ai-2026-10-11T130858.png
security:
- kind: authentication
  name: thirds.ai Authentication
  slug: thirds-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: thirds.ai Domain Security
  slug: thirds-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: thirds.ai Vulnerability Disclosure
  slug: thirds-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: thirds-ai-ai-template-build
  slug: thirds-ai-ai-template-build
  url: https://artifacts.apis.io/thirds-ai/skills/thirds-ai-ai-template-build.md
- name: thirds-ai-csv-batch
  slug: thirds-ai-csv-batch
  url: https://artifacts.apis.io/thirds-ai/skills/thirds-ai-csv-batch.md
- name: thirds-ai-html-to-pdf
  slug: thirds-ai-html-to-pdf
  url: https://artifacts.apis.io/thirds-ai/skills/thirds-ai-html-to-pdf.md
- name: thirds-ai-template-with-data
  slug: thirds-ai-template-with-data
  url: https://artifacts.apis.io/thirds-ai/skills/thirds-ai-template-with-data.md
slug: thirds-ai
tags:
- PDF Automation
- Image Automation
- Document Generation
- HTML to PDF
- HTML to Image
- Template Rendering
- Branded Content
- Developer Tools
- MCP Server
- Agent-Native
- Marketing Ops
website: https://thirds.ai
---
