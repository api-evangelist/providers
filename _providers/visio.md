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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Microsoft Visio API Agentic Access
  operation_count: 13
  slug: visio-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- description: Access and manipulate Visio files stored in OneDrive and SharePoint through Microsoft Graph. While direct Visio-specific REST endpoints are limited, Microsoft Graph provides file management capabiliti
  name: Microsoft Graph Visio API
  slug: microsoft-graph-visio-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for controlling the Visio application host settings
  name: Microsoft Visio API Application API
  phrasing_intents:
  - id: getApplication
    intent: Get Visio application settings
    question: Are the toolbars visible in my embedded Visio session?
  - id: updateApplication
    intent: Hide or show the Visio toolbars
    question: Can I hide the toolbars in an embedded Visio session?
  phrasing_ops: 2
  slug: visio-application-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for reading and managing shape comments
  name: Microsoft Visio API Comments API
  phrasing_intents:
  - id: listShapeComments
    intent: List comments on a shape
    question: Who commented on a particular shape in my Visio diagram?
  phrasing_ops: 1
  slug: visio-comments-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for accessing and managing Visio document properties and views
  name: Microsoft Visio API Documents API
  phrasing_intents:
  - id: getDocument
    intent: Get the Visio document in the session
    question: Which Visio document is loaded in the embedded session?
  phrasing_ops: 1
  slug: visio-documents-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for accessing hyperlinks attached to shapes
  name: Microsoft Visio API Hyperlinks API
  phrasing_intents:
  - id: listShapeHyperlinks
    intent: List hyperlinks on a shape
    question: Which hyperlinks are attached to a shape in my Visio diagram?
  phrasing_ops: 1
  slug: visio-hyperlinks-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for listing and managing pages within a Visio document
  name: Microsoft Visio API Pages API
  phrasing_intents:
  - id: listPages
    intent: List pages in a Visio document
    question: Which pages exist in my Visio diagram?
  - id: getPage
    intent: Get a page by name
    question: How do I read the shapes and view settings of one named page?
  - id: getActivePage
    intent: Get the active Visio page
    question: Which page is currently active in my Visio diagram?
  - id: updatePageView
    intent: Zoom or scroll a Visio page
    question: How do I zoom a Visio page to a specific percentage?
  phrasing_ops: 4
  slug: visio-pages-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for reading structured data associated with shapes
  name: Microsoft Visio API Shape Data API
  phrasing_intents:
  - id: listShapeDataItems
    intent: List a shape's structured data items
    question: What structured data is stored on a shape in a Visio diagram?
  phrasing_ops: 1
  slug: visio-shape-data-api
- baseURL: https://appsforoffice.microsoft.com/embedded/1.0
  baseurl_source: declared
  description: Operations for accessing and managing shapes on a Visio page
  name: Microsoft Visio API Shapes API
  phrasing_intents:
  - id: listShapes
    intent: List shapes on a Visio page
    question: What shapes are on a Visio page?
  - id: getShape
    intent: Get one shape on a Visio page
    question: How do I read the text and data of a single shape?
  - id: updateShapeView
    intent: Highlight or change a shape's tooltip
    question: How do I highlight a shape in Visio?
  phrasing_ops: 3
  slug: visio-shapes-api
- description: JavaScript API for building add-ins and extending Visio functionality in the browser with access to documents, pages, shapes, and comments.
  name: Visio JavaScript API
  slug: visio-javascript-api
artifact_total: 54
collections:
- collection_type: postman
  name: Visio JavaScript Application API
  slug: postman-visio-application-api
- collection_type: postman
  name: Visio JavaScript Application Comments API
  slug: postman-visio-comments-api
- collection_type: postman
  name: Visio JavaScript Application Documents API
  slug: postman-visio-documents-api
- collection_type: postman
  name: Visio JavaScript Application Hyperlinks API
  slug: postman-visio-hyperlinks-api
- collection_type: postman
  name: Visio JavaScript Application Pages API
  slug: postman-visio-pages-api
- collection_type: postman
  name: Visio JavaScript Application Shape Data API
  slug: postman-visio-shape-data-api
