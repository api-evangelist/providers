---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Asset Custom Fieldsets API from Knak — 2 operation(s) for asset custom fieldsets.
  name: Knak Asset Custom Fieldsets API
  phrasing_intents:
  - id: getAssetCustomFieldsets
    intent: List asset custom fieldsets
    question: What custom fieldsets are defined for assets?
  - id: getAssetCustomFieldsetsByAssetCustomFieldsetIdAssetCustomFields
    intent: List asset custom fields in a fieldset
    question: Which custom fields belong to a particular asset fieldset?
  phrasing_ops: 2
  slug: knak-asset-custom-fieldsets-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Assets API from Knak — 7 operation(s) for assets.
  name: Knak Assets API
  phrasing_intents:
  - id: getAssets
    intent: List email and landing page assets
    question: Which email and landing page assets exist in my organization?
  - id: postAssets
    intent: Create an email or landing page asset
    question: How do I create a new email or landing page asset?
  - id: postAssetsGenerate
    intent: Generate an AI email from a prompt
    question: Can I generate an email automatically from a text prompt?
  - id: getAssetsByAssetId
    intent: Get an asset's details
    question: What are the details of a specific asset?
  - id: getAssetsByAssetIdContent
    intent: Get an asset's HTML content
    question: Where do I get the HTML code of an asset?
  - id: getAssetsByAssetIdPreview
    intent: Get a rendered preview of an asset
    question: Can I see how an email renders in a mobile or desktop client?
  - id: getAssetsByAssetIdCustomFields
    intent: Get an asset's custom fields
    question: What custom fields are set on an asset?
  - id: patchAssetsByAssetIdCustomFields
    intent: Edit an asset's custom fields
    question: How do I change the custom field values on an asset?
  phrasing_ops: 9
  slug: knak-assets-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The AvailablePlatforms API from Knak — 1 operation(s) for availableplatforms.
  name: Knak AvailablePlatforms API
  phrasing_intents:
  - id: getAvailablePlatforms
    intent: List platforms available to my company
    question: Which social media and messaging platforms can I send to?
  phrasing_ops: 1
  slug: knak-availableplatforms-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Brands API from Knak — 1 operation(s) for brands.
  name: Knak Brands API
  phrasing_intents:
  - id: getBrands
    intent: List all brands in the organization
    question: Which brands exist in my Knak organization?
  phrasing_ops: 1
  slug: knak-brands-api
- baseURL: https://send.knak.io/api/public/v1
  baseurl_source: declared
  description: Create, retrieve and list contacts in Knak Send.
  name: Knak Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are the contacts in my Knak account?
  - id: createContact
    intent: Create a contact
    question: How do I add a new person to my contacts?
  - id: getContact
    intent: Get a contact
    question: What are the details of one contact?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: getContactFieldValues
    intent: List a contact's field values
    question: What custom field values does a contact have?
  - id: replaceContactFieldValues
    intent: Replace a contact's field values
    question: How do I overwrite a contact's custom field values?
  - id: bulkUpsertContacts
    intent: Create or update many contacts at once
    question: Can I create or update up to 1000 contacts in one request?
  - id: bulkDeleteContacts
    intent: Delete many contacts at once
    question: How do I delete up to 1000 contacts in a single request?
  phrasing_ops: 8
  slug: knak-contacts-api
- baseURL: https://yourService.com/yourDamApi
  baseurl_source: declared
  description: Endpoints to retrieve DAM Assets. This is a contract the CUSTOMER implements so Knak can browse images from their own digital asset management system; the base URL is the placeholder host Knak publish
  name: Knak DAM Assets API
  phrasing_intents:
  - id: getV1DamAssets
    intent: List assets in a DAM folder
    question: What files are in a particular folder in our digital asset library?
  - id: getV1Search
    intent: Search DAM assets
    question: How do I find digital assets by keyword?
  phrasing_ops: 2
  slug: knak-dam-assets-api
