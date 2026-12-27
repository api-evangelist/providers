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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Adobe Lightroom Agentic Access
  operation_count: 23
  slug: lightroom-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 5
apis:
- baseURL: https://lr.adobe.io/v2
  baseurl_source: spec
  description: Manage assets within albums
  name: Adobe Lightroom Album Assets API
  phrasing_intents:
  - id: listAlbumAssets
    intent: List the assets in an album
    question: Which photos are in one of my Lightroom albums?
  - id: addAssetsToAlbum
    intent: Add assets to an album
    question: How do I put existing photos into a Lightroom album?
  - id: removeAssetFromAlbum
    intent: Remove an asset from an album
    question: Can I take a photo out of an album without deleting it?
  phrasing_ops: 3
  slug: lightroom-album-assets-api
- baseURL: https://lr.adobe.io/v2
  baseurl_source: spec
  description: CRUD operations on photo and video assets
  name: Adobe Lightroom Assets API
  phrasing_intents:
  - id: listCatalogAssets
    intent: List assets in a Lightroom catalog
    question: How do I list all the photos in a Lightroom catalog?
  - id: getAsset
    intent: Get metadata for one asset
    question: What EXIF and develop settings does a specific photo have?
  - id: createRevisionForAsset
    intent: Create or update an asset revision
    question: How do I upload a new photo into a Lightroom catalog?
  - id: uploadMasterAsset
    intent: Upload an asset's master file
    question: How do I upload the original image file for a photo I already added?
  - id: getAssetDevelopXmp
    intent: Get an asset's develop settings XMP
    question: Where are the develop settings stored for a photo?
  - id: putAssetDevelopXmp
    intent: Upload an asset's develop settings XMP
    question: How do I apply develop settings to a photo from an XMP file?
  phrasing_ops: 6
  slug: lightroom-assets-api
- baseURL: https://image.adobe.io
  baseurl_source: spec
  description: Automatically detect and correct image horizon alignment
  name: Adobe Lightroom Auto Straighten API
  phrasing_intents:
  - id: autoStraighten
    intent: Auto straighten a crooked photo
    question: How do I fix a tilted photo with a crooked horizon?
  phrasing_ops: 1
  slug: lightroom-auto-straighten-api
- baseURL: https://image.adobe.io
  baseurl_source: spec
  description: Automatically adjust tonal values for optimal exposure and contrast
  name: Adobe Lightroom Auto Tone API
  phrasing_intents:
  - id: autoTone
    intent: Apply auto tone to an image
    question: How do I automatically fix exposure and contrast on a photo with AI?
  phrasing_ops: 1
  slug: lightroom-auto-tone-api
- baseURL: https://lr.adobe.io/v2
  baseurl_source: spec
  description: Catalog metadata and configuration
  name: Adobe Lightroom Catalog API
  phrasing_intents:
  - id: getCatalog
    intent: Get the authenticated user's Lightroom catalog
    question: How do I get the catalog ID for the Lightroom user I'm authenticated as?
  - id: getCatalogById
    intent: Get a Lightroom catalog by ID
    question: Can I fetch a Lightroom catalog using its catalog ID?
  phrasing_ops: 2
  slug: lightroom-catalog-api
- baseURL: https://image.adobe.io
  baseurl_source: spec
  description: Apply custom Lightroom edit settings to images
  name: Adobe Lightroom Edit Image API
  phrasing_intents:
  - id: editImage
    intent: Apply custom Lightroom edits to an image
    question: Can I apply custom develop settings like exposure and contrast to an image?
  phrasing_ops: 1
  slug: lightroom-edit-image-api
- baseURL: https://lr.adobe.io/v2
  baseurl_source: spec
  description: API health and availability checks
  name: Adobe Lightroom Health API
  phrasing_intents:
  - id: getHealthCheck
    intent: Check the Lightroom API health
    question: Is the Lightroom Services API up and responding?
  phrasing_ops: 1
  slug: lightroom-health-api
- baseURL: https://image.adobe.io
  baseurl_source: spec
  description: Apply Lightroom presets (XMP develop settings) to images
  name: Adobe Lightroom Presets API
  phrasing_intents:
  - id: applyPresets
    intent: Apply Lightroom presets to an image
    question: How do I apply a Lightroom preset to a photo?
  phrasing_ops: 1
  slug: lightroom-presets-api
