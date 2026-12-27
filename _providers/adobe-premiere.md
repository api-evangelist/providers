---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Adobe Premiere Pro Agentic Access
  operation_count: 28
  slug: adobe-premiere-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 2
apis:
- description: Adobe Premiere Pro extension APIs using UXP (Unified Extensibility Platform) and CEP (Common Extensibility Platform) for building plugins and panels that automate video editing workflows, add custom e
  name: Adobe Premiere Pro API
  slug: adobe-premiere-pro-api
- baseURL: https://developer.adobe.com/premiere-pro/uxp/
  baseurl_source: declared
  description: App-facing APIs for Adobe CC Libraries.
  name: Adobe Premiere Pro Library Service API
  phrasing_intents:
  - id: getLibraries
    intent: List my CC Libraries
    question: Which Creative Cloud Libraries do I have access to?
  - id: createLibraries
    intent: Create a library
    question: How do I create a new Creative Cloud Library?
  - id: getLibrary
    intent: Get a library
    question: What are the details of one Creative Cloud Library?
  - id: headLibrary
    intent: Check a library exists
    question: Can I check whether a Creative Cloud Library exists without downloading it?
  - id: deleteLibrary
    intent: Delete a library
    question: How do I permanently delete a Creative Cloud Library?
  - id: patchLibrary
    intent: Apply several changes to a library
    question: Can I rename a library and change its description in one request?
  - id: unArchiveLibraryElements
    intent: Restore archived library elements
    question: How do I bring back elements I archived from a library?
  - id: deleteLibraryElements
    intent: Permanently delete archived library elements
    question: How do I permanently remove several archived elements from a library?
  phrasing_ops: 19
  slug: adobe-premiere-library-service-api
- baseURL: https://developer.adobe.com/premiere-pro/uxp/
  baseurl_source: declared
  description: App-facing APIs specifically for Adobe CC Library Bookmarks.
  name: Adobe Premiere Pro Library Service - Bookmarks API
  phrasing_intents:
  - id: getBookmarks
    intent: List my library bookmarks
    question: Which library items have I bookmarked?
  - id: addLibraryBookmarks
    intent: Bookmark library items
    question: How do I bookmark a library item for quick access?
  - id: putLibraryBookmark
    intent: Update a library bookmark
    question: Can I rename or edit an existing library bookmark?
  - id: removeLibraryBookmark
    intent: Remove a library bookmark
    question: How do I unbookmark an item?
  phrasing_ops: 4
  slug: adobe-premiere-library-service-bookmarks-api
- baseURL: https://developer.adobe.com/premiere-pro/uxp/
  baseurl_source: declared
  description: App-facing APIs specifically for Adobe CC Public Libraries.
  name: Adobe Premiere Pro Library Service - Public API
  phrasing_intents:
  - id: getPublicLibrary
    intent: Get a public library
    question: Can I fetch the details of a public library by its ID?
  - id: headPublicLibrary
    intent: Check a public library exists
    question: Can I check a public library exists without downloading its data?
  - id: getPublicLibraryElements
    intent: List elements in a public library
    question: Which elements are in a public library?
  - id: getPublicLibraryElement
    intent: Get an element from a public library
    question: Can I fetch one element from a public library?
  phrasing_ops: 4
  slug: adobe-premiere-library-service-public-api
- baseURL: https://cc-libraries.adobe.io
  baseurl_source: declared
  description: Manage library elements (colors, graphics, fonts, etc.)
  name: Adobe Premiere Pro Elements API
  phrasing_intents:
  - id: getLibraryElements
    intent: List elements in a Creative Cloud Library
    question: What colors, brushes and graphics are in a Creative Cloud Library?
  - id: createLibraryElement
    intent: Add an element to a Creative Cloud Library
    question: How do I add a new color swatch to a Creative Cloud Library?
  - id: getLibraryElement
    intent: Get one element from a Creative Cloud Library
    question: What are the details of a specific element in a Creative Cloud Library?
  - id: deleteLibraryElement
    intent: Remove an element from a Creative Cloud Library
    question: How do I remove a graphics element from a Creative Cloud Library?
  phrasing_ops: 4
  slug: adobe-premiere-elements-api
