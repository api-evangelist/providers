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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Jasper Agentic Access
  operation_count: 65
  slug: jasper-da-com-agentic-access
  summary_line: 65 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Attachments API from Jasper — 1 operation(s) for attachments.
  name: Jasper Attachments API
  phrasing_intents:
  - id: createAttachment
    intent: Create a temporary attachment for context
    question: How do I upload a file to use as context on a generation request?
  phrasing_ops: 1
  slug: jasper-da-com-attachments-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Audiences API from Jasper — 2 operation(s) for audiences.
  name: Jasper Audiences API
  phrasing_intents:
  - id: getAllAudiences
    intent: List audiences in the workspace
    question: Which audiences exist in my Jasper workspace?
  - id: getAudienceById
    intent: Get one audience by ID
    question: How do I look up a single audience by its ID?
  phrasing_ops: 2
  slug: jasper-da-com-audiences-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Command API from Jasper — 1 operation(s) for command.
  name: Jasper Command API
  phrasing_intents:
  - id: command
    intent: Run a command to generate AI output
    question: How do I send a command to Jasper and get an AI output back?
  phrasing_ops: 1
  slug: jasper-da-com-command-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Context Sources API from Jasper — 2 operation(s) for context sources.
  name: Jasper Context Sources API
  phrasing_intents:
  - id: createContextSource
    intent: Create a context source
    question: How do I upload a file so it can be attached to a product?
  - id: getContextSourceById
    intent: Get a context source
    question: What type and name is a context source?
  phrasing_ops: 2
  slug: jasper-da-com-context-sources-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Documents API from Jasper — 2 operation(s) for documents.
  name: Jasper Documents API
  phrasing_intents:
  - id: getAllDocuments
    intent: List documents in my workspace
    question: Which documents exist in my Jasper workspace?
  - id: createDocument
    intent: Create a document
    question: How do I create a new document in Jasper?
  - id: getDocumentById
    intent: Get a document by ID
    question: How do I fetch one document by its ID?
  - id: updateDocument
    intent: Update a document
    question: How do I change the content of an existing document?
  - id: deleteDocumentById
    intent: Delete a document by ID
    question: How do I delete a document from my workspace?
  phrasing_ops: 5
  slug: jasper-da-com-documents-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The GEO API from Jasper — 8 operation(s) for geo.
  name: Jasper GEO API
  phrasing_intents:
  - id: listAnalyses
    intent: List GEO analyses
    question: Which GEO analyses have I set up?
  - id: createAnalysis
    intent: Create a GEO website analysis
    question: How do I set up a GEO analysis of my competitors' brand share of voice?
  - id: listAnalysisSummaries
    intent: Summarize GEO analyses
    question: What are my competitor brand share scores and recommendations per GEO analysis?
  - id: getAnalysis
    intent: Get a GEO analysis
    question: What settings does a GEO analysis use?
  - id: updateAnalysis
    intent: Update a GEO analysis
    question: Can I change the schedule of an existing GEO analysis?
  - id: deleteAnalysis
    intent: Delete a GEO analysis
    question: How do I stop a GEO analysis and remove it?
  - id: listRuns
    intent: List runs of a GEO analysis
    question: What runs have been done for a GEO analysis?
  - id: getRun
    intent: Get a GEO run
    question: What did a GEO analysis run find?
  phrasing_ops: 11
  slug: jasper-da-com-geo-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Image Templates API from Jasper — 1 operation(s) for image templates.
  name: Jasper Image Templates API
  phrasing_intents:
  - id: renderImageTemplate
    intent: Render an HTML template to an image
    question: How do I turn an HTML template into a rendered image with Jasper?
  phrasing_ops: 1
  slug: jasper-da-com-image-templates-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Images API from Jasper — 8 operation(s) for images.
  name: Jasper Images API
  phrasing_intents:
  - id: cleanup
    intent: Clean unwanted elements out of an image
    question: How do I remove a distracting object from a photo using a mask?
  - id: decompose
    intent: Break an image into its constituent layers
    question: Can I separate the subject, background and other layers of a photo into individual images?
  - id: packshotCompositing
    intent: Composite a product shot on a background
    question: Can I add a drop shadow and reflection to a product photo?
  - id: removeBackground
    intent: Cut out the subject with a transparent background
    question: How do I isolate the main subject of a photo and make the background transparent?
  - id: removeText
    intent: Remove text overlaid on an image
    question: How do I remove text that was typed over a photo while keeping the texture?
  - id: replaceBackground
    intent: Replace a background with a generated scene
    question: How do I put a product into a new background described by a text prompt?
  - id: uncrop
    intent: Extend an image beyond its edges
    question: How do I extend a photo on the left, right, up or down with generated content?
  - id: upscale
    intent: Upscale an image to a target size
    question: How do I make a low-resolution image larger at a specific width and height?
  phrasing_ops: 8
  slug: jasper-da-com-images-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Knowledge API from Jasper — 3 operation(s) for knowledge.
  name: Jasper Knowledge API
  phrasing_intents:
  - id: uploadKnowledgeDocument
    intent: Add a file as a knowledge item
    question: How do I add a PDF or doc to my knowledge base?
  - id: getKnowledgeDocuments
    intent: List knowledge items in the workspace
    question: Which knowledge items are available in my workspace?
  - id: searchKnowledge
    intent: Find knowledge items by natural language query
    question: Can I search my knowledge base with a question instead of keywords?
  - id: getKnowledgeDocument
    intent: Get a knowledge item by ID
    question: What are the details of a specific knowledge item?
  - id: updateKnowledgeDocument
    intent: Update a knowledge item
    question: Can I change the summary or tags of an existing knowledge item?
  - id: deleteKnowledgeDocument
    intent: Delete a knowledge item
    question: How do I remove a knowledge item I no longer need?
  phrasing_ops: 6
  slug: jasper-da-com-knowledge-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Products API from Jasper — 3 operation(s) for products.
  name: Jasper Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I create a new product with a name and images?
  - id: getAllProducts
    intent: List products in the workspace
    question: What products are in my Jasper workspace?
  - id: getProductAttributes
    intent: List the product schema attributes
    question: What attributes does the product schema support?
  - id: getProductById
    intent: Retrieve a product by ID
    question: How do I look up one product by its ID?
  - id: updateProduct
    intent: Update a product's attributes
    question: How do I change a product's name or images?
  - id: deleteProduct
    intent: Delete a product by ID
    question: How do I delete a product from my workspace?
  phrasing_ops: 6
  slug: jasper-da-com-products-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Projects API from Jasper — 2 operation(s) for projects.
  name: Jasper Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a new project
    question: How do I create a new project in my workspace?
  - id: getProjects
    intent: List projects in the workspace
    question: Which projects exist in my workspace?
  - id: getProjectById
    intent: Retrieve a project by ID
    question: How do I fetch one project by its ID?
  - id: deleteProject
    intent: Delete a project by ID
    question: How do I delete a project from my workspace?
  - id: updateProject
    intent: Update a project by ID
    question: How do I change a project's settings or access level?
  phrasing_ops: 5
  slug: jasper-da-com-projects-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Styles API from Jasper — 2 operation(s) for styles.
  name: Jasper Styles API
  phrasing_intents:
  - id: getStyle
    intent: List style guides in the workspace
    question: Which style guides are available to my workspace?
  - id: getStyleById
    intent: Get a style guide by ID
    question: How do I fetch one style guide by its ID?
  phrasing_ops: 2
  slug: jasper-da-com-styles-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Tasks API from Jasper — 4 operation(s) for tasks.
  name: Jasper Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List agent tasks
    question: What agent tasks are available in my workspace?
  - id: getTaskById
    intent: Get an agent task
    question: How do I look up one agent task by its ID?
  - id: runTask
    intent: Run an agent task
    question: How do I run an agent task with my own context items?
  - id: runTaskStream
    intent: Run an agent task with streaming output
    question: Can I get an agent task's output as it's generated instead of waiting for the full response?
  phrasing_ops: 4
  slug: jasper-da-com-tasks-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Templates API from Jasper — 3 operation(s) for templates.
  name: Jasper Templates API
  phrasing_intents:
  - id: getAllTemplates
    intent: List all templates in my workspace
    question: Which default and custom templates are available in my workspace?
  - id: getTemplate
    intent: Get one template by ID
    question: How do I fetch a single template by its ID?
  - id: completeTemplate
    intent: Run a template to generate AI output
    question: How do I generate content by running a template with my inputs?
  phrasing_ops: 3
  slug: jasper-da-com-templates-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Usage API from Jasper — 1 operation(s) for usage.
  name: Jasper Usage API
  phrasing_intents:
  - id: usage
    intent: Get API usage for a date range
    question: How many content generation requests did my workspace make last month?
  phrasing_ops: 1
  slug: jasper-da-com-usage-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Users API from Jasper — 2 operation(s) for users.
  name: Jasper Users API
  phrasing_intents:
  - id: getAllUsers
    intent: List users in the workspace
    question: Who are all the users in my Jasper workspace?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up one user's details from their ID?
  phrasing_ops: 2
  slug: jasper-da-com-users-api
