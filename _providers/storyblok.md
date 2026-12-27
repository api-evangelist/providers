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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Storyblok Agentic Access
  operation_count: 38
  slug: storyblok-agentic-access
  summary_line: 38 operations · 14 acting
api_count: 3
apis:
- description: Storyblok emits webhook events when content actions occur in a space such as story publication, unpublication, deletion, asset upload, and pipeline stage transitions. AsyncAPI specification for webhoo
  name: Storyblok Webhooks
  slug: storyblok-webhooks
- baseURL: https://mapi.storyblok.com/v1
  baseurl_source: contract
  description: Assets are files stored in Storyblok's asset library, including images, documents, and other media. The Management API allows uploading, tagging, and organizing assets.
  name: Storyblok Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets in a space
    question: Which images and files are in my Storyblok space?
  - id: signAssetUpload
    intent: Request a signed URL to upload an asset
    question: How do I upload a file to Storyblok's asset library?
  - id: getAsset
    intent: Get an asset's metadata
    question: What is the CDN URL and dimensions of an asset?
  - id: deleteAsset
    intent: Delete an asset from the library
    question: How do I permanently remove an image from my space?
  phrasing_ops: 4
  slug: storyblok-assets-api
- baseURL: https://mapi.storyblok.com/v1
  baseurl_source: contract
  description: Collaborators are users invited to a Storyblok space with specific roles and permissions. The Management API allows adding, updating, and removing collaborators.
  name: Storyblok Collaborators API
  phrasing_intents:
  - id: listCollaborators
    intent: List collaborators in a space
    question: Who has access to my Storyblok space?
  - id: addCollaborator
    intent: Invite a user to a space
    question: How do I invite a teammate to a Storyblok space by email?
  - id: deleteCollaborator
    intent: Remove a collaborator from a space
    question: How do I revoke a teammate's access to a space?
  phrasing_ops: 3
  slug: storyblok-collaborators-api
- baseURL: https://mapi.storyblok.com/v1
  baseurl_source: contract
  description: Components define the schema and field structure for story content. This includes managing component definitions, field types, and component groups.
  name: Storyblok Components API
  phrasing_intents:
  - id: listComponents
    intent: List a space's component definitions
    question: What components are defined in my Storyblok space?
  - id: createComponent
    intent: Create a component definition
    question: How do I define a new reusable component with its own fields?
  - id: getComponent
    intent: Retrieve a component definition
    question: What field schema does a specific component use?
  - id: updateComponent
    intent: Update a component definition
    question: How do I change the fields of a component that stories already use?
  - id: deleteComponent
    intent: Delete a component definition
    question: Can I remove a component I no longer use from a space?
  phrasing_ops: 5
  slug: storyblok-components-api
- baseURL: https://img2.storyblok.com
  baseurl_source: contract
  description: URL-based image transformation operations applied by constructing a specific path structure following the base asset URL. All operations require the /m/ path segment prefix.
  name: Storyblok Image Transformation API
  phrasing_intents:
  - id: getOriginalImage
    intent: Get an image without transformations
    question: How do I get the original image from the asset CDN without any resizing?
  - id: resizeImage
    intent: Resize an image to exact dimensions
    question: How do I resize an image to a specific width and height?
  - id: transformImageWithFilters
    intent: Resize and apply filters to an image
    question: How do I resize an image and convert it to WebP at the same time?
  - id: fitInImage
    intent: Fit an image inside dimensions without cropping
    question: How do I scale an image so it fits inside a box without cropping?
  phrasing_ops: 4
  slug: storyblok-image-transformation-api
- baseURL: https://api.storyblok.com/v2/cdn
  baseurl_source: declared
  description: The links endpoint returns a flat or tree-structured list of all story URLs in a space, suitable for navigation generation and sitemap building.
  name: Storyblok Links API
  phrasing_intents:
  - id: listLinks
    intent: List all story URLs in the space
    question: How do I get every published story URL for a sitemap?
  phrasing_ops: 1
  slug: storyblok-links-api