- baseURL: https://cc-libraries.adobe.io
  baseurl_source: declared
  description: Manage Creative Cloud Libraries
  name: Adobe Premiere Pro Libraries API
  phrasing_intents:
  - id: getLibraries
    intent: List Creative Cloud Libraries
    question: Which Creative Cloud Libraries do I have access to?
  - id: createLibrary
    intent: Create a Creative Cloud Library
    question: How do I create a new Creative Cloud Library?
  - id: getLibrary
    intent: Get a Creative Cloud Library
    question: What are the details of one Creative Cloud Library?
  - id: updateLibrary
    intent: Rename a Creative Cloud Library
    question: Can I rename an existing Creative Cloud Library?
  - id: deleteLibrary
    intent: Delete a Creative Cloud Library
    question: How do I delete a Creative Cloud Library?
  phrasing_ops: 5
  slug: adobe-premiere-libraries-api
- baseURL: https://cc-libraries.adobe.io
  baseurl_source: declared
  description: Manage element representations and renditions
  name: Adobe Premiere Pro Representations API
  phrasing_intents:
  - id: getElementRepresentation
    intent: Get a rendition of a library element
    question: Can I fetch a specific rendition of a color swatch in a Creative Cloud Library?
  phrasing_ops: 1
  slug: adobe-premiere-representations-api
arazzos:
- description: Create a library, add an element to it, then read the element back.
  name: Adobe Premiere Add Element to Creative Cloud Library
  slug: adobe-premiere-add-element-to-library-workflow
- description: Resolve a library then list a page of its elements.
  name: Adobe Premiere Catalog Creative Cloud Library Elements
  slug: adobe-premiere-catalog-library-elements-workflow
- description: Resolve an element then fetch one of its representations by id.
  name: Adobe Premiere Fetch Library Element Representation
  slug: adobe-premiere-fetch-element-representation-workflow
- description: Search libraries by name and reuse the match, or create one when none exists.
  name: Adobe Premiere Find or Create Creative Cloud Library
  slug: adobe-premiere-find-or-create-library-workflow
- description: Create a Creative Cloud Library and read it back to confirm it exists.
  name: Adobe Premiere Provision Creative Cloud Library
  slug: adobe-premiere-provision-library-workflow
- description: List a library's elements, delete the first one, then delete the library.
  name: Adobe Premiere Purge Creative Cloud Library
  slug: adobe-premiere-purge-library-workflow
- description: Read a library, update its name, then read it back to confirm the change.
  name: Adobe Premiere Rename and Verify Creative Cloud Library
  slug: adobe-premiere-rename-and-verify-library-workflow
artifact_total: 92
asyncapis:
- description: ''
  name: Adobe Premiere Libraries Webhooks
  slug: adobe-premiere-libraries-webhooks
collections:
- collection_type: postman
  name: Adobe Creative Cloud Libraries API
  slug: postman-adobe-premiere-creative-cloud-libraries
- collection_type: open
  name: Adobe Creative Cloud Libraries API
  slug: open-adobe-premiere-creative-cloud-libraries
- collection_type: open
  name: Adobe Creative Cloud Libraries Elements API
  slug: open-adobe-premiere-elements-api
- collection_type: open
  name: Adobe Creative Cloud Elements Libraries API
  slug: open-adobe-premiere-libraries-api
- collection_type: open
  name: Adobe Creative Cloud Libraries Elements Representations API
  slug: open-adobe-premiere-representations-api