- baseURL: https://lr.adobe.io/v2
  baseurl_source: spec
  description: Retrieve generated renditions (previews and thumbnails)
  name: Adobe Lightroom Renditions API
  phrasing_intents:
  - id: getAssetRendition
    intent: Get a preview image of a photo
    question: How do I get a thumbnail preview of a photo in a Lightroom catalog?
  phrasing_ops: 1
  slug: lightroom-renditions-api
- baseURL: https://lr.adobe.io/v2
  baseurl_source: declared
  description: CRUD operations on albums
  name: Adobe Lightroom Albums API
  phrasing_intents:
  - id: listAlbums
    intent: List albums in a catalog
    question: What albums exist in my Lightroom catalog?
  - id: getAlbum
    intent: Get an album's details
    question: What cover asset and parent album does an album have?
  - id: createOrUpdateAlbum
    intent: Create or update an album
    question: How do I create a new album in a catalog?
  - id: deleteAlbum
    intent: Delete an album
    question: Does deleting an album remove its assets?
  - id: listAlbumAssets
    intent: List assets in an album
    question: Which assets are in one album?
  - id: addAssetsToAlbum
    intent: Add assets to an album
    question: How do I add existing assets to an album?
  phrasing_ops: 6
  slug: lightroom-albums-api
artifact_total: 191
collections:
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets API
  slug: postman-lightroom-album-assets-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Album Assets Albums API
  slug: postman-lightroom-albums-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets API
  slug: postman-lightroom-assets-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Auto Straighten API
  slug: postman-lightroom-auto-straighten-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Auto Tone API
  slug: postman-lightroom-auto-tone-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Catalog API
  slug: postman-lightroom-catalog-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Edit Image API
  slug: postman-lightroom-edit-image-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Health API
  slug: postman-lightroom-health-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Master API
  slug: postman-lightroom-master-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Presets API
  slug: postman-lightroom-presets-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets Renditions API
  slug: postman-lightroom-renditions-api
- collection_type: postman
  name: Adobe Lightroom Lightroom Albums Album Assets XMP API
  slug: postman-lightroom-xmp-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets API
  slug: open-lightroom-album-assets-api
- collection_type: open
  name: Adobe Lightroom Lightroom Album Assets Albums API
  slug: open-lightroom-albums-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums API
  slug: open-lightroom-albums
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets API
  slug: open-lightroom-assets-api
- collection_type: open
  name: Adobe Lightroom Lightroom Assets API
  slug: open-lightroom-assets
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Auto Straighten API
  slug: open-lightroom-auto-straighten-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Auto Tone API
  slug: open-lightroom-auto-tone-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Catalog API
  slug: open-lightroom-catalog-api
- collection_type: open
  name: Adobe Lightroom Lightroom Catalog API
  slug: open-lightroom-catalog
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Edit Image API
  slug: open-lightroom-edit-image-api
- collection_type: open
  name: Adobe Lightroom API (Firefly Services)
  slug: open-lightroom-firefly-services
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Health API
  slug: open-lightroom-health-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Master API
  slug: open-lightroom-master-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Presets API
  slug: open-lightroom-presets-api
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets Renditions API
  slug: open-lightroom-renditions-api
- collection_type: open
  name: Adobe Lightroom Lightroom Services API
  slug: open-lightroom-services
- collection_type: open
  name: Adobe Lightroom Lightroom Albums Album Assets XMP API
  slug: open-lightroom-xmp-api
common:
- group: agent
  href: https://artifacts.apis.io/lightroom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/lightroom/changelog/lightroom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightroom-changelog.yml
- group: design
  href: https://artifacts.apis.io/lightroom/conventions/lightroom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightroom-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lightroom/well-known/lightroom-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lightroom-www-security.txt
- group: design
  href: https://artifacts.apis.io/lightroom/rules/lightroom-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lightroom-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lightroom/rules/lightroom-rules.yml
  title: ''
  type: Spectral
  url: rules/lightroom-rules.yml
- group: design
  href: https://artifacts.apis.io/lightroom/rules/lightroom-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lightroom-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lightroom/json-ld/lightroom-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightroom-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightroom/json-ld/lightroom-firefly-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightroom-firefly-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightroom/json-ld/lightroom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightroom-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightroom/json-ld/lightroom-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightroom-catalog-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightroom/json-ld/lightroom-assets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightroom-assets-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightroom/json-ld/lightroom-albums-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightroom-albums-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightroom/vocabulary/lightroom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lightroom-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lightroom/data-model/lightroom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightroom-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://helpx.adobe.com/security.html/security/policy.ug.html
