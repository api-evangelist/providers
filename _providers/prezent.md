---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 69.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Prezent Agentic Access
  operation_count: 48
  slug: prezent-agentic-access
  summary_line: 48 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: List and search the audience profiles configured for the caller's company.
  name: Prezent Audiences API
  phrasing_intents:
  - id: listAudiences
    intent: List audience profiles
    question: Which audience profiles are configured for my company?
  - id: searchAudiences
    intent: Search audience profiles
    question: How do I find audience profiles by name or description?
  phrasing_ops: 2
  slug: prezent-audiences-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Long-running and synchronous endpoints that generate and manipulate AI-authored presentations from prompts, files, and assets.
  name: Prezent AutoGenerator API
  phrasing_intents:
  - id: createAutogeneration
    intent: Generate a presentation from a prompt
    question: How do I turn a prompt and context into a presentation?
  - id: getAutogeneration
    intent: Check the status of a generation job
    question: Has my presentation generation finished?
  - id: createAutogenerationLookup
    intent: Look up many generation jobs at once
    question: Can I get layout metadata for several generated decks in one call?
  - id: getAutoGeneratorMeta
    intent: Get slide metadata for a generated deck
    question: What slide titles and layouts were generated for my deck?
  - id: createAutogenerationDownload
    intent: Download a generated presentation as PPTX or PDF
    question: How do I download my generated presentation as a PowerPoint or PDF?
  - id: createAutogenerationRegeneration
    intent: Regenerate part of a generated presentation
    question: Can I re-generate just one slide of a generated deck?
  - id: createAutogenerationNodeChange
    intent: Change a single node on a generated slide
    question: Can I edit just the text or image on one slide of a generated deck?
  - id: getAutoGeneratorSlideData
    intent: Get raw slide data for a callback
    question: How do I fetch the raw text, images and layout for a slide callback?
  phrasing_ops: 14
  slug: prezent-autogenerator-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Mint short-lived access tokens for the caller's stored files.
  name: Prezent File Access API
  phrasing_intents:
  - id: createAccessTokens
    intent: Get short-lived tokens to download files
    question: How do I download files from storage without exposing the backend?
  phrasing_ops: 1
  slug: prezent-file-access-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Liveness and component health-check endpoints.
  name: Prezent Health API
  phrasing_intents:
  - id: getTest
    intent: Ping the health API to check connectivity
    question: Can I ping the health API to confirm my credentials work?
  - id: getHealth
    intent: Check the health of downstream services
    question: Is the AutoGenerator service up?
  phrasing_ops: 2
  slug: prezent-health-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Open a Server-Sent Events stream to receive real-time progress events as Prezent generates a presentation. See the [Streaming guide](/docs/streaming) for a full walk-through plus reconnect semantics.
  name: Prezent Streaming API
  phrasing_intents:
  - id: createStreamSession
    intent: Open a stream session for a job
    question: How do I get live progress events for an async job?
  phrasing_ops: 1
  slug: prezent-streaming-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Apply a target brand template to an uploaded presentation, including review suggestions, work-area adjustment, layout change, and download.
  name: Prezent Template Converter API
  phrasing_intents:
  - id: createTemplateConversion
    intent: Apply a brand template to a PowerPoint
    question: How do I rebrand an existing PowerPoint with my company's template?
  - id: getTemplateConverterStatusV2
    intent: Poll a template conversion (v2)
    question: Has my template conversion finished yet?
  - id: createTemplateConversionPreprocessing
    intent: Upload a chunk of a PowerPoint for conversion
    question: How do I upload a large PowerPoint in chunks before converting it?
  - id: createTemplateConversionFinalisation
    intent: Finalise a chunked PowerPoint upload
    question: How do I stitch together the chunks of a PowerPoint upload?
  - id: listTemplateConversionReviewSuggestions
    intent: List editorial suggestions for a conversion
    question: What editorial suggestions did the template converter produce for my converted deck?
  - id: updateTemplateConversionReviewSuggestions
    intent: Apply editorial suggestions to a conversion
    question: How do I accept the suggested edits on a converted PowerPoint?
  - id: createTemplateConversionTemplateChange
    intent: Re-run a conversion against a different template
    question: Can I re-run an existing conversion against a new brand template?
  - id: getTemplateConversionDownload
    intent: Get the download URL for a converted deck
    question: Where do I download the converted PowerPoint?
  phrasing_ops: 16
  slug: prezent-template-converter-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: List the presentation themes (brand templates) configured for the caller's company.
  name: Prezent Themes API
  phrasing_intents:
  - id: listTemplates
    intent: List templates for a feature
    question: Which templates are available for a given feature?
  - id: listThemes
    intent: List presentation themes
    question: What presentation themes are available to my company?
  phrasing_ops: 2
  slug: prezent-themes-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Validate, preprocess, and upload supporting files (PowerPoint, PDF, images, etc.).
  name: Prezent Upload API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file for processing
    question: How do I upload a base64-encoded file to Prezent?
  - id: preprocessFile
    intent: Upload a chunk of a large file
    question: How do I upload a large file split into chunks?
  - id: validateFiles
    intent: Validate uploaded files or web links
    question: How do I check that my uploaded files are valid?
  phrasing_ops: 3
  slug: prezent-upload-api