- collection_type: postman
  name: Visio JavaScript Application Shapes API
  slug: postman-visio-shapes-api
- collection_type: open
  name: Visio JavaScript Application API
  slug: open-visio-application-api
- collection_type: open
  name: Visio JavaScript Application Comments API
  slug: open-visio-comments-api
- collection_type: open
  name: Visio JavaScript Application Documents API
  slug: open-visio-documents-api
- collection_type: open
  name: Visio JavaScript Application Hyperlinks API
  slug: open-visio-hyperlinks-api
- collection_type: open
  name: Visio JavaScript API
  slug: open-visio-javascript
- collection_type: open
  name: Visio JavaScript Application Pages API
  slug: open-visio-pages-api
- collection_type: open
  name: Visio JavaScript Application Shape Data API
  slug: open-visio-shape-data-api
- collection_type: open
  name: Visio JavaScript Application Shapes API
  slug: open-visio-shapes-api
common:
- group: build
  href: https://artifacts.apis.io/visio/packages/visio-packages.yml
  title: ''
  type: Packages
  url: packages/visio-packages.yml
- group: design
  href: https://artifacts.apis.io/visio/rules/visio-rules.yml
  title: ''
  type: Spectral
  url: rules/visio-rules.yml
- group: design
  href: https://artifacts.apis.io/visio/rules/visio-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/visio-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/visio/data-model/visio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visio-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/visio/errors/visio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visio/conformance/visio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/visio/llms/visio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visio-llms.txt
- group: auth
  href: https://artifacts.apis.io/visio/well-known/visio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/visio-security.txt
- group: agent
  href: https://artifacts.apis.io/visio/well-known/visio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visio-well-known.yml
- group: other
  href: https://artifacts.apis.io/visio/hosts/visio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/visio-hosts.yml
- group: other
  href: https://artifacts.apis.io/visio/vendors/visio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/visio-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/visio/security/visio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/visio-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/visio/plans/visio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/visio/rate-limits/visio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/visio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/visio/finops/visio-finops.yml
  title: ''
  type: FinOps
  url: finops/visio-finops.yml
- group: auth
  href: https://artifacts.apis.io/visio/scopes/visio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/visio-scopes.yml
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/visio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficeDev
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-visio-api/overview
- group: agent
  href: https://artifacts.apis.io/visio/agentic-access/visio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/visio/security/visio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/visio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/visio/security/visio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/visio/authentication/visio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visio-authentication.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/microsoft-365
- group: operate
  title: ''
  type: StatusPage
  url: https://status.office.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/microsoft-365/visio/microsoft-visio-plans-and-pricing-compare-visio-options
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/microsoft365dev/
- group: docs
  href: https://artifacts.apis.io/visio/openapi/_original/visio-javascript-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/visio-javascript-openapi.yml
- group: docs
  href: https://artifacts.apis.io/visio/json-schema/visio-shape-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/visio-shape-schema.json
- group: docs
  href: https://artifacts.apis.io/visio/json-schema/visio-page-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/visio-page-schema.json
- group: design
  href: https://artifacts.apis.io/visio/json-structure/visio-shape-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/visio-shape-structure.json
- group: design
  href: https://artifacts.apis.io/visio/json-ld/visio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/visio-context.jsonld
- group: design
  href: https://artifacts.apis.io/visio/vocabulary/visio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/visio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/visio/rules/visio-rules.yml
  title: ''
  type: SpectralRules
  url: rules/visio-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/visio/terms/visio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/visio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/visio/eligibility/visio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/visio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/visio/ai-preferences/visio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/visio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/visio/data-license/visio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/visio-data-license.yml
coverage:
  checked: '2026-11-05'
  detail: Visio exposes only a client-side Office.js object model loaded from appsforoffice.microsoft.com/embedded/1.0/visio-web-embedded.js; Microsoft publishes no REST/OpenAPI contract for it and Graph has no Visio resource (learn.microsoft.com/en-us/graph/api/resources/visio 404).
  evidence:
  - status: 200
    url: https://appsforoffice.microsoft.com/embedded/1.0/visio-web-embedded.js
  - status: 404
    url: https://learn.microsoft.com/en-us/graph/api/resources/visio
  - status: 200
    url: https://learn.microsoft.com/en-us/javascript/api/visio
  reason: no-machine-readable-spec
  state: unreadable