- baseURL: https://send.knak.io/api/public/v1
  baseurl_source: declared
  description: Create and list custom contact fields (schema metadata).
  name: Knak Fields API
  phrasing_intents:
  - id: listFields
    intent: List custom contact fields
    question: What custom fields have I set up for contacts?
  - id: createField
    intent: Create a custom contact field
    question: How do I add a custom field to contacts?
  - id: listFieldValues
    intent: List distinct values of a field
    question: What values have been stored for a custom field?
  phrasing_ops: 3
  slug: knak-fields-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Integrations API from Knak — 1 operation(s) for integrations.
  name: Knak Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List company integrations
    question: Which integrations are configured for my company?
  phrasing_ops: 1
  slug: knak-integrations-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The MarketingPlatformSyncs API from Knak — 1 operation(s) for marketingplatformsyncs.
  name: Knak MarketingPlatformSyncs API
  phrasing_intents:
  - id: getMarketingPlatformSyncsBySyncHistory
    intent: Check a marketing platform sync
    question: Has my marketing platform sync finished?
  phrasing_ops: 1
  slug: knak-marketingplatformsyncs-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The MergeTags API from Knak — 2 operation(s) for mergetags.
  name: Knak MergeTags API
  phrasing_intents:
  - id: getMergeTags
    intent: List merge tags
    question: Which merge tags are available for my company?
  - id: postMergeTags
    intent: Create a merge tag
    question: How do I add a new merge tag for a platform?
  - id: getMergeTagsByMergeTagId
    intent: Get a merge tag
    question: What value and description does a specific merge tag have?
  - id: patchMergeTagsByMergeTagId
    intent: Update a merge tag
    question: Can I change the value of an existing merge tag?
  - id: deleteMergeTagsByMergeTagId
    intent: Delete a merge tag
    question: How do I remove a merge tag I no longer use?
  phrasing_ops: 5
  slug: knak-mergetags-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Modules API from Knak — 3 operation(s) for modules.
  name: Knak Modules API
  phrasing_intents:
  - id: getModules
    intent: List published modules
    question: Which email modules have been published in our organization?
  - id: getModulesByModuleId
    intent: Get a published module's metadata
    question: What metadata is stored for a specific module?
  - id: getModulesByModuleIdContent
    intent: Get a module's latest published HTML
    question: How do I get the HTML of a module's latest published version?
  phrasing_ops: 3
  slug: knak-modules-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Project Management API from Knak — 1 operation(s) for project management.
  name: Knak Project Management API
  phrasing_intents:
  - id: getAssetsByAssetIdProjectManagementLink
    intent: Get an asset's project management link
    question: What project management link is set up for an asset?
  - id: patchAssetsByAssetIdProjectManagementLink
    intent: Set or update an asset's project management link
    question: How do I point an asset at a project management URL?
  - id: deleteAssetsByAssetIdProjectManagementLink
    intent: Delete an asset's project management link
    question: How do I remove the project management link from an asset?
  phrasing_ops: 3
  slug: knak-project-management-api
- baseURL: https://yourService.com/yourValidationApi
  baseurl_source: declared
  description: The health-check ping every Knak customer-implemented contract must expose — 1 operation (GET /v1/ping). Implemented by the CUSTOMER, not by Knak; the base URL is the placeholder host Knak publishes i
  name: Knak Status API
  phrasing_intents:
  - id: getV1Ping
    intent: Check that the service is responsive
    question: Is the Knak service up and responding right now?
  phrasing_ops: 1
  slug: knak-status-api