- group: design
  href: https://artifacts.apis.io/lightroom/errors/lightroom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightroom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightroom/conformance/lightroom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightroom-conformance.yml
- group: other
  href: https://artifacts.apis.io/lightroom/overlays/lightroom-health-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightroom-health-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lightroom/llms/lightroom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightroom-llms.txt
- group: auth
  href: https://artifacts.apis.io/lightroom/well-known/lightroom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lightroom-security.txt
- group: agent
  href: https://artifacts.apis.io/lightroom/well-known/lightroom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightroom-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightroom/hosts/lightroom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightroom-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightroom/vendors/lightroom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightroom-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://experienceleague.adobe.com/en/docs/analytics/admin/admin-tools/manage-report-suites/c-new-report-suite/new-report-suite
- group: commercial
  href: https://artifacts.apis.io/lightroom/plans/lightroom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightroom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lightroom/rate-limits/lightroom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightroom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightroom/finops/lightroom-finops.yml
  title: ''
  type: FinOps
  url: finops/lightroom-finops.yml
- group: company
  title: ''
  type: Website
  url: https://developer.adobe.com/lightroom/
- group: other
  href: https://artifacts.apis.io/lightroom/capabilities/lightroom-capability-edges.yml
  title: Adobe Lightroom Business Capability Map
  type: CapabilityMap
  url: capabilities/lightroom-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/adobe-lightroom/overview
- group: agent
  href: https://artifacts.apis.io/lightroom/agentic-access/lightroom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightroom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lightroom/security/lightroom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lightroom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lightroom/security/lightroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightroom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lightroom/authentication/lightroom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightroom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lightroom/scopes/lightroom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lightroom-scopes.yml
- group: other
  title: ''
  type: Features
  url: https://developer.adobe.com/firefly-services/docs/lightroom/
- group: other
  title: ''
  type: UseCases
  url: https://developer.adobe.com/lightroom/lightroom-api-docs/
- group: build
  title: ''
  type: Integrations
  url: https://developer.adobe.com/firefly-services/docs/lightroom/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adobe.com/lightroom/lightroom-api-docs/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.adobe.com/developer-console/docs/guides/authentication/
- group: start
  title: ''
  type: Console
  url: https://developer.adobe.com/console
- group: start
  title: ''
  type: Signup
  url: https://developer.adobe.com/console
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adobe.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.adobe.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.adobe.com/lightroom/lightroom-api-docs/release-notes/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adobe.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adobe.com/privacy/policy.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AdobeDocs/lightroom-public-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdobeDocs
- group: build
  title: ''
  type: SDKs
  url: https://developer.adobe.com/firefly-services/docs/lightroom/
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found despite probing known paths.
  evidence:
  - status: 404
    url: https://developer.adobe.com/lightroom/lightroom-api-docs/api/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Adobe Lightroom provides cloud-based photo storage and editing capabilities, allowing developers to programmatically access, manage, and manipulate user assets, albums, and associated metadata. The APIs enable operations such as creating, updating, and deleting albums, uploading and retrieving photo and video assets, applying automatic tone and straighten adjustments, and integrating AI-powered editing features via Adobe Firefly Services. Comprehensive documentation includes getting‑started guides, authentication details, change logs, and SDK resources to help build applications that enhance photographers' workflows.
examples:
- key_count: 1
  name: Adobe Lightroom Albums Album Assets Request Example
  slug: lightroom-albums-album-assets-request-example
- key_count: 2
  name: Adobe Lightroom Albums Album Create Request Example
  slug: lightroom-albums-album-create-request-example
- key_count: 5
  name: Adobe Lightroom Albums Album Example
  slug: lightroom-albums-album-example
- key_count: 5
  name: Adobe Lightroom Albums Album Payload Example
  slug: lightroom-albums-album-payload-example
- key_count: 6
  name: Adobe Lightroom Albums Album Response Example
  slug: lightroom-albums-album-response-example
- key_count: 2
  name: Adobe Lightroom Albums Albums List Response Example
  slug: lightroom-albums-albums-list-response-example