created: '2024'
description: Microsoft Visio provides APIs for creating, editing, and managing Visio diagrams and drawings. The Visio JavaScript API enables developers to build Office Add-ins that interact with Visio diagrams embedded in SharePoint Online pages, accessing document elements such as pages, shapes, hyperlinks, comments, and shape data. Visio APIs support programmatic diagram manipulation, visual overlay creation, mouse event handling, and data visualization workflows.
examples:
- key_count: 2
  name: Microsoft Visio API Javascript Listpages Example
  slug: visio-javascript-listPages-example
- key_count: 2
  name: Microsoft Visio API Javascript Listshapes Example
  slug: visio-javascript-listShapes-example
finops:
- has_sources: true
  method: derived
  name: Microsoft Visio API Finops
  primary_unit: user
  service_category: ''
  slug: visio-finops
  template: false
image: https://www.microsoft.com/en-us/microsoft-365/visio/visio-logo.png
json_schemas:
- name: Application
  property_count: 1
  slug: visio-application
- name: ApplicationUpdate
  property_count: 1
  slug: visio-application-update
- name: CommentCollection
  property_count: 1
  slug: visio-comment-collection
- name: Document
  property_count: 4
  slug: visio-document
- name: HyperlinkCollection
  property_count: 1
  slug: visio-hyperlink-collection
- name: PageCollection
  property_count: 1
  slug: visio-page-collection
- name: Visio Page
  property_count: 6
  slug: visio-page
- name: PageView
  property_count: 1
  slug: visio-page-view
- name: PageViewUpdate
  property_count: 1
  slug: visio-page-view-update
- name: ShapeCollection
  property_count: 1
  slug: visio-shape-collection
- name: ShapeDataItemCollection
  property_count: 1
  slug: visio-shape-data-item-collection
- name: Visio Shape
  property_count: 9
  slug: visio-shape
- name: ShapeView
  property_count: 2
  slug: visio-shape-view
- name: ShapeViewUpdate
  property_count: 2
  slug: visio-shape-view-update
json_structures:
- name: Microsoft Visio API Shape Structure
  property_count: 0
  slug: visio-shape-structure
jsonld:
- class_count: 35
  name: Visio Context
  property_count: 8
  slug: visio-context
layout: provider
modified: '2026-11-05'
name: Microsoft Visio API
nav: Providers
network: true
overview: 'Microsoft Visio API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Application API, Comments API, Documents API, and 6 more. Tagged areas include Business Process, Collaboration, Diagramming, Enterprise, and Flowcharts.


  The Microsoft Visio API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Microsoft Visio API''s developer surface includes changelog, getting-started guide, documentation, support, authentication, pricing, engineering blog, and 41 more developer resources.'
plans:
- name: Microsoft Visio API Plans Pricing
  plan_count: 5
  slug: visio-plans-pricing
- name: Microsoft Visio API Price Estimates
  plan_count: 0
  slug: visio-price-estimates
random_paper: 34
rate_limits:
- limit_count: 5
  name: Microsoft Visio API Rate Limits
  slug: visio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Visio API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: visio-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Microsoft Visio API API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 6
  slug: visio-rules
scopes:
- name: Microsoft Visio API Scopes
  scope_count: 2
  slug: visio-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.38
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 64.0
    discoverability: 85.7
    operational_transparency: 42.9
  previous_composite: 68.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/visio/visio-2026-06-20T201052.png
security:
- kind: authentication
  name: Microsoft Visio API Authentication
  slug: visio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Microsoft Visio API Domain Security
  slug: visio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Visio API Vulnerability Disclosure
  slug: visio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Visio API Trust Center
  slug: visio-trust-center
  summary_line: GDPR
slug: visio
tags:
- Business Process
- Collaboration
- Diagramming
- Enterprise
- Flowcharts
- Microsoft 365
- Visualization
website: https://www.microsoft.com/
---