- baseURL: https://yourService.com/your-sync-location-api
  baseurl_source: declared
  description: Endpoints to retrieve Sync Location. This is a contract the CUSTOMER implements so their own logic determines and restricts the sync location for Knak assets; the base URL is the placeholder host Knak
  name: Knak Sync Location API
  phrasing_intents:
  - id: postV1KnakSyncLocation
    intent: Provide the sync location for an asset
    question: Where does Knak call to get the sync location for an asset?
  phrasing_ops: 1
  slug: knak-sync-location-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The SyncStatuses API from Knak — 1 operation(s) for syncstatuses.
  name: Knak SyncStatuses API
  phrasing_intents:
  - id: getSyncStatusesBySyncStatusId
    intent: Get a sync status
    question: What is the status of a particular sync job?
  - id: patchSyncStatusesBySyncStatusId
    intent: Update a sync status
    question: Can I mark a sync job as failed and record an error message?
  phrasing_ops: 2
  slug: knak-syncstatuses-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Themes API from Knak — 2 operation(s) for themes.
  name: Knak Themes API
  phrasing_intents:
  - id: getThemes
    intent: List organization themes
    question: Which themes are available in my organization?
  - id: getThemesByThemeId
    intent: Get a theme by ID
    question: How do I look up one theme's details from its ID?
  phrasing_ops: 2
  slug: knak-themes-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The TranslationRequests API from Knak — 5 operation(s) for translationrequests.
  name: Knak TranslationRequests API
  phrasing_intents:
  - id: getTranslationRequests
    intent: List translation requests
    question: Which translation requests have been created for my custom integration?
  - id: postTranslationRequests
    intent: Request translations for an asset
    question: How do I request translations for an email or landing page in several languages?
  - id: getTranslationRequestsById
    intent: Get a translation request
    question: What status is a specific translation request in?
  - id: patchTranslationRequestsById
    intent: Update a translation request's status
    question: How do I mark a translation request as completed?
  - id: getTranslationRequestsByIdDownloadSource
    intent: Download a translation request's source file
    question: Can I download the original source file for a translation request?
  - id: postTranslationRequestsByIdUploadTranslation
    intent: Upload a translated file
    question: How do I upload a completed translation so it gets applied?
  - id: getTranslationLanguages
    intent: List supported translation languages
    question: Which languages can I request translations into?
  phrasing_ops: 7
  slug: knak-translationrequests-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Users API from Knak — 4 operation(s) for users.
  name: Knak Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the organization
    question: Which users exist in my Knak organization?
  - id: getUsersByUserId
    intent: Get a user's profile
    question: What are the details of a specific user?
  - id: deleteUsersByUserId
    intent: Delete a user
    question: How do I remove a user from the organization?
  - id: getUsers
    intent: List users via the SCIM /Users endpoint
    question: Can I list users using the SCIM /Users path?
  - id: postUsers
    intent: Create a user
    question: How do I add a new user to the organization?
  - id: getUsersByUserId
    intent: Get a user via the SCIM /Users path
    question: Can I fetch one user by ID using the SCIM /Users path?
  - id: putUsersByUserId
    intent: Deactivate a user (SCIM PUT)
    question: Can I deactivate a user by setting active to false with a SCIM PUT?
  - id: patchUsersByUserId
    intent: Deactivate a user (SCIM PATCH)
    question: Can I deactivate a user with a SCIM PATCH instead of PUT?
  phrasing_ops: 8
  slug: knak-users-api
- baseURL: https://yourService.com/yourValidationApi
  baseurl_source: declared
  description: The Custom Validator contract — 1 operation. This is a contract the CUSTOMER implements so Knak can run assets through their own validation pipeline; the base URL is the placeholder host Knak publishe
  name: Knak Validation API
  phrasing_intents:
  - id: postV1Validate
    intent: Validate asset content and metadata
    question: Can I run custom validation on asset content before publishing?
  phrasing_ops: 1
  slug: knak-validation-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The asset.approval_status_updated API from Knak — 0 operation(s) for asset.approval_status_updated.
  name: Knak Asset.approval Status Updated API
  slug: knak-asset-approval-status-updated-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The asset.created API from Knak — 0 operation(s) for asset.created.
  name: Knak Asset.created API
  slug: knak-asset-created-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The asset.sync_confirmation_responded API from Knak — 0 operation(s) for asset.sync_confirmation_responded.
  name: Knak Asset.sync Confirmation Responded API
  slug: knak-asset-sync-confirmation-responded-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The asset.sync_requested API from Knak — 0 operation(s) for asset.sync_requested.
  name: Knak Asset.sync Requested API
  slug: knak-asset-sync-requested-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The asset.translation_requested API from Knak — 0 operation(s) for asset.translation_requested.
  name: Knak Asset.translation Requested API
  slug: knak-asset-translation-requested-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The translation_request.created API from Knak — 0 operation(s) for translation_request.created.
  name: Knak Translation Request.created API
  slug: knak-translation-request-created-api
