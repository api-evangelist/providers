---
access_model:
  confidence: high
  label: Paid · 14-day free trial · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - https://www.archbee.com/pricing
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Archbee Agentic Access
  operation_count: 31
  slug: archbee-agentic-access
  summary_line: 31 operations · 21 acting · 1 human-in-the-loop
api_count: 11
apis:
- description: 'Archbee''s Model Context Protocol server, shipped in two deployments: a hosted remote endpoint at https://api.archbee.com/api/public-mcp-ds/sse that an MCP client connects to over OAuth 2.1 (dynamic cl'
  name: Archbee MCP Server
  slug: archbee-mcp-server
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Magic-link access requests for gated portals
  name: Archbee Access Control API
  phrasing_intents:
  - id: requestMagicLinkAccess
    intent: Request magic-link access to a docs space
    question: How can a reader ask to be let into a magic-link protected Archbee docs portal?
  phrasing_ops: 1
  slug: archbee-access-control-api
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Sync and inspect an imported OpenAPI reference
  name: Archbee API Reference API
  phrasing_intents:
  - id: infoOpenApiDocument
    intent: Get info about an imported OpenAPI tree
    question: How do I see details about an OpenAPI reference I already imported into my docs?
  - id: syncOpenApiDocument
    intent: Import or re-sync an OpenAPI file as API reference
    question: How do I push an updated OpenAPI spec so my API reference docs refresh?
  phrasing_ops: 2
  slug: archbee-api-reference-api
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Create, read, update, delete and search documents
  name: Archbee Documents API
  phrasing_intents:
  - id: deleteDocument
    intent: Permanently delete a document
    question: How do I permanently remove a doc from my documentation?
  - id: getDocument
    intent: Retrieve a document's content
    question: How do I fetch the contents of a single Archbee doc by its id?
  - id: updateCreateDocument
    intent: Create or update a document
    question: How do I write new markdown content into a doc, creating it if it doesn't exist yet?
  - id: searchDocument
    intent: Search documents or ask the docs AI
    question: How can I search across my docs by keyword or title?
  - id: importContent
    intent: Import markdown files as new docs
    question: How do I import an existing markdown file as a new doc?
  phrasing_ops: 5
  slug: archbee-documents-api
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Upload, list, move, replace and delete File Manager files
  name: Archbee File Manager API
  phrasing_intents:
  - id: deleteAFileManagerFile
    intent: Delete a file or folder from the File Manager
    question: How do I delete an uploaded asset from the File Manager?
  - id: listFileManagerFiles
    intent: List files and folders in the File Manager
    question: What images and files have been uploaded to my File Manager?
  - id: moveAFileManagerFile
    intent: Move a File Manager file to another folder
    question: How do I move an uploaded image into a different folder?
  - id: overwriteAFileManagerFile
    intent: Replace an existing File Manager file
    question: How do I swap out an image everywhere it's embedded without changing its URL?
  - id: uploadSingleFile
    intent: Upload a new file to the File Manager
    question: How do I upload a new file to the Archbee File Manager?
  phrasing_ops: 5
  slug: archbee-file-manager-api
- baseURL: https://api.archbee.com/v1
  baseurl_source: contract
  description: Team member and access management
  name: Archbee Members API
  phrasing_intents:
  - id: listMembers
    intent: List members of a documentation space
    question: Who has access to a particular documentation space?
  phrasing_ops: 1
  slug: archbee-members-api
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Organization-level export and display rules
  name: Archbee Organization API
  phrasing_intents:
  - id: organizationDisplayRules
    intent: Export an organization's display rules
    question: How do I get a list of all display rules set up for my team?
  - id: organizationExport
    intent: Export all of an organization's data
    question: How do I back up all my team's spaces, documents and assets from Archbee?
  phrasing_ops: 2
  slug: archbee-organization-api
- baseURL: https://api.archbee.com/v1
  baseurl_source: contract
  description: Page content management
  name: Archbee Pages API
  phrasing_intents:
  - id: listPages
    intent: List pages in a documentation space
    question: What pages exist in a given docs space?
  - id: createPage
    intent: Create a page in a documentation space
    question: How do I add a new page to a docs space?
  phrasing_ops: 2
  slug: archbee-pages-api
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Grouping of documentation spaces
  name: Archbee Space Groups API
  phrasing_intents:
  - id: createSpaceGroup
    intent: Create a space group
    question: How do I create a group to organize several documentation spaces?
  - id: deleteSpaceGroup
    intent: Delete a space group
    question: How do I remove a space group I no longer need?
  phrasing_ops: 2
  slug: archbee-space-groups-api