common:
- group: other
  href: https://artifacts.apis.io/adobe-premiere/capabilities/adobe-premiere-capability-edges.yml
  title: Adobe Premiere Pro Business Capability Map
  type: CapabilityMap
  url: capabilities/adobe-premiere-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/adobe-premiere/finops/adobe-premiere-finops.yml
  title: ''
  type: FinOps
  url: finops/adobe-premiere-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/products/premiere.html
- group: agent
  href: https://artifacts.apis.io/adobe-premiere/agentic-access/adobe-premiere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adobe-premiere-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adobe-premiere/security/adobe-premiere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adobe-premiere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adobe-premiere/security/adobe-premiere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adobe-premiere-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adobe-premiere/authentication/adobe-premiere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adobe-premiere-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adobe-premiere/scopes/adobe-premiere-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adobe-premiere-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/adobe-premiere-pro/overview
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-add-element-to-library-workflow.yml
  title: Adobe Premiere Add Element to Creative Cloud Library
  type: Arazzo
  url: arazzo/adobe-premiere-add-element-to-library-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-catalog-library-elements-workflow.yml
  title: Adobe Premiere Catalog Creative Cloud Library Elements
  type: Arazzo
  url: arazzo/adobe-premiere-catalog-library-elements-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-fetch-element-representation-workflow.yml
  title: Adobe Premiere Fetch Library Element Representation
  type: Arazzo
  url: arazzo/adobe-premiere-fetch-element-representation-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-find-or-create-library-workflow.yml
  title: Adobe Premiere Find or Create Creative Cloud Library
  type: Arazzo
  url: arazzo/adobe-premiere-find-or-create-library-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-provision-library-workflow.yml
  title: Adobe Premiere Provision Creative Cloud Library
  type: Arazzo
  url: arazzo/adobe-premiere-provision-library-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-purge-library-workflow.yml
  title: Adobe Premiere Purge Creative Cloud Library
  type: Arazzo
  url: arazzo/adobe-premiere-purge-library-workflow.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/arazzo/adobe-premiere-rename-and-verify-library-workflow.yml
  title: Adobe Premiere Rename and Verify Creative Cloud Library
  type: Arazzo
  url: arazzo/adobe-premiere-rename-and-verify-library-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adobepremierepro
- group: start
  title: ''
  type: Portal
  url: https://developer.adobe.com/premiere-pro/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/premiere-pro/uxp/
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.adobe.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.adobe.com/support/
- group: start
  title: ''
  type: Console
  url: https://developer.adobe.com/console/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adobe
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adobe.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adobe.com/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adobe.com/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/AdobeDevelopers
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.adobe.com/premiere-pro/uxp/introduction/
- group: design
  href: https://artifacts.apis.io/adobe-premiere/rules/adobe-premiere-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/adobe-premiere-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/vocabulary/adobe-premiere-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/adobe-premiere-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/adobe-premiere/packages/adobe-premiere-packages.yml
  title: ''
  type: Packages
  url: packages/adobe-premiere-packages.yml
- group: build
  href: https://artifacts.apis.io/adobe-premiere/packages/adobe-premiere-packages.yml
  title: ''
  type: SDKs
  url: packages/adobe-premiere-packages.yml
- group: agent
  href: https://artifacts.apis.io/adobe-premiere/well-known/adobe-premiere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adobe-premiere-well-known.yml
- group: auth
  href: https://artifacts.apis.io/adobe-premiere/well-known/adobe-premiere-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adobe-premiere-security.txt
- group: auth
  href: https://artifacts.apis.io/adobe-premiere/security/adobe-premiere-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adobe-premiere-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/adobe-premiere/mcp/adobe-premiere-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/adobe-premiere-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adobe-premiere/llms/adobe-premiere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adobe-premiere-llms.txt