- baseURL: https://mapi.storyblok.com/v1
  baseurl_source: contract
  description: Spaces are the top-level containers in Storyblok. Each space has its own content, components, assets, and settings. The spaces endpoint allows retrieval and management of space metadata and configurat
  name: Storyblok Spaces API
  phrasing_intents:
  - id: getSpace
    intent: Get a Storyblok space
    question: What plan and regional endpoint does my Storyblok space use?
  phrasing_ops: 1
  slug: storyblok-spaces-api
- baseURL: https://api.storyblok.com/v2/cdn
  baseurl_source: declared
  description: Stories are the content entries in Storyblok. Each story is defined by a component schema and holds the content of a page, post, or any other structured content type.
  name: Storyblok Stories API
  phrasing_intents:
  - id: listStories
    intent: List published stories
    question: How do I get all published stories in a space?
  - id: getStoryBySlug
    intent: Get a story by slug
    question: How do I fetch a story by its full slug path?
  - id: getStoryById
    intent: Get a story by ID
    question: How do I fetch a story when I only have its numeric ID?
  - id: listManagementStories
    intent: List stories in the management API
    question: How do I list all stories in a space through the management API?
  - id: createStory
    intent: Create a story
    question: How do I create a new story in a space?
  - id: getManagementStory
    intent: Get a story's management details
    question: How do I see a story's draft, workflow state and locks?
  - id: updateStory
    intent: Update a story
    question: How do I change a story's content or settings?
  - id: deleteStory
    intent: Delete a story
    question: How do I permanently delete a story?
  phrasing_ops: 10
  slug: storyblok-stories-api
- baseURL: https://api.storyblok.com/v2/cdn
  baseurl_source: declared
  description: The Tags API from Storyblok — 1 operation(s) for tags.
  name: Storyblok Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags used in published stories
    question: Which tags are used across my published stories?
  phrasing_ops: 1
  slug: storyblok-tags-api
- baseURL: https://mapi.storyblok.com/v1
  baseurl_source: contract
  description: Webhooks allow external services to be notified when events occur in a Storyblok space, such as story publication or asset upload. The Management API provides full CRUD operations for webhook configur
  name: Storyblok Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which URLs are my Storyblok space's webhooks sending events to?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get Storyblok events pushed to my own URL?
  - id: getWebhook
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint subscribe to?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: How do I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop Storyblok from sending events to a URL?
  phrasing_ops: 5
  slug: storyblok-webhooks-api
- baseURL: https://api.storyblok.com/v2/cdn
  baseurl_source: declared
  description: Datasources are reusable key-value collections used for options lists, translations, and configuration data within Storyblok spaces.
  name: Storyblok Data Sources API
  phrasing_intents:
  - id: listDatasources
    intent: List all datasources in a space
    question: Which datasources are defined in my Storyblok space?
  - id: listDatasourceEntries
    intent: List entries of a datasource
    question: What key-value entries does a datasource contain?
  - id: listManagementDatasources
    intent: List datasources in a space (management)
    question: What datasources exist in a given space?
  - id: createDatasource
    intent: Create a datasource in a space
    question: How do I create a new datasource for options lists or translations?
  phrasing_ops: 4
  slug: storyblok-data-sources-api
arazzos:
- description: Sign an asset upload, create a story that references the asset, then publish it.
  name: Storyblok Asset to Story
  slug: storyblok-asset-to-story-workflow
- description: Create a draft story, read it back, update its content, then publish it.
  name: Storyblok Author and Publish Story
  slug: storyblok-author-and-publish-story-workflow
- description: Pull the space link tree for a folder, then fetch the folder start page content for a navigation header.
  name: Storyblok Build Navigation
  slug: storyblok-build-navigation-workflow
- description: Read an existing component definition, recreate it under a new name, and confirm it via the component list.
  name: Storyblok Clone Component
  slug: storyblok-clone-component-workflow
