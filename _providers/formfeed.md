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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Formfeed Agentic Access
  operation_count: 61
  slug: formfeed-agentic-access
  summary_line: 61 operations · 39 acting
api_count: 1
apis:
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Workspace, plan and usage.
  name: Formfeed Account API
  phrasing_intents:
  - id: startDeviceLogin
    intent: Start a device login
    question: How do I log in to Formfeed from the command line?
  - id: claimDeviceLogin
    intent: Claim a device login token
    question: How do I get my API key after approving the login on the app?
  - id: getAccount
    intent: Get my workspace and plan
    question: Which workspace and plan does my API key belong to?
  - id: getUsage
    intent: Get usage for the current period
    question: How many renders have I used this billing period?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I clean up a preview workspace created by CI?
  - id: getStorageConnection
    intent: Read a workspace's storage connection
    question: Which bucket is my workspace's output copied to?
  - id: putStorageConnection
    intent: Connect a bucket to a workspace
    question: How do I connect my own S3 bucket to a workspace?
  - id: deleteStorageConnection
    intent: Disconnect a workspace's bucket
    question: How do I stop a workspace from copying outputs to my bucket?
  phrasing_ops: 10
  slug: formfeed-account-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: 'The organisation''s brand kit: colours, fonts, logos and legal footer every template sees as `brand`.'
  name: Formfeed Brand API
  phrasing_intents:
  - id: getBrand
    intent: Get the brand kit
    question: What colors and fonts does my brand kit use?
  phrasing_ops: 1
  slug: formfeed-brand-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Migration shim for apitemplate.io clients.
  name: Formfeed Compat API
  phrasing_intents:
  - id: compatApitemplateCreatePdf
    intent: Create a PDF from an apitemplate template
    question: How do I generate a PDF from an apitemplate template by its ID?
  - id: compatApitemplateCreateImage
    intent: Create an image from an apitemplate template
    question: How do I render an image from an apitemplate template?
  - id: compatApitemplateCreatePdfFromHtml
    intent: Create a PDF from HTML and CSS
    question: How do I turn an HTML page into a PDF with apitemplate?
  - id: compatApitemplateCreatePdfFromUrl
    intent: Create a PDF from a web page URL
    question: How do I print a web page as a PDF?
  phrasing_ops: 4
  slug: formfeed-compat-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Workspace assets such as images and fonts.
  name: Formfeed Files API
  phrasing_intents:
  - id: listFiles
    intent: List files in the workspace library
    question: Which images and PDFs are in my workspace library?
  - id: uploadFile
    intent: Upload an image or PDF to the library
    question: How do I add a logo image so templates can reference it?
  - id: getFile
    intent: Get a library file's URL and metadata
    question: Where is a particular library file hosted?
  - id: deleteFile
    intent: Delete a library file
    question: How do I remove an image from the library?
  phrasing_ops: 4
  slug: formfeed-files-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Shared partials of the organisation, included by name from every template of the same engine.
  name: Formfeed Partials API
  phrasing_intents:
  - id: listPartials
    intent: List shared partials
    question: Which shared partials does my organisation have?
  - id: getPartial
    intent: Get a shared partial
    question: What source does a shared partial have?
  - id: putPartial
    intent: Create or update a shared partial
    question: How do I create a shared partial?
  - id: deletePartial
    intent: Delete a shared partial
    question: What happens to templates that include a partial I delete?
  phrasing_ops: 4
  slug: formfeed-partials-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Merge, protect, watermark and inspect PDFs.
  name: Formfeed PDF tools API
  phrasing_intents:
  - id: mergePdf
    intent: Merge several PDF renders into one
    question: How do I combine several rendered PDFs into one document?
  - id: protectPdf
    intent: Password-protect a PDF
    question: How do I encrypt a PDF so only people with a password can open it?
  - id: convertOfficeToPdf
    intent: Convert an office document to PDF
    question: How do I turn a Word or Excel file into a PDF?
  - id: watermarkPdf
    intent: Watermark a PDF
    question: How do I stamp a text watermark across every page of a PDF?
  - id: pdfInfo
    intent: Inspect a PDF's page count and encryption
    question: How many pages does a PDF have, and what are their sizes?
  phrasing_ops: 5
  slug: formfeed-pdf-tools-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Render PDFs and images from templates, HTML or URLs.
  name: Formfeed Renders API
  phrasing_intents:
  - id: createRender
    intent: Render a PDF or image from a template
    question: How do I turn a stored template into a PDF or image?
  - id: listRenders
    intent: List document renders
    question: Which renders have I created with a given template?
  - id: getRender
    intent: Get a render
    question: What status does a specific render have?
  - id: getRenderResult
    intent: Wait for a render's output
    question: How do I fetch the finished PDF or image after a render returns a 202?
  - id: getRenderInput
    intent: Get the request behind a render
    question: What template, data and options went into a render?
  - id: deleteRenderOutputs
    intent: Delete stored outputs of a render
    question: How do I remove the stored PDF or image of a render?
  - id: createBatch
    intent: Render many documents in one batch
    question: Can I render a thousand documents in a single job?
  - id: getJob
    intent: Get a batch job
    question: How do I check the status of a batch job?
  phrasing_ops: 8
  slug: formfeed-renders-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Manage templates and versions (templates as code).
  name: Formfeed Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List document templates
    question: Which Word and PowerPoint templates do I have in Formfeed?
  - id: createTemplate
    intent: Create a Word or PowerPoint template
    question: How do I upload a Word document as a template?
  - id: getTemplate
    intent: Get a template
    question: What are the details of one template?
  - id: updateTemplate
    intent: Update a template's metadata
    question: Can I rename an existing template?
  - id: archiveTemplate
    intent: Archive a template
    question: How do I retire a template I no longer use?
  - id: listTemplateVersions
    intent: List a template's versions
    question: What versions exist for a template?
  - id: createTemplateVersion
    intent: Create a draft version of a template
    question: How do I upload a new Word document as a draft version?
  - id: getTemplateVersion
    intent: Get a template version with its files
    question: Can I fetch the Word or PowerPoint file of a template version?
  phrasing_ops: 17
  slug: formfeed-templates-api