- key_count: 2
  name: Adobe Lightroom Albums Assets List Response Example
  slug: lightroom-albums-assets-list-response-example
- key_count: 2
  name: Adobe Lightroom Albums Error Response Example
  slug: lightroom-albums-error-response-example
- key_count: 0
  name: Adobe Lightroom Albums Links Example
  slug: lightroom-albums-links-example
- key_count: 2
  name: Adobe Lightroom Assets Asset Create Request Example
  slug: lightroom-assets-asset-create-request-example
- key_count: 6
  name: Adobe Lightroom Assets Asset Example
  slug: lightroom-assets-asset-example
- key_count: 7
  name: Adobe Lightroom Assets Asset Payload Example
  slug: lightroom-assets-asset-payload-example
- key_count: 6
  name: Adobe Lightroom Assets Asset Response Example
  slug: lightroom-assets-asset-response-example
- key_count: 2
  name: Adobe Lightroom Assets Assets List Response Example
  slug: lightroom-assets-assets-list-response-example
- key_count: 2
  name: Adobe Lightroom Assets Error Response Example
  slug: lightroom-assets-error-response-example
- key_count: 0
  name: Adobe Lightroom Assets Links Example
  slug: lightroom-assets-links-example
- key_count: 7
  name: Adobe Lightroom Catalog Catalog Response Example
  slug: lightroom-catalog-catalog-response-example
- key_count: 2
  name: Adobe Lightroom Catalog Error Response Example
  slug: lightroom-catalog-error-response-example
- key_count: 2
  name: Adobe Lightroom Firefly Services Apply Presets Request Example
  slug: lightroom-firefly-services-apply-presets-request-example
- key_count: 2
  name: Adobe Lightroom Firefly Services Auto Straighten Request Example
  slug: lightroom-firefly-services-auto-straighten-request-example
- key_count: 2
  name: Adobe Lightroom Firefly Services Auto Tone Request Example
  slug: lightroom-firefly-services-auto-tone-request-example
- key_count: 3
  name: Adobe Lightroom Firefly Services Edit Image Request Example
  slug: lightroom-firefly-services-edit-image-request-example
- key_count: 4
  name: Adobe Lightroom Firefly Services Error Response Example
  slug: lightroom-firefly-services-error-response-example
- key_count: 5
  name: Adobe Lightroom Firefly Services Job Response Example
  slug: lightroom-firefly-services-job-response-example
- key_count: 2
  name: Adobe Lightroom Firefly Services Storage Input Example
  slug: lightroom-firefly-services-storage-input-example
- key_count: 5
  name: Adobe Lightroom Firefly Services Storage Output Example
  slug: lightroom-firefly-services-storage-output-example
- key_count: 1
  name: Adobe Lightroom Services Album Assets Request Example
  slug: lightroom-services-album-assets-request-example
- key_count: 2
  name: Adobe Lightroom Services Album Create Request Example
  slug: lightroom-services-album-create-request-example
- key_count: 6
  name: Adobe Lightroom Services Album Example
  slug: lightroom-services-album-example
- key_count: 7
  name: Adobe Lightroom Services Album Response Example
  slug: lightroom-services-album-response-example
- key_count: 2
  name: Adobe Lightroom Services Albums List Response Example
  slug: lightroom-services-albums-list-response-example
- key_count: 7
  name: Adobe Lightroom Services Asset Example
  slug: lightroom-services-asset-example
- key_count: 7
  name: Adobe Lightroom Services Asset Response Example
  slug: lightroom-services-asset-response-example
- key_count: 2
  name: Adobe Lightroom Services Asset Revision Request Example
  slug: lightroom-services-asset-revision-request-example
- key_count: 2
  name: Adobe Lightroom Services Assets List Response Example
  slug: lightroom-services-assets-list-response-example
- key_count: 6
  name: Adobe Lightroom Services Catalog Response Example
  slug: lightroom-services-catalog-response-example
- key_count: 3
  name: Adobe Lightroom Services Error Response Example
  slug: lightroom-services-error-response-example
- key_count: 1
  name: Adobe Lightroom Services Health Response Example
  slug: lightroom-services-health-response-example
- key_count: 0
  name: Adobe Lightroom Services Links Example
  slug: lightroom-services-links-example