- baseURL: https://api.jasper.ai
  baseurl_source: spec
  description: The Voices API from Jasper — 2 operation(s) for voices.
  name: Jasper Voices API
  phrasing_intents:
  - id: createTone
    intent: Create a personal voice
    question: How do I create a personal voice for my AI outputs?
  - id: getAllTones
    intent: List personal voices
    question: Which personal voices have I created?
  - id: getTone
    intent: Get a personal voice
    question: What settings does one of my personal voices have?
  - id: updateTone
    intent: Update a personal voice
    question: Can I change the description of an existing personal voice?
  - id: deleteTone
    intent: Delete a personal voice
    question: How do I delete a personal voice I no longer use?
  phrasing_ops: 5
  slug: jasper-da-com-voices-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/jasper-da-com/capabilities/jasper-da-com-capability-edges.yml
  title: Jasper Business Capability Map
  type: CapabilityMap
  url: capabilities/jasper-da-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jasper-da-com/agentic-access/jasper-da-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jasper-da-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/jasper-da-com/plans/jasper-da-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jasper-da-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jasper-da-com/rules/jasper-da-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jasper-da-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jasper-da-com/json-ld/jasper-da-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jasper-da-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jasper-da-com/vocabulary/jasper-da-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jasper-da-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jasper-da-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jasper-da-com/data-model/jasper-da-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jasper-da-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/jasper-da-com/conventions/jasper-da-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jasper-da-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/jasper-da-com/conventions/jasper-da-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jasper-da-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.jasper.ai/trust