- baseURL: https://yourService.com/your-sync-location-api
  baseurl_source: contract
  description: Endpoints that need to be implemented to support OAuth2
  name: Knak O Auth2 API
  phrasing_intents:
  - id: postV1OauthToken
    intent: Exchange an authorization code for an access token
    question: How does Knak get an access token for my service?
  - id: getOauth2Authorize
    intent: Start the OAuth2 authorization flow
    question: Where does a user go to authorize Knak to access my service?
  - id: postOauth2Token
    intent: Exchange a refresh token for a new access token
    question: How does Knak refresh an access token?
  phrasing_ops: 3
  slug: knak-oauth2-api
- baseURL: https://enterprise.knak.io/api/published/v1
  baseurl_source: declared
  description: The Asset Folders API from Knak — 2 operation(s) for asset folders.
  name: Knak Asset Folders API
  phrasing_intents:
  - id: getAssetFolders
    intent: List asset folders
    question: Which folders hold our brand's assets?
  - id: postAssetFolders
    intent: Create an asset folder
    question: How do I create a new folder to organize assets?
  - id: patchAssetFoldersByAssetFolderId
    intent: Rename or move an asset folder
    question: How do I rename an existing folder?
  - id: deleteAssetFoldersByAssetFolderId
    intent: Delete an asset folder and its contents
    question: Can I delete a folder and everything inside it?
  phrasing_ops: 4
  slug: knak-asset-folders-api
artifact_total: 64
asyncapis:
- description: ''
  name: Knak Enterprise Webhooks
  slug: knak-enterprise-webhooks
collections:
- collection_type: open
  name: Knak Enterprise API — Asset Custom Fieldsets
  slug: open-knak-asset-custom-fieldsets-api
- collection_type: open
  name: Knak Enterprise API — AssetFolders
  slug: open-knak-assetfolders-api
- collection_type: open
  name: Knak Enterprise API — Assets
  slug: open-knak-assets-api
- collection_type: open
  name: Knak Enterprise API — AvailablePlatforms
  slug: open-knak-availableplatforms-api
- collection_type: open
  name: Knak Enterprise API — Brands
  slug: open-knak-brands-api
- collection_type: open
  name: Knak Send Contacts API Reference — Contacts
  slug: open-knak-contacts-api
- collection_type: open
  name: Custom Digital Asset Management (DAM) API Reference — DAM Assets
  slug: open-knak-dam-assets-api
- collection_type: open
  name: Knak Send Contacts API Reference — Fields
  slug: open-knak-fields-api
- collection_type: open
  name: Knak Enterprise API — Integrations
  slug: open-knak-integrations-api
- collection_type: open
  name: Knak Enterprise API — MarketingPlatformSyncs
  slug: open-knak-marketingplatformsyncs-api
- collection_type: open
  name: Knak Enterprise API — MergeTags
  slug: open-knak-mergetags-api
- collection_type: open
  name: Knak Enterprise API — Modules
  slug: open-knak-modules-api
- collection_type: open
  name: Custom Digital Asset Management (DAM) API Reference — OAuth2
  slug: open-knak-oauth2-api
- collection_type: open
  name: Knak Enterprise API — Project Management
  slug: open-knak-project-management-api
- collection_type: open
  name: Knak Custom Validator API Reference — Status
  slug: open-knak-status-api
- collection_type: open
  name: Custom Sync Location API Reference — Sync Location
  slug: open-knak-sync-location-api