- baseURL: https://api.prezent.ai
  baseurl_source: declared
  description: Receive signed HTTPS callbacks when Prezent jobs complete or fail. Subscriptions are scoped per API key, retried over a 21h window, and auto-disabled after 50 consecutive failures. See the [Webhooks g
  name: Prezent Webhooks API
  phrasing_intents:
  - id: createWebhookSubscription
    intent: Subscribe an HTTPS endpoint to events
    question: How do I get Prezent to send signed webhook deliveries to my endpoint?
  - id: listWebhookSubscriptions
    intent: List my webhook subscriptions
    question: Which webhook endpoints have I subscribed to?
  - id: getWebhookSubscription
    intent: Read a webhook subscription
    question: What URL and events does a given webhook subscription use?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the URL of an existing webhook subscription?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop webhook deliveries to an endpoint without deleting the subscription?
  - id: rotateWebhookSubscriptionSecret
    intent: Rotate a webhook subscription's HMAC secret
    question: How do I rotate the HMAC secret on a webhook subscription?
  - id: testWebhookSubscription
    intent: Send a test delivery to a webhook subscription
    question: How do I check that my endpoint verifies webhook signatures correctly?
  phrasing_ops: 7
  slug: prezent-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Prezent Webhooks
  slug: prezent-webhooks
collections:
- collection_type: postman
  name: Prezent Platform Audiences API
  slug: postman-prezent-audiences-api
- collection_type: postman
  name: Prezent Platform Audiences AutoGenerator API
  slug: postman-prezent-autogenerator-api
- collection_type: postman
  name: Prezent Platform Audiences File Access API
  slug: postman-prezent-file-access-api
- collection_type: postman
  name: Prezent Platform Audiences Health API
  slug: postman-prezent-health-api
- collection_type: postman
  name: Prezent Platform Audiences Streaming API
  slug: postman-prezent-streaming-api
- collection_type: postman
  name: Prezent Platform Audiences Template Converter API
  slug: postman-prezent-template-converter-api
- collection_type: postman
  name: Prezent Platform Audiences Themes API
  slug: postman-prezent-themes-api
- collection_type: postman
  name: Prezent Platform Audiences Upload API
  slug: postman-prezent-upload-api
- collection_type: postman
  name: Prezent Platform Audiences Webhooks API
  slug: postman-prezent-webhooks-api
- collection_type: open
  name: Prezent Platform Audiences API
  slug: open-prezent-audiences-api
- collection_type: open
  name: Prezent Platform Audiences AutoGenerator API
  slug: open-prezent-autogenerator-api
- collection_type: open
  name: Prezent Platform Audiences File Access API
  slug: open-prezent-file-access-api
- collection_type: open
  name: Prezent Platform Audiences Health API
  slug: open-prezent-health-api
- collection_type: open
  name: Prezent Platform Audiences Streaming API
  slug: open-prezent-streaming-api
- collection_type: open
  name: Prezent Platform Audiences Template Converter API
  slug: open-prezent-template-converter-api
- collection_type: open
  name: Prezent Platform Audiences Themes API
  slug: open-prezent-themes-api
- collection_type: open
  name: Prezent Platform Audiences Upload API
  slug: open-prezent-upload-api
- collection_type: open
  name: Prezent Platform Audiences Webhooks API
  slug: open-prezent-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/prezent/plans/prezent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prezent-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/prezent/overview
- group: company
  title: ''
  type: Website
  url: https://prezent.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prezent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prezent.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prezent.ai/api-reference
- group: operate
  title: ''
  type: Support
  url: https://prezent.ai/support
- group: company
  title: ''
  type: Blog
  url: https://prezent.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prezent.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prezent.ai/try-it-for-free
- group: start
  title: ''
  type: Login
  url: https://teams.prezent.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prezent.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prezent.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://prezent.ai/security-compliance
- group: build
  title: ''
  type: Integrations
  url: https://prezent.ai/integrations
- group: docs
  href: https://artifacts.apis.io/prezent/openapi/_original/prezent-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/prezent-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/prezent/mcp/prezent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prezent-mcp.yml
- group: build
  href: https://artifacts.apis.io/prezent/packages/prezent-packages.yml
  title: ''
  type: Packages
  url: packages/prezent-packages.yml
- group: build
  href: https://artifacts.apis.io/prezent/packages/prezent-packages.yml
  title: ''
  type: SDKs
  url: packages/prezent-packages.yml
- group: agent
  href: https://artifacts.apis.io/prezent/well-known/prezent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prezent-well-known.yml
- group: agent
  href: https://artifacts.apis.io/prezent/llms/prezent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prezent-llms.txt
- group: other
  href: https://artifacts.apis.io/prezent/overlays/prezent-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prezent-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/prezent/conformance/prezent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prezent-conformance.yml
- group: design
  href: https://artifacts.apis.io/prezent/errors/prezent-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/prezent-error-codes.yml
- group: design
  href: https://artifacts.apis.io/prezent/lifecycle/prezent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prezent-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/prezent/lifecycle/prezent-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prezent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prezent/conventions/prezent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prezent-conventions.yml
- group: design
  href: https://artifacts.apis.io/prezent/conventions/prezent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prezent-conventions.yml
- group: operate
  href: https://artifacts.apis.io/prezent/rate-limits/prezent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prezent-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/prezent/asyncapi/prezent-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prezent-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prezent/data-model/prezent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prezent-data-model.yml
- group: start
  href: https://artifacts.apis.io/prezent/sandbox/prezent-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prezent-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/prezent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/prezent/authentication/prezent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prezent-authentication.yml
- group: agent
  href: https://artifacts.apis.io/prezent/agentic-access/prezent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prezent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prezent/security/prezent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prezent-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prezent/security/prezent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prezent-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prezent/terms/prezent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prezent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prezent/privacy/prezent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prezent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prezent/compliance/prezent-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prezent-compliance.yml
- group: other
  href: https://artifacts.apis.io/prezent/eligibility/prezent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prezent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prezent/ai-preferences/prezent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prezent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prezent/data-license/prezent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prezent-data-license.yml
created: '2026-07-17'
description: Prezent is an AI-powered business communications and presentation platform, with Prezent Vivo purpose-built for life sciences teams. Its Prezent Platform API exposes the AutoGenerator (turn a prompt plus source files into an on-brand deck), Template Converter (reformat existing decks to a brand-compliant template), Audiences, Themes, and file-upload services as a uniform, agent-ready JSON HTTP API. The API uses a Bearer API key, a uniform success/error envelope with a stable error code catalog, Idempotency-Key support, cursor pagination, rate-limit headers, first-class webhooks, and ships an official Model Context Protocol (MCP) server plus typed Python and TypeScript SDKs. Backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Prezent Finops
  primary_unit: user
  service_category: ''
  slug: prezent-finops
  template: false
image: https://teams.prezent.ai/prezent_favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.myprezent.com over HTTP; 11 tools listed.
  name: Prezent MCP Server
  slug: prezent
modified: '2026-07-20'
name: Prezent
nav: Providers
network: true
overview: 'Prezent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Audiences API, AutoGenerator API, File Access API, and 6 more. Tagged areas include Company, Presentations, Generative AI, AI Agents, and Life Sciences.


  The Prezent catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Prezent''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, sandbox, and 36 more developer resources.'
plans:
- name: Prezent Plans Pricing
  plan_count: 4
  slug: prezent-plans-pricing
- name: Prezent Price Estimates
  plan_count: 0
  slug: prezent-price-estimates
random_paper: 16
rate_limits:
- limit_count: 5
  name: Prezent Rate Limits
  slug: prezent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Prezent API Rules
  rule_count: 73
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 8
  slug: prezent-rules
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 12.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.83
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 61.0
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 67.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/prezent/prezent-2026-08-17T081335.png
security:
- kind: authentication
  name: Prezent Authentication
  slug: prezent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prezent Domain Security
  slug: prezent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prezent Trust Center
  slug: prezent-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: Convert a deck to a brand template
  slug: prezent-convert-template
  url: https://artifacts.apis.io/prezent/skills/prezent-convert-template.md
- name: Generate a Prezent presentation
  slug: prezent-generate-presentation
  url: https://artifacts.apis.io/prezent/skills/prezent-generate-presentation.md
slug: prezent
tags:
- Company
- Presentations
- Generative AI
- AI Agents
- Life Sciences
- Content Generation
- Enterprise
- MCP
- Productivity
website: https://prezent.ai
---