- baseURL: https://api.archbee.com/v1
  baseurl_source: contract
  description: Documentation space management
  name: Archbee Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List documentation spaces
    question: Which documentation spaces can I access?
  - id: createSpace
    intent: Create a space with name and visibility
    question: How do I create a docs space and set whether it's public or private?
  - id: getSpace
    intent: Get a documentation space's details
    question: How do I look up the details of one specific docs space?
  - id: deleteSpace
    intent: Delete a space by its path id
    question: How do I delete a documentation space along with all of its content?
  - id: cloneSpace
    intent: Clone a space into a space group
    question: How do I duplicate an existing docs space?
  - id: postSpaceCreate
    intent: Create a space with AI, review or branching
    question: Can I create a space that turns on AI, the review system or branching from the start?
  - id: deleteSpaceDelete
    intent: Delete a space by target space id
    question: How do I delete a space by passing its id in the request body?
  - id: publishSpace
    intent: Publish a space's documents
    question: How do I publish my docs so readers see the latest changes?
  phrasing_ops: 9
  slug: archbee-spaces-api
- baseURL: https://api.archbee.com/api/public-api
  baseurl_source: declared
  description: Reader-submitted suggested changes — merge or discard
  name: Archbee Suggestions API
  phrasing_intents:
  - id: discardSuggestionDocument
    intent: Discard a suggested change
    question: How do I reject a suggested edit without applying it to the doc?
  - id: mergeSuggestionIntoMainDocument
    intent: Merge a suggested change into its document
    question: How do I accept a suggested edit and apply it to the original doc?
  phrasing_ops: 2
  slug: archbee-suggestions-api
artifact_total: 77
asyncapis:
- description: ''
  name: Archbee Webhooks
  slug: archbee-webhooks
collections:
- collection_type: postman
  name: Archbee Public API
  slug: postman-archbee-public-api
- collection_type: open
  name: Archbee Public API
  slug: open-archbee-public-api
common:
- group: other
  href: https://artifacts.apis.io/archbee/capabilities/archbee-capability-edges.yml
  title: Archbee Business Capability Map
  type: CapabilityMap
  url: capabilities/archbee-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/archbee/finops/archbee-finops.yml
  title: ''
  type: FinOps
  url: finops/archbee-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.archbee.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/archbee/overview
- group: agent
  href: https://artifacts.apis.io/archbee/agentic-access/archbee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/archbee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/archbee/security/archbee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/archbee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/archbee/security/archbee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/archbee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/archbee/security/archbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archbee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/archbee/authentication/archbee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archbee-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archbee
- group: start
  title: ''
  type: Portal
  url: https://www.archbee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.archbee.com/
- group: company
  title: ''
  type: Blog
  url: https://www.archbee.com/blog
- group: start
  title: ''
  type: Signup
  url: https://app.archbee.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.archbee.com/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.archbee.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/archbee
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archbee.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archbee.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.archbee.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@archbee.com
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/archbee/refs/heads/main/rules/archbee-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/archbee/refs/heads/main/vocabulary/archbee-vocabulary.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/archbee/refs/heads/main/json-ld/archbee-api-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.archbee.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.archbee.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/archbee/llms/archbee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archbee-llms.txt
- group: agent
  href: https://artifacts.apis.io/archbee/mcp/archbee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/archbee-mcp.yml
- group: build
  href: https://artifacts.apis.io/archbee/mcp/archbee-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/archbee-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/archbee/packages/archbee-packages.yml
  title: ''
  type: Packages
  url: packages/archbee-packages.yml
- group: build
  href: https://artifacts.apis.io/archbee/packages/archbee-packages.yml
  title: ''
  type: SDKs
  url: packages/archbee-packages.yml
- group: build
  href: https://artifacts.apis.io/archbee/cli/archbee-cli.yml
  title: ''
  type: CLI
  url: cli/archbee-cli.yml
- group: design
  href: https://artifacts.apis.io/archbee/components/archbee-components.yml
  title: ''
  type: Components
  url: components/archbee-components.yml
- group: agent
  href: https://artifacts.apis.io/archbee/well-known/archbee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archbee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/archbee/scopes/archbee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/archbee-scopes.yml
- group: design
  href: https://artifacts.apis.io/archbee/conventions/archbee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archbee-conventions.yml
- group: design
  href: https://artifacts.apis.io/archbee/errors/archbee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/archbee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/archbee/lifecycle/archbee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archbee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/archbee/conformance/archbee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archbee-conformance.yml