- collection_type: open
  name: Knak Enterprise API — SyncStatuses
  slug: open-knak-syncstatuses-api
- collection_type: open
  name: Knak Enterprise API — Themes
  slug: open-knak-themes-api
- collection_type: open
  name: Knak Enterprise API — TranslationRequests
  slug: open-knak-translationrequests-api
- collection_type: open
  name: Knak Enterprise API — Users
  slug: open-knak-users-api
- collection_type: open
  name: Knak Custom Validator API Reference — Validation
  slug: open-knak-validation-api
common:
- group: other
  href: https://artifacts.apis.io/knak/capabilities/knak-capability-edges.yml
  title: Knak Business Capability Map
  type: CapabilityMap
  url: capabilities/knak-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/knak/security/knak-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knak-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://knak.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.knak.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.knak.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.knak.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.knak.com/welcome/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://help.knak.io/en/
- group: company
  title: ''
  type: Blog
  url: https://knak.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://knak.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://enterprise.knak.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knak.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knak.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.knak.io/
- group: auth
  title: ''
  type: Compliance
  url: https://knak.com/security/
- group: auth
  title: ''
  type: Security
  url: https://knak.com/security/
- group: auth
  href: https://artifacts.apis.io/knak/security/knak-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knak-vulnerability-disclosure.yml
- group: docs
  href: https://artifacts.apis.io/knak/openapi/_original/knak-dam-openapi-original.yml
  title: Custom DAM API
  type: OpenAPI
  url: openapi/_original/knak-dam-openapi-original.yml
- group: docs
  href: https://artifacts.apis.io/knak/openapi/_original/knak-custom-validator-openapi-original.yml
  title: Custom Validator API
  type: OpenAPI
  url: openapi/_original/knak-custom-validator-openapi-original.yml
- group: docs
  href: https://artifacts.apis.io/knak/openapi/_original/knak-custom-sync-location-openapi-original.yml
  title: Custom Sync Location API
  type: OpenAPI
  url: openapi/_original/knak-custom-sync-location-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/knak/mcp/knak-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knak-mcp.yml
- group: auth
  href: https://artifacts.apis.io/knak/authentication/knak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knak-authentication.yml
- group: auth
  href: https://artifacts.apis.io/knak/scopes/knak-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/knak-scopes.yml
- group: agent
  href: https://artifacts.apis.io/knak/well-known/knak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knak-well-known.yml
- group: design
  href: https://artifacts.apis.io/knak/conventions/knak-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knak-conventions.yml
- group: design
  href: https://artifacts.apis.io/knak/errors/knak-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knak-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knak/lifecycle/knak-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knak-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/knak/conformance/knak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knak-conformance.yml
- group: design
  href: https://artifacts.apis.io/knak/data-model/knak-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knak-data-model.yml
- group: design
  href: https://artifacts.apis.io/knak/asyncapi/knak-enterprise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/knak-enterprise-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/knak/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/knak/llms/knak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knak-llms.txt
- group: auth
  href: https://artifacts.apis.io/knak/security/knak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knak-domain-security.yml
- group: other
  href: https://artifacts.apis.io/knak/overlays/knak-enterprise-overlay.yaml
  title: Knak Enterprise API overlay
  type: Overlay
  url: overlays/knak-enterprise-overlay.yaml
- group: other
  href: https://artifacts.apis.io/knak/overlays/knak-send-overlay.yaml
  title: Knak Send Contacts API overlay
  type: Overlay
  url: overlays/knak-send-overlay.yaml
- group: other
  href: https://artifacts.apis.io/knak/overlays/knak-scim-overlay.yaml
  title: Knak SCIM API overlay
  type: Overlay
  url: overlays/knak-scim-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/knak/rate-limits/knak-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knak-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/knak/plans/knak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knak-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/knak/mcp/knak-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/knak-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/knak/errors/knak-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/knak-error-codes.yml