- baseURL: https://api.formfeed.dev/v1
  baseurl_source: declared
  description: Event delivery to your endpoints.
  name: Formfeed Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints are registered for my workspace?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get Formfeed to send events to my own server URL?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop Formfeed from sending events to a URL?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook to check it works?
  - id: startListenSession
    intent: Listen to webhook events over WebSocket
    question: How do I see my workspace's webhook events in real time?
  - id: endListenSession
    intent: End a listen session
    question: How do I stop a listen session I started?
  - id: resendWebhookEvent
    intent: Resend a stored webhook event
    question: Can I send an event again to a webhook endpoint?
  phrasing_ops: 8
  slug: formfeed-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Formfeed Webhooks
  slug: formfeed-webhooks
common:
- group: other
  href: https://artifacts.apis.io/formfeed/capabilities/formfeed-capability-edges.yml
  title: Formfeed Business Capability Map
  type: CapabilityMap
  url: capabilities/formfeed-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/formfeed/agentic-access/formfeed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formfeed-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/formfeed/rate-limits/formfeed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formfeed-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formfeed/plans/formfeed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formfeed-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formfeed/rules/formfeed-rules.yml
  title: ''
  type: Spectral
  url: rules/formfeed-rules.yml
- group: design
  href: https://artifacts.apis.io/formfeed/json-ld/formfeed-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formfeed-context.jsonld
- group: design
  href: https://artifacts.apis.io/formfeed/vocabulary/formfeed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formfeed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formfeed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formfeed/asyncapi/formfeed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/formfeed-webhooks.yml
- group: design
  href: https://artifacts.apis.io/formfeed/data-model/formfeed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formfeed-data-model.yml
- group: build
  href: https://artifacts.apis.io/formfeed/cli/formfeed-cli.yml
  title: ''
  type: CLI
  url: cli/formfeed-cli.yml
- group: operate
  href: https://artifacts.apis.io/formfeed/changelog/formfeed-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formfeed-changelog.yml