finops:
- has_sources: false
  method: generated
  name: Adobe Lightroom Finops
  primary_unit: request
  service_category: API
  slug: lightroom-finops
  template: true
image: /assets/icons/lightroom.png
json_schemas:
- name: AlbumAssetsRequest
  property_count: 1
  slug: lightroom-album-assets-request
- name: AlbumCreateRequest
  property_count: 2
  slug: lightroom-album-create-request
- name: AlbumResponse
  property_count: 8
  slug: lightroom-album-response
- name: Lightroom Album
  property_count: 7
  slug: lightroom-album
- name: AlbumAssetsRequest
  property_count: 1
  slug: lightroom-albums-album-assets-request
- name: AlbumCreateRequest
  property_count: 2
  slug: lightroom-albums-album-create-request
- name: AlbumPayload
  property_count: 5
  slug: lightroom-albums-album-payload
- name: AlbumResponse
  property_count: 6
  slug: lightroom-albums-album-response
- name: Album
  property_count: 5
  slug: lightroom-albums-album
- name: AlbumsListResponse
  property_count: 2
  slug: lightroom-albums-albums-list-response
- name: AssetsListResponse
  property_count: 2
  slug: lightroom-albums-assets-list-response
- name: ErrorResponse
  property_count: 2
  slug: lightroom-albums-error-response
- name: Links
  property_count: 0
  slug: lightroom-albums-links
- name: AlbumsListResponse
  property_count: 3
  slug: lightroom-albums-list-response
- name: ApplyPresetsRequest
  property_count: 2
  slug: lightroom-apply-presets-request
- name: AssetResponse
  property_count: 8
  slug: lightroom-asset-response
- name: AssetRevisionRequest
  property_count: 2
  slug: lightroom-asset-revision-request
- name: Lightroom Asset
  property_count: 8
  slug: lightroom-asset
- name: AssetCreateRequest
  property_count: 2
  slug: lightroom-assets-asset-create-request
- name: AssetPayload
  property_count: 7
  slug: lightroom-assets-asset-payload
- name: AssetResponse
  property_count: 6
  slug: lightroom-assets-asset-response
- name: Asset
  property_count: 6
  slug: lightroom-assets-asset
- name: AssetsListResponse
  property_count: 2
  slug: lightroom-assets-assets-list-response
- name: ErrorResponse
  property_count: 2
  slug: lightroom-assets-error-response
- name: Links
  property_count: 0
  slug: lightroom-assets-links
- name: AssetsListResponse
  property_count: 3
  slug: lightroom-assets-list-response
- name: AutoStraightenRequest
  property_count: 2
  slug: lightroom-auto-straighten-request
- name: AutoToneRequest
  property_count: 2
  slug: lightroom-auto-tone-request
- name: CatalogResponse
  property_count: 7
  slug: lightroom-catalog-catalog-response
- name: ErrorResponse
  property_count: 2
  slug: lightroom-catalog-error-response
- name: CatalogResponse
  property_count: 7
  slug: lightroom-catalog-response
- name: Lightroom Catalog
  property_count: 6
  slug: lightroom-catalog
- name: EditImageRequest
  property_count: 3
  slug: lightroom-edit-image-request
- name: ApplyPresetsRequest
  property_count: 2
  slug: lightroom-firefly-services-apply-presets-request
- name: AutoStraightenRequest
  property_count: 2
  slug: lightroom-firefly-services-auto-straighten-request
- name: AutoToneRequest
  property_count: 2
  slug: lightroom-firefly-services-auto-tone-request
- name: EditImageRequest
  property_count: 3
  slug: lightroom-firefly-services-edit-image-request
- name: ErrorResponse
  property_count: 4
  slug: lightroom-firefly-services-error-response
- name: JobResponse
  property_count: 5
  slug: lightroom-firefly-services-job-response
- name: StorageInput
  property_count: 2
  slug: lightroom-firefly-services-storage-input
- name: StorageOutput
  property_count: 5
  slug: lightroom-firefly-services-storage-output
- name: HealthResponse
  property_count: 1
  slug: lightroom-health-response
- name: JobResponse
  property_count: 5
  slug: lightroom-job-response
- name: Lightroom Rendition
  property_count: 11
  slug: lightroom-rendition
- name: AlbumAssetsRequest
  property_count: 1
  slug: lightroom-services-album-assets-request