- group: design
  href: https://artifacts.apis.io/knak/components/knak-components.yml
  title: ''
  type: Components
  url: components/knak-components.yml
- group: commercial
  href: https://artifacts.apis.io/knak/terms/knak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/knak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/knak/privacy/knak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/knak/compliance/knak-compliance.yml
  title: ''
  type: Attestations
  url: compliance/knak-compliance.yml
- group: other
  href: https://artifacts.apis.io/knak/eligibility/knak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/knak-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/knak/data-license/knak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/knak-data-license.yml
created: '2026-07-17'
description: Knak is a no-code email and landing page creation platform built for enterprise marketing teams. Marketers design on-brand, responsive emails and landing pages in a drag-and-drop builder, then sync the finished HTML directly into their marketing automation platform (Marketo, Eloqua, Salesforce Marketing Cloud, Braze, HubSpot and others) without writing code or waiting on developers. For technical teams Knak publishes a documented developer surface -- the Knak Enterprise REST API for automating users, assets, themes, modules, brands, folders, merge tags and translation requests; the Knak Send Contacts API; a SCIM 2.0 API for identity-provider driven user provisioning; signed webhooks for asset and translation lifecycle events; a set of customer-implemented integration contracts (Custom DAM, Custom Validator, Custom Sync Location); and a hosted, OAuth 2.1 protected MCP server that lets AI clients generate and browse Knak assets.
finops:
- has_sources: true
  method: derived
  name: Knak Finops
  primary_unit: ''
  service_category: ''
  slug: knak-finops
  template: true
image: https://s3.amazonaws.com/assets.knak.io/img/Knak-Logo-Medium.png
layout: provider
mcp_servers:
- description: Remote MCP server at enterprise.knak.io over HTTP; 7 tools listed.
  name: Knak MCP Server
  slug: knak
modified: '2026-08-13'
name: Knak
nav: Providers
network: true
overview: 'Knak publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Asset Custom Fieldsets API, Assets API, AvailablePlatforms API, and 24 more. Tagged areas include Company, Email Marketing, Marketing Automation, Landing Pages, and Content Creation.


  The Knak catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Knak''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Knak Plans Pricing
  plan_count: 1
  slug: knak-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Knak Rate Limits
  slug: knak-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Knak API Rules
  rule_count: 61
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 20
  slug: knak-rules
scopes:
- name: Knak Scopes
  scope_count: 1
  slug: knak-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.21
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 7.4
      total: 27
    mcp: first-party
    skills: derived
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
    score: 33.3
screenshot: https://apis.io/screenshots/knak/knak-2026-07-25T223953.png
security:
- kind: authentication
  name: Knak Authentication
  slug: knak-authentication
  summary_line: http/oauth2/apiKey · 6 schemes
- kind: domain-security
  name: Knak Domain Security
  slug: knak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Knak Vulnerability Disclosure
  slug: knak-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Knak Trust Center
  slug: knak-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: Receive and verify Knak webhooks
  slug: knak-consume-webhooks
  url: https://artifacts.apis.io/knak/skills/knak-consume-webhooks.md
- name: Generate a Knak email and sync it to a marketing platform
  slug: knak-generate-and-sync-email
  url: https://artifacts.apis.io/knak/skills/knak-generate-and-sync-email.md
- name: Manage Knak Send contacts and fields
  slug: knak-manage-send-contacts
  url: https://artifacts.apis.io/knak/skills/knak-manage-send-contacts.md
- name: Provision and deprovision Knak users
  slug: knak-provision-users-scim
  url: https://artifacts.apis.io/knak/skills/knak-provision-users-scim.md
- name: Run a Knak asset through a translation round trip
  slug: knak-translate-asset
  url: https://artifacts.apis.io/knak/skills/knak-translate-asset.md
slug: knak
tags:
- Company
- Email Marketing
- Marketing Automation
- Landing Pages
- Content Creation
- Marketing Operations
- Campaign Management
- No-Code
- SCIM
- Webhook
website: https://knak.com/
---