- group: auth
  href: https://artifacts.apis.io/archbee/security/archbee-trust-center.yml
  title: ''
  type: Compliance
  url: security/archbee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/archbee/security/archbee-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/archbee-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/archbee/data-model/archbee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/archbee-data-model.yml
- group: other
  href: https://artifacts.apis.io/archbee/overlays/archbee-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/archbee-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/archbee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/archbee/plans/archbee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archbee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/archbee/rate-limits/archbee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/archbee-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.archbee.com/docs/get-document
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.archbee.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.archbee.com/docs/how-to-get-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.archbee.com/
- group: commercial
  href: https://artifacts.apis.io/archbee/terms/archbee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archbee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archbee/privacy/archbee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archbee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archbee/compliance/archbee-compliance.yml
  title: ''
  type: Attestations
  url: compliance/archbee-compliance.yml
- group: other
  href: https://artifacts.apis.io/archbee/eligibility/archbee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archbee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/archbee/ai-preferences/archbee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/archbee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/archbee/data-license/archbee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archbee-data-license.yml
created: '2026-03-16'
description: Archbee is a documentation and knowledge-portal platform for software teams. It creates, manages and publishes technical documentation, API references and internal wikis, with collaborative editing, revision history, branching and review, custom-domain publishing, an embeddable in-product docs widget, and AI-assisted search, writing and translation. Archbee imports and syncs OpenAPI and Postman collections to generate rendered API reference documentation. Its own developer surface is a 24-operation REST Public API at https://api.archbee.com/api/public-api, a first-party CLI (@archbee/cli), a React widget package (@archbee/app-widget), and a Model Context Protocol server shipped in two deployments — a hosted OAuth endpoint at https://api.archbee.com/api/public-mcp-ds/sse and a local stdio server on npm as @archbee/mcp — exposing 26 tools over documents, spaces, templates, snippets and variables.
examples:
- key_count: 12
  name: Archbee Document Request Example
  slug: archbee-document-request-example
- key_count: 2
  name: Archbee Document Response Example
  slug: archbee-document-response-example
- key_count: 8
  name: Archbee Document Search Request Example
  slug: archbee-document-search-request-example
- key_count: 2
  name: Archbee Document Search Response Example
  slug: archbee-document-search-response-example
- key_count: 2
  name: Archbee Error Response Example
  slug: archbee-error-response-example
- key_count: 2
  name: Archbee File Upload Response Example
  slug: archbee-file-upload-response-example
- key_count: 5
  name: Archbee Space Create Request Example
  slug: archbee-space-create-request-example
- key_count: 4
  name: Archbee Space Group Create Request Example
  slug: archbee-space-group-create-request-example
- key_count: 3
  name: Archbee Space Update Request Example
  slug: archbee-space-update-request-example
features:
- description: Create and publish beautiful API reference documentation with OpenAPI/Swagger support.
  name: API Documentation
- description: Real-time collaborative editing for documentation teams with version control.
  name: Collaborative Editing
- description: Build customizable developer portals with branded documentation sites.
  name: Developer Portal
- description: Internal and external knowledge base creation with powerful search.
  name: Knowledge Base
- description: Document versioning and change history for tracking documentation evolution.
  name: Version Control
- description: Integrations with GitHub, Slack, Jira, and other developer tools.
  name: Integrations
- description: AI-powered writing assistance for faster technical documentation creation.
  name: AI Writing Assistant
- description: Host documentation on custom domains with SSL included.
  name: Custom Domains
finops:
- has_sources: true
  method: derived
  name: Archbee Finops
  primary_unit: subscription
  service_category: ''
  slug: archbee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/archbee.png
integrations:
- description: Sync documentation with GitHub repositories for version-controlled docs-as-code workflows.
  name: GitHub
- description: Slack integration for documentation notifications and knowledge base search within Slack.
  name: Slack
- description: Link documentation pages to Jira issues for requirement traceability.
  name: Jira
- description: Embed Archbee knowledge base in Intercom for customer support.
  name: Intercom
- description: Analytics integration for tracking documentation usage and engagement.
  name: Segment
json_schemas:
- name: Document Request
  property_count: 12
  slug: archbee-document-request
- name: Document Response
  property_count: 2
  slug: archbee-document-response
- name: Document Search Request
  property_count: 8
  slug: archbee-document-search-request
- name: Document Search Response
  property_count: 2
  slug: archbee-document-search-response
- name: Error Response
  property_count: 2
  slug: archbee-error-response
- name: File Upload Response
  property_count: 2
  slug: archbee-file-upload-response
