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
    agent_skills: documented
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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: pdfs-build Agentic Access
  operation_count: 38
  slug: pdfs-build-agentic-access
  summary_line: 38 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Render PDFs from templates, manage templates, webhooks, embedded editor sessions and delegated agent access.
  name: pdfs.build API
  slug: pdfs-build-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Let your customers connect their own AI assistant (over MCP) to the templates under their tenant scope. Requires the Platform plan, the organization opt-in, and an API key owned by an organization own
  name: pdfs-build Delegated agents API
  phrasing_intents:
  - id: createDelegatedTicket
    intent: Mint a single-use connect code
    question: How do I let a customer connect their assistant to my templates?
  - id: listDelegatedGrants
    intent: List delegated grants
    question: Which customers have connected their assistants to my templates?
  - id: revokeDelegatedGrant
    intent: Revoke a delegated grant
    question: How do I cut off a customer's connection to my templates?
  phrasing_ops: 3
  slug: pdfs-build-delegated-agents-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: 'Exchange an API key for a short-lived, template-scoped session token that mounts the editor in your product with `@pdfsbuild/react`. Requires the Platform (or a custom) plan. Guide: https://pdfs.build'
  name: pdfs-build Embedded editor API
  phrasing_intents:
  - id: createEmbedSession
    intent: Create an embedded editor session
    question: How does my backend hand a customer a short-lived token to edit a template in the embedded editor?
  - id: revokeEmbedSession
    intent: Revoke an embedded editor session
    question: How do I end an embedded editor session early, for example when the user signs out?
  phrasing_ops: 2
  slug: pdfs-build-embedded-editor-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Templates addressed by their generated internal id. Supported, but new integrations should use `/v2`.
  name: pdfs-build Legacy v1 API
  phrasing_intents:
  - id: renderTemplateV1
    intent: Render a PDF from a v1 template
    question: How do I render a PDF from a template using the v1 endpoint?
  - id: listTemplatesV1
    intent: List v1 templates
    question: What templates exist in my account on the v1 API?
  - id: createTemplateV1
    intent: Create a v1 template
    question: How do I create a new template with the v1 API?
  - id: getTemplateV1
    intent: Get a v1 template
    question: How do I fetch one v1 template by its internal id?
  - id: publishTemplateV1
    intent: Publish a v1 template
    question: How do I publish a v1 template so it can be rendered?
  - id: unpublishTemplateV1
    intent: Unpublish a v1 template
    question: How do I unpublish a v1 template so it can't be rendered?
  - id: listTemplateLogsV1
    intent: List render logs for a v1 template
    question: What renders have been run against one v1 template?
  - id: listLogsV1
    intent: List v1 render logs
    question: Which renders have happened across my account on the v1 API?
  phrasing_ops: 9
  slug: pdfs-build-legacy-v1-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Status and download for async renders.
  name: pdfs-build Render jobs API
  phrasing_intents:
  - id: getRenderJob
    intent: Check an async PDF render job
    question: Has my async PDF render finished?
  - id: getRenderJobPdf
    intent: Download the PDF from a finished render
    question: Where do I download the PDF once an async render succeeds?
  - id: getRenderBatch
    intent: Check a batch of PDF renders
    question: What's the status of a batch of PDF renders?
  phrasing_ops: 3
  slug: pdfs-build-render-jobs-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Audit trail of every render — API, app, and MCP.
  name: pdfs-build Render logs API
  phrasing_intents:
  - id: listTemplateLogs
    intent: List render logs for a template
    question: What render events happened for one template?
  - id: listLogs
    intent: List render events for an organization
    question: Which renders happened across my whole organization?
  - id: getLog
    intent: Get one render event
    question: What request payload was rendered in a specific render event?
  phrasing_ops: 3
  slug: pdfs-build-render-logs-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Compile a published template with your data. Synchronous renders return the PDF; async renders return a job handle and notify webhooks.
  name: pdfs-build Rendering API
  phrasing_intents:
  - id: renderTemplate
    intent: Render a PDF from a template
    question: How do I turn a template into a PDF with data?
  - id: createRenderBatch
    intent: Render many documents in one batch
    question: Can I queue a batch of renders against one template?
  phrasing_ops: 2
  slug: pdfs-build-rendering-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: 'The pdfs.build design library over the API: list the designs, preview one, and copy one into your organization in a single call. The Odoo module''s "Add designs for Odoo" button uses these.'
  name: pdfs-build Template gallery API
  phrasing_intents:
  - id: listGalleryTemplates
    intent: Browse the template gallery
    question: What designs are in the pdfs.build template gallery?
  - id: previewGalleryTemplate
    intent: Preview a gallery design
    question: Can I see what a gallery design looks like before using it?
  - id: createTemplateFromGallery
    intent: Add a gallery design to my organization
    question: How do I copy a gallery design into my own templates?
  phrasing_ops: 3
  slug: pdfs-build-template-gallery-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Create, inspect, publish and rename templates. Only published templates can be rendered over the API.
  name: pdfs-build Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List published templates
    question: Which templates have I published in my organization?
  - id: createTemplate
    intent: Create a draft template
    question: How do I create a new template that I can edit before publishing?
  - id: getTemplate
    intent: Get a template's metadata and schema
    question: What JSON Schema does my template expect for its render data?
  - id: updateTemplate
    intent: Rename a template or set its tenant scope
    question: Can I rename a template's external id?
  - id: publishTemplate
    intent: Publish a draft template
    question: How do I publish a draft template so it can be rendered?
  - id: unpublishTemplate
    intent: Unpublish a template
    question: How do I unpublish a template so it can no longer be rendered?
  phrasing_ops: 6
  slug: pdfs-build-templates-api