- description: Define a component schema, create a story that uses it, then publish the story.
  name: Storyblok Component to Story
  slug: storyblok-component-to-story-workflow
- description: Validate the space, invite a collaborator with a role, then list collaborators to confirm the invitation.
  name: Storyblok Onboard Collaborator
  slug: storyblok-onboard-collaborator-workflow
- description: Validate the space, create a datasource, then read its entries back through the Content Delivery API.
  name: Storyblok Provision Datasource
  slug: storyblok-provision-datasource-workflow
- description: Publish a draft story via the Management API and verify it is live through the Content Delivery API.
  name: Storyblok Publish and Verify Delivery
  slug: storyblok-publish-and-verify-delivery-workflow
- description: Validate the space, register a webhook endpoint, then read it back to confirm it is active.
  name: Storyblok Register Webhook
  slug: storyblok-register-webhook-workflow
- description: Read a story, unpublish it to pull it from delivery, then optionally delete it from the space.
  name: Storyblok Retire Story
  slug: storyblok-retire-story-workflow
- description: Discover tags, list the stories carrying a chosen tag, then fetch the full content of the first match.
  name: Storyblok Tag-Driven Content Sync
  slug: storyblok-tag-driven-content-sync-workflow
artifact_total: 67
asyncapis:
- description: The Storyblok Webhook system delivers real-time event notifications to registered HTTP endpoints when content events occur in a Storyblok space. Events are triggered by actions such as story publicati
  name: Storyblok Webhooks
  slug: storyblok-webhooks-asyncapi
collections:
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets API
  slug: postman-storyblok-assets-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Collaborators API
  slug: postman-storyblok-collaborators-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Components API
  slug: postman-storyblok-components-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Datasources API
  slug: postman-storyblok-datasources-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Image Transformation API
  slug: postman-storyblok-image-transformation-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Links API
  slug: postman-storyblok-links-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Spaces API
  slug: postman-storyblok-spaces-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Stories API
  slug: postman-storyblok-stories-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Tags API
  slug: postman-storyblok-tags-api
- collection_type: postman
  name: Storyblok Content Delivery API v2 Assets Webhooks API
  slug: postman-storyblok-webhooks-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets API
  slug: open-storyblok-assets-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Collaborators API
  slug: open-storyblok-collaborators-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Components API
  slug: open-storyblok-components-api
- collection_type: open
  name: Storyblok Content Delivery API v2
  slug: open-storyblok-content-delivery-api-v2
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Datasources API
  slug: open-storyblok-datasources-api
- collection_type: open
  name: Storyblok Image Service
  slug: open-storyblok-image-service
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Image Transformation API
  slug: open-storyblok-image-transformation-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Links API
  slug: open-storyblok-links-api
- collection_type: open
  name: Storyblok Management API
  slug: open-storyblok-management-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Spaces API
  slug: open-storyblok-spaces-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Stories API
  slug: open-storyblok-stories-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Tags API
  slug: open-storyblok-tags-api
- collection_type: open
  name: Storyblok Content Delivery API v2 Assets Webhooks API
  slug: open-storyblok-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/storyblok/plans/storyblok-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storyblok-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/storyblok/rate-limits/storyblok-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storyblok-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/storyblok/finops/storyblok-finops.yml
  title: ''
  type: FinOps
  url: finops/storyblok-finops.yml
- group: other
  href: https://artifacts.apis.io/storyblok/capabilities/storyblok-capability-edges.yml
  title: Storyblok Business Capability Map
  type: CapabilityMap
  url: capabilities/storyblok-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.storyblok.com/
- group: agent
  href: https://artifacts.apis.io/storyblok/mcp/storyblok-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/storyblok-mcp.yml
- group: other
  href: https://artifacts.apis.io/storyblok/overlays/storyblok-content-delivery-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/storyblok-content-delivery-api-v2-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/storyblok/overview
- group: agent
  href: https://artifacts.apis.io/storyblok/agentic-access/storyblok-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/storyblok-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/storyblok/packages/storyblok-packages.yml
  title: ''
  type: Packages
  url: packages/storyblok-packages.yml