- group: other
  href: https://artifacts.apis.io/adobe-premiere/overlays/adobe-premiere-cc-libraries-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adobe-premiere-cc-libraries-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adobe-premiere/overlays/adobe-premiere-elements-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adobe-premiere-elements-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adobe-premiere/overlays/adobe-premiere-libraries-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adobe-premiere-libraries-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adobe-premiere/overlays/adobe-premiere-representations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adobe-premiere-representations-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/conformance/adobe-premiere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adobe-premiere-conformance.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/errors/adobe-premiere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adobe-premiere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/lifecycle/adobe-premiere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adobe-premiere-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adobe-premiere/lifecycle/adobe-premiere-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adobe-premiere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/conventions/adobe-premiere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adobe-premiere-conventions.yml
- group: operate
  href: https://artifacts.apis.io/adobe-premiere/changelog/adobe-premiere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adobe-premiere-changelog.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/data-model/adobe-premiere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adobe-premiere-data-model.yml
- group: design
  href: https://artifacts.apis.io/adobe-premiere/asyncapi/adobe-premiere-libraries-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adobe-premiere-libraries-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/adobe-premiere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/adobe-premiere/plans/adobe-premiere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adobe-premiere-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adobe-premiere/rate-limits/adobe-premiere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adobe-premiere-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.adobe.com/premiere-pro/uxp/ppro-reference/
- group: start
  title: ''
  type: Quickstart
  url: https://developer.adobe.com/premiere-pro/uxp/plugins/tutorials/
- group: operate
  title: ''
  type: HelpCenter
  url: https://forums.creativeclouddeveloper.com/
- group: design
  href: https://artifacts.apis.io/adobe-premiere/json-ld/adobe-premiere-creative-cloud-libraries-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adobe-premiere-creative-cloud-libraries-context.jsonld
created: '2024-01-01'
description: 'Adobe Premiere Pro is a professional non-linear video editor. Its programmable surface has two halves: the Premiere UXP API, an in-process JavaScript DOM for plugins and panels that automate editing, extend the timeline and integrate hardware or media asset management systems inside the desktop application; and the Adobe Creative Cloud Libraries REST API on cc-libraries.adobe.io, which is what a Premiere panel calls over HTTP to read and write shared assets — colors, character styles, graphics, patterns and video — along with an Adobe I/O Events webhook surface for library changes.'
examples:
- key_count: 6
  name: Creative Cloud Libraries Element Example
  slug: creative-cloud-libraries-element-example
- key_count: 2
  name: Creative Cloud Libraries Element Input Example
  slug: creative-cloud-libraries-element-input-example
- key_count: 4
  name: Creative Cloud Libraries Element List Example
  slug: creative-cloud-libraries-element-list-example
- key_count: 6
  name: Creative Cloud Libraries Library Example
  slug: creative-cloud-libraries-library-example
- key_count: 1
  name: Creative Cloud Libraries Library Input Example
  slug: creative-cloud-libraries-library-input-example
- key_count: 4
  name: Creative Cloud Libraries Library List Example
  slug: creative-cloud-libraries-library-list-example
- key_count: 1
  name: Creative Cloud Libraries Links Example
  slug: creative-cloud-libraries-links-example
- key_count: 3
  name: Creative Cloud Libraries Representation Example
  slug: creative-cloud-libraries-representation-example
features:
- description: Build next-generation Premiere Pro plugins using the Unified Extensibility Platform (UXP) with modern HTML, CSS, and JavaScript.
  name: UXP Plugin Development
- description: Create custom workspace panels using Common Extensibility Platform (CEP) with HTML, CSS, and JavaScript for legacy support.
  name: CEP Panel Integration
- description: Build powerful low-level integrations with codec support, custom effects, and hardware communication using the C++ SDK.
  name: C++ SDK Extensions
- description: Programmatically access and manage shared design assets including colors, graphics, fonts, and video via REST API.
  name: Creative Cloud Libraries Access
- description: Automate complex video editing tasks, batch processing, and project management within Premiere Pro.
  name: Workflow Automation
- description: Integrate Premiere Pro with external media asset management systems, hardware controllers, and cloud services.
  name: Third-Party Integration