- group: design
  href: https://artifacts.apis.io/formfeed/conventions/formfeed-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/formfeed-conventions.yml
- group: design
  href: https://artifacts.apis.io/formfeed/conventions/formfeed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/formfeed-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://formfeed.dev/security
- group: auth
  href: https://artifacts.apis.io/formfeed/authentication/formfeed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formfeed-authentication.yml
- group: design
  href: https://artifacts.apis.io/formfeed/errors/formfeed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formfeed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formfeed/conformance/formfeed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formfeed-conformance.yml
- group: other
  href: https://artifacts.apis.io/formfeed/overlays/formfeed-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/formfeed-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/formfeed/llms/formfeed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formfeed-llms.txt
- group: auth
  href: https://artifacts.apis.io/formfeed/well-known/formfeed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/formfeed-security.txt
- group: agent
  href: https://artifacts.apis.io/formfeed/well-known/formfeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formfeed-well-known.yml
- group: other
  href: https://artifacts.apis.io/formfeed/hosts/formfeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formfeed-hosts.yml
- group: other
  href: https://artifacts.apis.io/formfeed/vendors/formfeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formfeed-vendors.yml
- group: build
  href: https://artifacts.apis.io/formfeed/packages/formfeed-packages.yml
  title: ''
  type: SDKs
  url: packages/formfeed-packages.yml
- group: build
  href: https://artifacts.apis.io/formfeed/packages/formfeed-packages.yml
  title: ''
  type: Packages
  url: packages/formfeed-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://formfeed.dev/support
- group: auth
  title: ''
  type: Security
  url: https://formfeed.dev/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://formfeed.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.formfeed.dev/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formfeed.dev/api/reference/formfeed
- group: auth
  href: https://artifacts.apis.io/formfeed/security/formfeed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formfeed-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formfeed/security/formfeed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/formfeed-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/formfeed/security/formfeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formfeed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formfeed.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formfeed.dev/api/overview
- group: company
  title: ''
  type: Blog
  url: https://formfeed.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://formfeed.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formfeed.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formfeed.dev/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.formfeed.dev
- group: start
  title: ''
  type: SignUp
  url: https://formfeed.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://app.formfeed.dev/en/sign-in
- group: other
  title: ''
  type: APIsJSON
  url: https://formfeed.dev/apis.json
- group: other
  title: ''
  type: APIsJSON
  url: https://formfeed.dev/.well-known/apis.json