- group: design
  href: https://artifacts.apis.io/jasper-da-com/errors/jasper-da-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jasper-da-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jasper-da-com/conformance/jasper-da-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jasper-da-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jasper-da-com/llms/jasper-da-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jasper-da-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jasper-da-com/well-known/jasper-da-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jasper-da-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jasper-da-com/hosts/jasper-da-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jasper-da-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jasper-da-com/vendors/jasper-da-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jasper-da-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jasper.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.jasper.ai/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.jasper.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jasper.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jasper.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.jasper.ai/press
- group: company
  title: ''
  type: Blog
  url: https://www.jasper.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.jasper.ai/
- group: auth
  href: https://artifacts.apis.io/jasper-da-com/scopes/jasper-da-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jasper-da-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/jasper-da-com/authentication/jasper-da-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jasper-da-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jasper-da-com/security/jasper-da-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jasper-da-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jasper-da-com/security/jasper-da-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jasper-da-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jasper-da-com/security/jasper-da-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jasper-da-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jasper.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.jasper.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.jasper.ai/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gojasper
- group: commercial
  href: https://artifacts.apis.io/jasper-da-com/terms/jasper-da-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jasper-da-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jasper-da-com/privacy/jasper-da-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jasper-da-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jasper-da-com/compliance/jasper-da-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jasper-da-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/jasper-da-com/eligibility/jasper-da-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jasper-da-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jasper-da-com/ai-preferences/jasper-da-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jasper-da-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jasper.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.jasper.ai/.well-known/agent-skills/index.json
created: '2026-10-22'
description: Jasper provides an AI-powered platform that helps marketers create, optimize, and automate content and campaigns. It offers intelligent agents that can generate copy, plan strategies, and execute end‑to‑end marketing workflows, delivering speed, control, and measurable impact for businesses of all sizes.
finops:
- has_sources: true
  method: derived
  name: Jasper Finops
  primary_unit: seat
  service_category: ''
  slug: jasper-da-com-finops
  template: false
image: https://cdn.prod.website-files.com/6807ee8d73c233fb82842313/6846454bda26628fcf51d54c_9650916b48ce089735bcc21cc8e43f2f_OpenGraph%20-%20Home.png
jsonld:
- class_count: 120
  name: Jasper Da Com Context
  property_count: 155
  slug: jasper-da-com-context
layout: provider
modified: '2026-10-22'
name: Jasper
nav: Providers
network: true
overview: 'Jasper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Attachments API, Audiences API, Command API, and 14 more. Tagged areas include Artificial Intelligence, Marketing, Automation, Content, and Platform.


  The Jasper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jasper''s developer surface includes support, pricing, engineering blog, documentation, authentication, API reference, and 35 more developer resources.'
plans:
- name: Jasper Plans Pricing
  plan_count: 3
  slug: jasper-da-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Jasper API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 2
  slug: jasper-da-com-rules
scopes:
- name: Jasper Scopes
  scope_count: 2
  slug: jasper-da-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.71
  coverage:
    artifact_dirs: 38
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 36.6
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jasper-da-com/jasper-da-com-2026-11-03T134141.png
security:
- kind: authentication
  name: Jasper Authentication
  slug: jasper-da-com-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Jasper Domain Security
  slug: jasper-da-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jasper Vulnerability Disclosure
  slug: jasper-da-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Jasper Trust Center
  slug: jasper-da-com-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: jasper-da-com-create-and-retrieve-project
  slug: jasper-da-com-create-and-retrieve-project
  url: https://artifacts.apis.io/jasper-da-com/skills/jasper-da-com-create-and-retrieve-project.md
- name: jasper-da-com-documents-workflow
  slug: jasper-da-com-documents-workflow
  url: https://artifacts.apis.io/jasper-da-com/skills/jasper-da-com-documents-workflow.md
- name: jasper-da-com-product-create-and-retrieve
  slug: jasper-da-com-product-create-and-retrieve
  url: https://artifacts.apis.io/jasper-da-com/skills/jasper-da-com-product-create-and-retrieve.md
- name: jasper-da-com-run-task-sequence
  slug: jasper-da-com-run-task-sequence
  url: https://artifacts.apis.io/jasper-da-com/skills/jasper-da-com-run-task-sequence.md
- name: jasper-da-com-run-template
  slug: jasper-da-com-run-template
  url: https://artifacts.apis.io/jasper-da-com/skills/jasper-da-com-run-template.md
slug: jasper-da-com
tags:
- Artificial Intelligence
- Marketing
- Automation
- Content
- Platform
- Company
website: https://www.jasper.ai
---