finops:
- has_sources: true
  method: derived
  name: Adobe Premiere Pro Finops
  primary_unit: ''
  service_category: ''
  slug: adobe-premiere-finops
  template: true
image: /assets/icons/adobe-premiere.png
integrations:
- description: Deep integration with After Effects for motion graphics and VFX roundtrip workflows via Dynamic Link.
  name: Adobe After Effects
- description: Send audio clips and sequences to Audition for advanced audio editing and roundtrip import.
  name: Adobe Audition
- description: Real-time collaboration and review workflows integrated directly into Premiere Pro via Frame.io panel.
  name: Frame.io
- description: Visual effects and motion graphics plugins including Sapphire, Continuum, and Mocha Pro.
  name: Boris FX
- description: Motion graphics and 3D rendering integration for titles and compositing.
  name: Maxon Cinema 4D
- description: AAF and project interchange for cross-platform editorial workflows.
  name: Avid Media Composer
- description: Cross-cloud file sharing and collaboration for media asset management.
  name: Iconik
json_schemas:
- name: AsyncResponsePayload
  property_count: 2
  slug: adobe-premiere-async-response-payload
- name: BookmarksPayload
  property_count: 1
  slug: adobe-premiere-bookmarks-payload
- name: DbLibraryBookmarks
  property_count: 2
  slug: adobe-premiere-db-library-bookmarks
- name: DbLibraryElementData
  property_count: 18
  slug: adobe-premiere-db-library-element-data
- name: DbLibraryInfo
  property_count: 31
  slug: adobe-premiere-db-library-info
- name: ElementListPayload
  property_count: 3
  slug: adobe-premiere-element-list-payload
- name: LibraryElementsInfo
  property_count: 4
  slug: adobe-premiere-library-elements-info
- name: LibraryInput
  property_count: 1
  slug: adobe-premiere-library-input
- name: LibraryList
  property_count: 4
  slug: adobe-premiere-library-list
- name: Library
  property_count: 6
  slug: adobe-premiere-library
- name: PostLibraryElementsPayload
  property_count: 9
  slug: adobe-premiere-post-library-elements-payload
- name: Representation
  property_count: 3
  slug: adobe-premiere-representation
- name: USSSearchPayload
  property_count: 20
  slug: adobe-premiere-usssearch-payload
- name: USSSearchResponse
  property_count: 3
  slug: adobe-premiere-usssearch-response
- name: ElementInput
  property_count: 2
  slug: creative-cloud-libraries-element-input
- name: ElementList
  property_count: 4
  slug: creative-cloud-libraries-element-list
- name: Element
  property_count: 6
  slug: creative-cloud-libraries-element
- name: LibraryInput
  property_count: 1
  slug: creative-cloud-libraries-library-input
- name: LibraryList
  property_count: 4
  slug: creative-cloud-libraries-library-list
- name: Library
  property_count: 6
  slug: creative-cloud-libraries-library
- name: Links
  property_count: 1
  slug: creative-cloud-libraries-links
- name: Representation
  property_count: 3
  slug: creative-cloud-libraries-representation
json_structures:
- name: Creative Cloud Libraries Element Input Structure
  property_count: 2
  slug: creative-cloud-libraries-element-input-structure
- name: Creative Cloud Libraries Element List Structure
  property_count: 4
  slug: creative-cloud-libraries-element-list-structure
- name: Creative Cloud Libraries Element Structure
  property_count: 6
  slug: creative-cloud-libraries-element-structure
- name: Creative Cloud Libraries Library Input Structure
  property_count: 1
  slug: creative-cloud-libraries-library-input-structure
- name: Creative Cloud Libraries Library List Structure
  property_count: 4
  slug: creative-cloud-libraries-library-list-structure
- name: Creative Cloud Libraries Library Structure
  property_count: 6
  slug: creative-cloud-libraries-library-structure