- name: Space Create Request
  property_count: 5
  slug: archbee-space-create-request
- name: Space Group Create Request
  property_count: 4
  slug: archbee-space-group-create-request
- name: Space Update Request
  property_count: 3
  slug: archbee-space-update-request
json_structures:
- name: Archbee Document Request Structure
  property_count: 12
  slug: archbee-document-request-structure
- name: Archbee Document Response Structure
  property_count: 2
  slug: archbee-document-response-structure
- name: Archbee Document Search Request Structure
  property_count: 8
  slug: archbee-document-search-request-structure
- name: Archbee Document Search Response Structure
  property_count: 2
  slug: archbee-document-search-response-structure
- name: Archbee Error Response Structure
  property_count: 2
  slug: archbee-error-response-structure
- name: Archbee File Upload Response Structure
  property_count: 2
  slug: archbee-file-upload-response-structure
- name: Archbee Space Create Request Structure
  property_count: 5
  slug: archbee-space-create-request-structure
- name: Archbee Space Group Create Request Structure
  property_count: 4
  slug: archbee-space-group-create-request-structure
- name: Archbee Space Update Request Structure
  property_count: 3
  slug: archbee-space-update-request-structure
jsonld:
- class_count: 10
  name: Archbee Api Context
  property_count: 24
  slug: archbee-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.archbee.com requiring OAuth; 26 tools listed.
  name: Archbee MCP Server
  slug: archbee-mcp-server
modified: '2026-09-04'
name: Archbee
nav: Providers
network: true
overview: 'Archbee is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Access Control API, API Reference API, Documents API, and 8 more. Tagged areas include API Documentation, Documentation Platform, Knowledge Base, Technical Writing, and Developer Docs.


  The Archbee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Archbee''s developer surface includes authentication, developer portal, documentation, engineering blog, signup flow, pricing, support, and 49 more developer resources.'
plans:
- name: Archbee Plans Pricing
  plan_count: 4
  slug: archbee-plans-pricing
- name: Archbee Price Estimates
  plan_count: 0
  slug: archbee-price-estimates
random_paper: 34
rate_limits:
- limit_count: 1
  name: Archbee Rate Limits
  slug: archbee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Archbee — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: archbee-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Archbee API Rules
  rule_count: 25
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 11
  slug: archbee-spectral-rules
scopes:
- name: Archbee Scopes
  scope_count: 2
  slug: archbee-scopes
  summary_line: 2 scopes · authorization_code/refresh_token
score:
  band: exemplar
  composite: 71.3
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
    base: 67.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.32
  coverage:
    artifact_dirs: 49
    catalog_earned: 78.5
    catalog_earned_first_party: 20.0
    catalog_gap: 36.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 78.0
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 42.9
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/archbee/archbee-2026-06-20T172408.png
security:
- kind: authentication
  name: Archbee Authentication
  slug: archbee-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Archbee Domain Security
  slug: archbee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Archbee Vulnerability Disclosure
  slug: archbee-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Archbee Trust Center
  slug: archbee-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: archbee-manage-a-space
  slug: archbee-manage-a-space
  url: https://artifacts.apis.io/archbee/skills/archbee-manage-a-space.md
- name: archbee-publish-a-document
  slug: archbee-publish-a-document
  url: https://artifacts.apis.io/archbee/skills/archbee-publish-a-document.md
- name: archbee-sync-an-openapi-reference
  slug: archbee-sync-an-openapi-reference
  url: https://artifacts.apis.io/archbee/skills/archbee-sync-an-openapi-reference.md
- name: archbee-triage-reader-suggestions
  slug: archbee-triage-reader-suggestions
  url: https://artifacts.apis.io/archbee/skills/archbee-triage-reader-suggestions.md
slug: archbee
tags:
- API Documentation
- Documentation Platform
- Knowledge Base
- Technical Writing
- Developer Docs
- Developer Portal
- Docs as Code
- OpenAPI
- MCP
- AI Agents
- Content Management
- Developer Tools
- Documentation
use_cases:
- description: Create comprehensive API reference docs with code samples, SDKs, and interactive API explorers.
  name: API Documentation
- description: Build a unified developer portal for all your APIs, SDKs, and developer resources.
  name: Developer Portal
- description: Create an internal knowledge base for engineering teams with runbooks, architecture docs, and processes.
  name: Internal Wiki
- description: Publish customer-facing help documentation and user guides with powerful search.
  name: Customer Documentation
- description: Create and maintain product documentation for software products with versioning.
  name: Product Documentation
website: https://www.archbee.com/
---