- group: agent
  href: https://artifacts.apis.io/storyblok/well-known/storyblok-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storyblok-well-known.yml
- group: agent
  href: https://artifacts.apis.io/storyblok/llms/storyblok-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storyblok-llms.txt
- group: design
  href: https://artifacts.apis.io/storyblok/conformance/storyblok-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storyblok-conformance.yml
- group: design
  href: https://artifacts.apis.io/storyblok/errors/storyblok-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/storyblok-problem-types.yml
- group: design
  href: https://artifacts.apis.io/storyblok/lifecycle/storyblok-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/storyblok-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/storyblok/conventions/storyblok-conventions.yml
  title: ''
  type: Conventions
  url: conventions/storyblok-conventions.yml
- group: operate
  href: https://artifacts.apis.io/storyblok/changelog/storyblok-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/storyblok-changelog.yml
- group: build
  href: https://artifacts.apis.io/storyblok/cli/storyblok-cli.yml
  title: ''
  type: CLI
  url: cli/storyblok-cli.yml
- group: design
  href: https://artifacts.apis.io/storyblok/components/storyblok-components.yml
  title: ''
  type: Components
  url: components/storyblok-components.yml
- group: design
  href: https://artifacts.apis.io/storyblok/data-model/storyblok-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storyblok-data-model.yml
- group: auth
  href: https://artifacts.apis.io/storyblok/security/storyblok-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/storyblok-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/storyblok/security/storyblok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storyblok-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/storyblok/authentication/storyblok-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storyblok-authentication.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-asset-to-story-workflow.yml
  title: Storyblok Asset to Story
  type: Arazzo
  url: arazzo/storyblok-asset-to-story-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-author-and-publish-story-workflow.yml
  title: Storyblok Author and Publish Story
  type: Arazzo
  url: arazzo/storyblok-author-and-publish-story-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-build-navigation-workflow.yml
  title: Storyblok Build Navigation
  type: Arazzo
  url: arazzo/storyblok-build-navigation-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-clone-component-workflow.yml
  title: Storyblok Clone Component
  type: Arazzo
  url: arazzo/storyblok-clone-component-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-component-to-story-workflow.yml
  title: Storyblok Component to Story
  type: Arazzo
  url: arazzo/storyblok-component-to-story-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-onboard-collaborator-workflow.yml
  title: Storyblok Onboard Collaborator
  type: Arazzo
  url: arazzo/storyblok-onboard-collaborator-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-provision-datasource-workflow.yml
  title: Storyblok Provision Datasource
  type: Arazzo
  url: arazzo/storyblok-provision-datasource-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-publish-and-verify-delivery-workflow.yml
  title: Storyblok Publish and Verify Delivery
  type: Arazzo
  url: arazzo/storyblok-publish-and-verify-delivery-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-register-webhook-workflow.yml
  title: Storyblok Register Webhook
  type: Arazzo
  url: arazzo/storyblok-register-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-retire-story-workflow.yml
  title: Storyblok Retire Story
  type: Arazzo
  url: arazzo/storyblok-retire-story-workflow.yml
- group: design
  href: https://artifacts.apis.io/storyblok/arazzo/storyblok-tag-driven-content-sync-workflow.yml
  title: Storyblok Tag-Driven Content Sync
  type: Arazzo
  url: arazzo/storyblok-tag-driven-content-sync-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/storyblok
- group: start
  title: ''
  type: Portal
  url: https://www.storyblok.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.storyblok.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.storyblok.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.storyblok.com/blog
- group: company
  title: ''
  type: About
  url: https://www.storyblok.com/about
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.storyblok.com/changelog
- group: other
  title: ''
  type: CaseStudies
  url: https://www.storyblok.com/customer-stories
- group: operate
  title: ''
  type: Contact
  url: https://www.storyblok.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.storyblok.com/