- baseURL: https://api.pdfs.build
  baseurl_source: declared
  description: Outbound endpoints notified when API renders complete or fail. Creating, rotating and testing require a paid plan; listing, updating, deleting and reading deliveries do not.
  name: pdfs-build Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are registered in my organization?
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get pdfs.build to send events to my server?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL or description of an existing webhook?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: Can I remove a webhook endpoint I no longer use?
  - id: rotateWebhookSecret
    intent: Rotate a webhook endpoint's signing secret
    question: Can I rotate the signing secret of a webhook endpoint?
  - id: testWebhookEndpoint
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook endpoint?
  - id: listWebhookDeliveries
    intent: List recent deliveries to a webhook
    question: Did my webhook endpoint receive recent events?
  phrasing_ops: 7
  slug: pdfs-build-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Pdfs Build Webhooks
  slug: pdfs-build-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pdfs-build/capabilities/pdfs-build-capability-edges.yml
  title: pdfs-build Business Capability Map
  type: CapabilityMap
  url: capabilities/pdfs-build-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pdfs-build/agentic-access/pdfs-build-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pdfs-build-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pdfs-build/plans/pdfs-build-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfs-build-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdfs-build/rules/pdfs-build-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfs-build-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfs-build/json-ld/pdfs-build-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pdfs-build-context.jsonld
- group: design
  href: https://artifacts.apis.io/pdfs-build/vocabulary/pdfs-build-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfs-build-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pdfs-build/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pdfs-build/asyncapi/pdfs-build-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pdfs-build-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pdfs-build/data-model/pdfs-build-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdfs-build-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pdfs.build/security/
- group: auth
  href: https://artifacts.apis.io/pdfs-build/authentication/pdfs-build-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pdfs-build-authentication.yml
- group: design
  href: https://artifacts.apis.io/pdfs-build/errors/pdfs-build-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdfs-build-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pdfs-build/conformance/pdfs-build-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfs-build-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pdfs-build/llms/pdfs-build-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfs-build-llms.txt
- group: other
  href: https://artifacts.apis.io/pdfs-build/hosts/pdfs-build-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfs-build-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfs-build/vendors/pdfs-build-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfs-build-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pdfs.build/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pdfs-build
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdfs.build/templates/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://pdfs.build/blog/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pdfs.build</code
- group: docs
  title: ''
  type: APIReference
  url: https://pdfs.build/llms.txt
- group: auth
  href: https://artifacts.apis.io/pdfs-build/security/pdfs-build-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pdfs-build-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pdfs-build/security/pdfs-build-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfs-build-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfs-build/security/pdfs-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfs-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfs.build/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfs.build/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfs.build/pricing/
- group: company
  title: ''
  type: Blog
  url: https://pdfs.build/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdfs.build/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdfs.build/privacy/
- group: commercial
  href: https://artifacts.apis.io/pdfs-build/terms/pdfs-build-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pdfs-build-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pdfs-build/privacy/pdfs-build-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pdfs-build-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pdfs-build/eligibility/pdfs-build-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pdfs-build-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pdfs-build/ai-preferences/pdfs-build-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pdfs-build-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pdfs-build/data-license/pdfs-build-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pdfs-build-data-license.yml
created: '2026-10-30'
description: pdfs-build provides a PDF Template Engine and Rendering API that allows developers to generate PDFs from templates, data, or AI-described documents. The service offers a range of templates for invoices, price quotes, receipts, tax invoices, and more, with options for white-label integration, React SDKs, and embedded editors. It includes a free trial and tiered pricing plans, and its documentation covers API usage, pricing, alternatives, and a blog with updates.
finops:
- has_sources: true
  method: derived
  name: pdfs-build Finops
  primary_unit: subscription
  service_category: ''
  slug: pdfs-build-finops
  template: false
image: https://pdfs.build/og-image.png
jsonld:
- class_count: 42
  name: Pdfs Build Context
  property_count: 89
  slug: pdfs-build-context
layout: provider
modified: '2026-10-30'
name: pdfs-build
nav: Providers
network: true
overview: 'pdfs-build publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Delegated agents API, Embedded editor API, Legacy v1 API, and 7 more. Tagged areas include PDF, Template Engine, Rendering, Software-as-a-Service, and Document Generation.


  The pdfs-build catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  pdfs-build''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: pdfs-build Plans Pricing
  plan_count: 4
  slug: pdfs-build-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: pdfs-build API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: pdfs-build-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 59.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 52.8
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/pdfs-build/pdfs-build-2026-11-03T141039.png
security:
- kind: authentication
  name: pdfs-build Authentication
  slug: pdfs-build-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pdfs-build Domain Security
  slug: pdfs-build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: pdfs-build Vulnerability Disclosure
  slug: pdfs-build-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: pdfs-build Trust Center
  slug: pdfs-build-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: pdfs-build-main
  slug: pdfs-build-main
  url: https://artifacts.apis.io/pdfs-build/skills/pdfs-build-main.md
slug: pdfs-build
tags:
- PDF
- Template Engine
- Rendering
- Software-as-a-Service
- Document Generation
website: https://pdfs.build/
---