- group: agent
  href: https://artifacts.apis.io/formfeed/mcp/formfeed-mcp.yml
  title: Formfeed MCP server (hosted https://mcp.formfeed.dev/mcp + local @formfeed/mcp)
  type: MCPServer
  url: mcp/formfeed-mcp.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formfeed-dev
- group: build
  title: SDKs, CLI, template engine and MCP server (MIT)
  type: GitHubRepository
  url: https://github.com/formfeed-dev/formfeed
- group: build
  title: Example templates (MIT)
  type: GitHubRepository
  url: https://github.com/formfeed-dev/templates
- group: company
  title: ''
  type: BlogRSS
  url: https://formfeed.dev/rss.xml
- group: agent
  title: The documentation as one plain-text file
  type: LLMsTxt
  url: https://docs.formfeed.dev/llms-full.txt
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://formfeed.dev/legal/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://formfeed.dev/legal/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://docs.formfeed.dev/api/data-residency
- group: commercial
  href: https://artifacts.apis.io/formfeed/terms/formfeed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/formfeed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/formfeed/privacy/formfeed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/formfeed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/formfeed/compliance/formfeed-compliance.yml
  title: ''
  type: Attestations
  url: compliance/formfeed-compliance.yml
- group: other
  href: https://artifacts.apis.io/formfeed/eligibility/formfeed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/formfeed-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/formfeed-dev/skills
created: '2026-09-28'
description: Formfeed offers a PDF and image generation API that lets developers render templates written in Jinja2, Liquid, or Handlebars into PDFs, PNGs, and other formats. It can also convert Word and PowerPoint files. The service runs in Frankfurt with EU‑only data residency and provides a free tier of 100 units per month. SDKs are available for TypeScript and Python, a CLI exists, and there is MCP integration for AI agents. Features include batch rendering, webhook notifications, versioned templates, and a visual editor for designing documents.
finops:
- has_sources: true
  method: derived
  name: Formfeed Finops
  primary_unit: units
  service_category: ''
  slug: formfeed-finops
  template: false
image: https://formfeed.dev/app-screenshots/en/editor.webp
json_schemas:
- name: Brand
  property_count: 9
  slug: formfeed-brand
- name: File
  property_count: 8
  slug: formfeed-file
- name: PartialPut
  property_count: 4
  slug: formfeed-partial-put
- name: Partial
  property_count: 7
  slug: formfeed-partial
- name: RenderRequest
  property_count: 22
  slug: formfeed-render-request
- name: Render
  property_count: 21
  slug: formfeed-render
- name: StorageConnectionPut
  property_count: 13
  slug: formfeed-storage-connection-put
- name: StorageConnection
  property_count: 20
  slug: formfeed-storage-connection
- name: TemplateVersionCreate
  property_count: 13
  slug: formfeed-template-version-create
- name: WebhookEndpointCreate
  property_count: 5
  slug: formfeed-webhook-endpoint-create
- name: WebhookEndpoint
  property_count: 8
  slug: formfeed-webhook-endpoint
jsonld:
- class_count: 30
  name: Formfeed Context
  property_count: 140
  slug: formfeed-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.formfeed.dev over streamable HTTP requiring an API key.
  name: Formfeed MCP server (hosted https://mcp.formfeed.dev/mcp + local @formfeed/mcp)
  slug: io-github-formfeed-dev-formfeed
modified: '2026-10-06'
name: Formfeed
nav: Providers
network: true
overview: 'Formfeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Brand API, Compat API, and 6 more. Tagged areas include PDF, Image Generation, Templates, Developer Tools, and Software-as-a-Service.


  The Formfeed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Formfeed''s developer surface includes CLI, changelog, authentication, support, getting-started guide, API reference, documentation, and 52 more developer resources.'
plans:
- name: Formfeed Plans Pricing
  plan_count: 8
  slug: formfeed-plans-pricing
- name: Formfeed Price Estimates
  plan_count: 0
  slug: formfeed-price-estimates
random_paper: 0
rate_limits:
- limit_count: 5
  name: Formfeed Rate Limits
  slug: formfeed-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Formfeed API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: formfeed-rules
score:
  band: exemplar
  composite: 79.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 17.9
      score: 41.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 73.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.66
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 64.5
    discoverability: 91.7
    operational_transparency: 76.2
  previous_composite: 79.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 41.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/formfeed/formfeed-2026-10-11T104619.png
security:
- kind: authentication
  name: Formfeed Authentication
  slug: formfeed-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Formfeed Domain Security
  slug: formfeed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Formfeed Vulnerability Disclosure
  slug: formfeed-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Formfeed Trust Center
  slug: formfeed-trust-center
  summary_line: GDPR
skill_count: 5
skills:
- name: formfeed-create-and-publish-template
  slug: formfeed-create-and-publish-template
  url: https://artifacts.apis.io/formfeed/skills/formfeed-create-and-publish-template.md
- name: formfeed-create-render-and-fetch-result
  slug: formfeed-create-render-and-fetch-result
  url: https://artifacts.apis.io/formfeed/skills/formfeed-create-render-and-fetch-result.md
- name: formfeed-manage-storage-connection
  slug: formfeed-manage-storage-connection
  url: https://artifacts.apis.io/formfeed/skills/formfeed-manage-storage-connection.md
- name: formfeed-manage-webhooks
  slug: formfeed-manage-webhooks
  url: https://artifacts.apis.io/formfeed/skills/formfeed-manage-webhooks.md
- name: formfeed-upload-and-manage-file
  slug: formfeed-upload-and-manage-file
  url: https://artifacts.apis.io/formfeed/skills/formfeed-upload-and-manage-file.md
slug: formfeed
tags:
- PDF
- Image Generation
- Templates
- Developer Tools
- Software-as-a-Service
website: https://formfeed.dev/
---