- name: AlbumCreateRequest
  property_count: 2
  slug: lightroom-services-album-create-request
- name: AlbumResponse
  property_count: 7
  slug: lightroom-services-album-response
- name: Album
  property_count: 6
  slug: lightroom-services-album
- name: AlbumsListResponse
  property_count: 2
  slug: lightroom-services-albums-list-response
- name: AssetResponse
  property_count: 7
  slug: lightroom-services-asset-response
- name: AssetRevisionRequest
  property_count: 2
  slug: lightroom-services-asset-revision-request
- name: Asset
  property_count: 7
  slug: lightroom-services-asset
- name: AssetsListResponse
  property_count: 2
  slug: lightroom-services-assets-list-response
- name: CatalogResponse
  property_count: 6
  slug: lightroom-services-catalog-response
- name: ErrorResponse
  property_count: 3
  slug: lightroom-services-error-response
- name: HealthResponse
  property_count: 1
  slug: lightroom-services-health-response
- name: Links
  property_count: 0
  slug: lightroom-services-links
json_structures:
- name: Adobe Lightroom Albums Album Assets Request Structure
  property_count: 1
  slug: lightroom-albums-album-assets-request-structure
- name: Adobe Lightroom Albums Album Create Request Structure
  property_count: 2
  slug: lightroom-albums-album-create-request-structure
- name: Adobe Lightroom Albums Album Payload Structure
  property_count: 5
  slug: lightroom-albums-album-payload-structure
- name: Adobe Lightroom Albums Album Response Structure
  property_count: 6
  slug: lightroom-albums-album-response-structure
- name: Adobe Lightroom Albums Album Structure
  property_count: 5
  slug: lightroom-albums-album-structure
- name: Adobe Lightroom Albums Albums List Response Structure
  property_count: 2
  slug: lightroom-albums-albums-list-response-structure
- name: Adobe Lightroom Albums Assets List Response Structure
  property_count: 2
  slug: lightroom-albums-assets-list-response-structure
- name: Adobe Lightroom Albums Error Response Structure
  property_count: 2
  slug: lightroom-albums-error-response-structure
- name: Adobe Lightroom Albums Links Structure
  property_count: 0
  slug: lightroom-albums-links-structure
- name: Adobe Lightroom Assets Asset Create Request Structure
  property_count: 2
  slug: lightroom-assets-asset-create-request-structure
- name: Adobe Lightroom Assets Asset Payload Structure
  property_count: 7
  slug: lightroom-assets-asset-payload-structure
- name: Adobe Lightroom Assets Asset Response Structure
  property_count: 6
  slug: lightroom-assets-asset-response-structure
- name: Adobe Lightroom Assets Asset Structure
  property_count: 6
  slug: lightroom-assets-asset-structure
- name: Adobe Lightroom Assets Assets List Response Structure
  property_count: 2
  slug: lightroom-assets-assets-list-response-structure
- name: Adobe Lightroom Assets Error Response Structure
  property_count: 2
  slug: lightroom-assets-error-response-structure
- name: Adobe Lightroom Assets Links Structure
  property_count: 0
  slug: lightroom-assets-links-structure
- name: Adobe Lightroom Catalog Catalog Response Structure
  property_count: 7
  slug: lightroom-catalog-catalog-response-structure
- name: Adobe Lightroom Catalog Error Response Structure
  property_count: 2
  slug: lightroom-catalog-error-response-structure
- name: Adobe Lightroom Firefly Services Apply Presets Request Structure
  property_count: 2
  slug: lightroom-firefly-services-apply-presets-request-structure
- name: Adobe Lightroom Firefly Services Auto Straighten Request Structure
  property_count: 2
  slug: lightroom-firefly-services-auto-straighten-request-structure
- name: Adobe Lightroom Firefly Services Auto Tone Request Structure
  property_count: 2
  slug: lightroom-firefly-services-auto-tone-request-structure
- name: Adobe Lightroom Firefly Services Edit Image Request Structure
  property_count: 3
  slug: lightroom-firefly-services-edit-image-request-structure
- name: Adobe Lightroom Firefly Services Error Response Structure
  property_count: 4
  slug: lightroom-firefly-services-error-response-structure
- name: Adobe Lightroom Firefly Services Job Response Structure
  property_count: 5
  slug: lightroom-firefly-services-job-response-structure