- name: Creative Cloud Libraries Links Structure
  property_count: 1
  slug: creative-cloud-libraries-links-structure
- name: Creative Cloud Libraries Representation Structure
  property_count: 3
  slug: creative-cloud-libraries-representation-structure
jsonld:
- class_count: 11
  name: Adobe Premiere Creative Cloud Libraries Context
  property_count: 12
  slug: adobe-premiere-creative-cloud-libraries-context
layout: provider
modified: '2026-04-19'
name: Adobe Premiere Pro
nav: Providers
network: true
overview: 'Adobe Premiere Pro publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Library Service API, Library Service - Bookmarks API, Library Service - Public API, and 4 more. Tagged areas include Adobe, Automation, Creative Cloud, Media, and Premiere Pro.


  The Adobe Premiere Pro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Adobe Premiere Pro''s developer surface includes authentication, developer portal, documentation, engineering blog, support, developer console, YouTube channel, and 49 more developer resources.'
plans:
- name: Adobe Premiere Pro Plans Pricing
  plan_count: 0
  slug: adobe-premiere-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Adobe Premiere Pro Rate Limits
  slug: adobe-premiere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Adobe Premiere Pro — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: adobe-premiere-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Adobe Premiere Pro API Rules
  rule_count: 33
  severity_counts:
    error: 16
    hint: 0
    info: 0
    warn: 17
  slug: adobe-premiere-spectral-rules
scopes:
- name: Adobe Premiere Pro Scopes
  scope_count: 4
  slug: adobe-premiere-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.65
  coverage:
    artifact_dirs: 40
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 45.5
    contract_quality: 69.2
    developer_ergonomics: 72.7
    discoverability: 83.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adobe-premiere/adobe-premiere-2026-06-20T165010.png
security:
- kind: authentication
  name: Adobe Premiere Pro Authentication
  slug: adobe-premiere-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Adobe Premiere Pro Domain Security
  slug: adobe-premiere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Premiere Pro Vulnerability Disclosure
  slug: adobe-premiere-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: adobe-premiere-add-element-to-library
  slug: adobe-premiere-add-element-to-library
  url: https://artifacts.apis.io/adobe-premiere/skills/adobe-premiere-add-element-to-library.md
- name: adobe-premiere-archive-and-restore-elements
  slug: adobe-premiere-archive-and-restore-elements
  url: https://artifacts.apis.io/adobe-premiere/skills/adobe-premiere-archive-and-restore-elements.md
- name: adobe-premiere-list-libraries
  slug: adobe-premiere-list-libraries
  url: https://artifacts.apis.io/adobe-premiere/skills/adobe-premiere-list-libraries.md
- name: adobe-premiere-subscribe-to-library-events
  slug: adobe-premiere-subscribe-to-library-events
  url: https://artifacts.apis.io/adobe-premiere/skills/adobe-premiere-subscribe-to-library-events.md
slug: adobe-premiere
tags:
- Adobe
- Automation
- Creative Cloud
- Media
- Premiere Pro
- Video Editing
- Video Production
use_cases:
- description: Build plugins that automatically generate and insert captions into video timelines using speech-to-text APIs.
  name: Automated Caption Generation
- description: Connect Premiere Pro to MAM systems for automated ingest, proxy workflows, and metadata management.
  name: Media Asset Management Integration
- description: Create workspace panels that surface brand-approved assets from Creative Cloud Libraries directly in Premiere Pro.
  name: Custom Branding Panel
- description: Automate batch export of sequences to multiple formats and destinations using CEP scripting.
  name: Batch Video Export
- description: Integrate AI/ML services for automatic cut detection, scene analysis, and intelligent timeline assembly.
  name: AI-Powered Editing
- description: Connect editing consoles, color grading hardware, and custom input devices to Premiere Pro workflows.
  name: Hardware Controller Integration
website: https://www.adobe.com/products/premiere.html
---