- group: operate
  title: ''
  type: Support
  url: https://www.storyblok.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storyblok.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storyblok.com/legal/terms-of-service
- group: start
  title: ''
  type: Signup
  url: https://app.storyblok.com/#!/signup
- group: start
  title: ''
  type: Login
  url: https://app.storyblok.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/storyblok
- group: build
  title: ''
  type: SDKs
  url: https://www.storyblok.com/technologies
- group: other
  href: https://artifacts.apis.io/storyblok/privacy/storyblok-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/storyblok-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/storyblok/compliance/storyblok-compliance.yml
  title: ''
  type: Attestations
  url: compliance/storyblok-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/storyblok/agent-plugin
created: '2026-05-02'
description: Storyblok is a headless content management system (CMS) with a visual editor that enables developers and content editors to collaboratively build and manage digital experiences. It provides APIs for content delivery, content management, image optimization, and webhook-based event notifications. Storyblok supports composable content through reusable components, multi-language content, and multi-site management with real-time collaboration features.
examples:
- key_count: 2
  name: Storyblok Create Story Example
  slug: storyblok-create-story-example
- key_count: 3
  name: Storyblok Get Image Transform Example
  slug: storyblok-get-image-transform-example
- key_count: 2
  name: Storyblok List Stories Example
  slug: storyblok-list-stories-example
finops:
- has_sources: true
  method: derived
  name: Storyblok Finops
  primary_unit: space
  service_category: ''
  slug: storyblok-finops
  template: false
graphqls:
- description: The Storyblok GraphQL API is a read-only content delivery endpoint that exposes published and draft content from a Storyblok space. It provides a strongly typed, automatically documented interface tha
  name: Storyblok GraphQL API
  slug: storyblok-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storyblok.png
json_schemas:
- name: Storyblok Component
  property_count: 13
  slug: storyblok-component
- name: Storyblok Story
  property_count: 24
  slug: storyblok-story
- name: Storyblok Webhook Payload
  property_count: 7
  slug: storyblok-webhook-payload
json_structures:
- name: Storyblok Story Structure
  property_count: 0
  slug: storyblok-story-structure
jsonld:
- class_count: 0
  name: Storyblok Context
  property_count: 10
  slug: storyblok-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.labs.storyblok.com over HTTP; 7 tools listed.
  name: Storyblok
  slug: storyblok
modified: '2026-06-20'
name: Storyblok
nav: Providers
network: true
overview: 'Storyblok publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Webhooks, Assets API, Collaborators API, and 8 more. Tagged areas include CMS, Content Delivery, Content Management, Headless CMS, and Image Optimization.


  The Storyblok catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Storyblok''s developer surface includes changelog, CLI, authentication, developer portal, documentation, pricing, engineering blog, and 47 more developer resources.'
plans:
- name: Storyblok Plans Pricing
  plan_count: 7
  slug: storyblok-plans-pricing
- name: Storyblok Price Estimates
  plan_count: 0
  slug: storyblok-price-estimates
random_paper: 1
rate_limits:
- limit_count: 6
  name: Storyblok Rate Limits
  slug: storyblok-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Storyblok — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: storyblok-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Storyblok — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: storyblok-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Storyblok API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 6
  slug: storyblok-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.55
  coverage:
    artifact_dirs: 45
    catalog_earned: 65.5
    catalog_earned_first_party: 12.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 67.8
    developer_ergonomics: 56.3
    discoverability: 71.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/storyblok/storyblok-2026-06-20T194608.png
security:
- kind: authentication
  name: Storyblok Authentication
  slug: storyblok-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Storyblok Domain Security
  slug: storyblok-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Storyblok Trust Center
  slug: storyblok-trust-center
  summary_line: ISO 27001, SOC 2 Type II, TISAX, GDPR, EU-U.S. Data Privacy Framework
slug: storyblok
tags:
- CMS
- Content Delivery
- Content Management
- Headless CMS
- Image Optimization
- REST API
- Visual Editor
- Webhook
website: https://www.storyblok.com/
---