- name: Adobe Lightroom Firefly Services Storage Input Structure
  property_count: 2
  slug: lightroom-firefly-services-storage-input-structure
- name: Adobe Lightroom Firefly Services Storage Output Structure
  property_count: 5
  slug: lightroom-firefly-services-storage-output-structure
- name: Adobe Lightroom Services Album Assets Request Structure
  property_count: 1
  slug: lightroom-services-album-assets-request-structure
- name: Adobe Lightroom Services Album Create Request Structure
  property_count: 2
  slug: lightroom-services-album-create-request-structure
- name: Adobe Lightroom Services Album Response Structure
  property_count: 7
  slug: lightroom-services-album-response-structure
- name: Adobe Lightroom Services Album Structure
  property_count: 6
  slug: lightroom-services-album-structure
- name: Adobe Lightroom Services Albums List Response Structure
  property_count: 2
  slug: lightroom-services-albums-list-response-structure
- name: Adobe Lightroom Services Asset Response Structure
  property_count: 7
  slug: lightroom-services-asset-response-structure
- name: Adobe Lightroom Services Asset Revision Request Structure
  property_count: 2
  slug: lightroom-services-asset-revision-request-structure
- name: Adobe Lightroom Services Asset Structure
  property_count: 7
  slug: lightroom-services-asset-structure
- name: Adobe Lightroom Services Assets List Response Structure
  property_count: 2
  slug: lightroom-services-assets-list-response-structure
- name: Adobe Lightroom Services Catalog Response Structure
  property_count: 6
  slug: lightroom-services-catalog-response-structure
- name: Adobe Lightroom Services Error Response Structure
  property_count: 3
  slug: lightroom-services-error-response-structure
- name: Adobe Lightroom Services Health Response Structure
  property_count: 1
  slug: lightroom-services-health-response-structure
- name: Adobe Lightroom Services Links Structure
  property_count: 0
  slug: lightroom-services-links-structure
jsonld:
- class_count: 0
  name: Lightroom Albums Context
  property_count: 0
  slug: lightroom-albums-context
- class_count: 0
  name: Lightroom Assets Context
  property_count: 0
  slug: lightroom-assets-context
- class_count: 0
  name: Lightroom Catalog Context
  property_count: 0
  slug: lightroom-catalog-context
- class_count: 0
  name: Lightroom Context
  property_count: 5
  slug: lightroom-context
- class_count: 0
  name: Lightroom Firefly Services Context
  property_count: 0
  slug: lightroom-firefly-services-context
- class_count: 0
  name: Lightroom Services Context
  property_count: 0
  slug: lightroom-services-context
layout: provider
modified: '2026-05-19'
name: Adobe Lightroom
nav: Providers
network: true
overview: 'Adobe Lightroom publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Album Assets API, Assets API, Auto Straighten API, and 7 more. Tagged areas include Cloud Storage, Image Editing, Metadata, Photo Management, and Photography.


  The Adobe Lightroom catalog on APIs.io includes 6 JSON-LD contexts and 3 Spectral governance rulesets.


  Adobe Lightroom''s developer surface includes changelog, getting-started guide, authentication, documentation, developer console, signup flow, engineering blog, and 44 more developer resources.'
plans:
- name: Adobe Lightroom Plans Pricing
  plan_count: 3
  slug: lightroom-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Adobe Lightroom Rate Limits
  slug: lightroom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Adobe Lightroom — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: lightroom-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Adobe Lightroom API Rules
  rule_count: 74
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 8
  slug: lightroom-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Adobe Lightroom API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 9
  slug: lightroom-spectral-rules
scopes:
- name: Adobe Lightroom Scopes
  scope_count: 3
  slug: lightroom-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.81
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 72.0
    developer_ergonomics: 56.3
    discoverability: 80.4
    operational_transparency: 50.0
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: unknown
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
    score: 33.3
screenshot: https://apis.io/screenshots/lightroom/lightroom-2026-06-20T184522.png
security:
- kind: authentication
  name: Adobe Lightroom Authentication
  slug: lightroom-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Adobe Lightroom Domain Security
  slug: lightroom-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Adobe Lightroom Vulnerability Disclosure
  slug: lightroom-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: lightroom
tags:
- Cloud Storage
- Image Editing
- Metadata
- Photo Management
- Photography
website: https://developer.adobe.com/lightroom/
---
