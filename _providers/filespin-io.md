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
  - scopes
  - rate-limits
  - security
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: FileSpin Agentic Access
  operation_count: 91
  slug: filespin-io-agentic-access
  summary_line: 91 operations · 50 acting
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server (streamable HTTP) that lets AI agents such as Claude, ChatGPT, Codex and Cursor search, upload, tag, transform, transcode and share media in a FileSpin acco
  name: FileSpin MCP Server
  slug: filespin-mcp-server
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: 'Remove image backgrounds. Three surfaces, by where the image comes from and how many: * **An existing asset** — `GET /api/v1/assets/{asset_id}/addons/bg_remove` * **An uploaded image** — `POST /api/v1'
  name: FileSpin Addons - Background Removal API
  slug: filespin-io-addons-background-removal-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Face detection, recognition, and search capabilities
  name: FileSpin Addons - Face Recognition API
  slug: filespin-io-addons-face-recognition-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Automatic image tagging, content analysis, and OCR text extraction. FileSpin's Image Analysis addon runs vision analysis on uploaded images using Google Vision AI and extracts structured metadata that
  name: FileSpin Addons - Image Analysis API
  slug: filespin-io-addons-image-analysis-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Produce print-ready files (CMYK colour, 300 DPI) from a source image. The Print Export addon converts an image to a professional prepress file in one of four formats — CMYK TIFF (lossless), CMYK JPEG,
  name: FileSpin Addons - Print Export API
  slug: filespin-io-addons-print-export-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Generate video storyboards and thumbnails
  name: FileSpin Addons - Video Storyboard API
  slug: filespin-io-addons-video-storyboard-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Trigger image conversions, video transcodes, and addon processing for assets. **Built-in image keys:** `smart_imaging` **Built-in video keys:** `360p-video`, `480p-video`, `720p-video`, `1080p-video`,
  name: FileSpin Asset Processing API
  slug: filespin-io-asset-processing-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Manage and navigate typed relationships between assets.
  name: FileSpin Asset Relationships API
  slug: filespin-io-asset-relationships-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Manage JSON Schema definitions for structured asset metadata. Schemas enable field-based search and data validation. FileSpin uses [JSON Schema 2020-12](https://json-schema.org/specification) with a F
  name: FileSpin Asset Schemas API
  slug: filespin-io-asset-schemas-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Upload, download, delete, replace, and manage asset files. Each uploaded file creates a new asset with a unique 32-character alphanumeric UUID. **Key concepts:** - Deleting an `original` is a soft-del
  name: FileSpin Assets - Content API
  slug: filespin-io-assets-content-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Use this API to retrieve links for Asset original content file and asset conversions. You can use this API to get a content link that can be presented as a downloadable link in a web page or an app. >
  name: FileSpin Assets - Content Links API
  slug: filespin-io-assets-content-links-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Manage custom conversion files for assets. Conversions are derivative files (e.g., edited copies, custom formats) stored alongside the original asset in cloud storage. This section also covers the ass
  name: FileSpin Assets - Conversions API
  slug: filespin-io-assets-conversions-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Get and update asset metadata including core metadata (name, size, type) and custom metadata (user-defined JSON data). All asset data follows the standard **[Asset Data Format](https://developers.file
  name: FileSpin Assets - Data API
  slug: filespin-io-assets-data-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Previous and pending versions of an asset's content (content versioning). Content versioning is an account setting (`content_versioning`, see [Update Settings](https://developers.filespin.io/api-refer
  name: FileSpin Assets - Versions API
  slug: filespin-io-assets-versions-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: The Authentication API from FileSpin, for authentication.
  name: FileSpin Authentication API
  slug: filespin-io-authentication-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Manage CDN caching for asset delivery. Pre-cache (prefetch) assets for faster delivery, or purge cached assets when content changes. Supports video transcodes, image conversions, and signed URLs. Requ
  name: FileSpin CDN API
  slug: filespin-io-cdn-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Asset Collections provide a way to group assets and collaborate with other users. Collections can be private or shared within a user group. **Limits:** Maximum 300 assets per collection. **Basket:** A
  name: FileSpin Collections API
  slug: filespin-io-collections-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: 'How your assets are delivered through the FileSpin CDN: which assets are requested, by which sites and countries, in which sizes, over which campaigns and channels. Every report can be narrowed to one'
  name: FileSpin Delivery Analytics API
  slug: filespin-io-delivery-analytics-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Send a bug report, feature request or question to FileSpin support on behalf of the signed-in user.
  name: FileSpin Feedback API
  slug: filespin-io-feedback-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: 'Track the status of background processing jobs (video transcodes, batch operations, etc.). Job statuses: `QUEUED`, `IN_PROGRESS`, `COMPLETED`, `ERROR`. Video transcode jobs include detailed step track'
  name: FileSpin Jobs API
  slug: filespin-io-jobs-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Full-text search with faceted navigation across all assets. **Two-step search flow:** 1. `POST /api/v1/assets/search` - Run search, get first page of results 2. `GET /api/v1/assets/search/{search_resu
  name: FileSpin Search API
  slug: filespin-io-search-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Retrieve API usage statistics, CDN traffic, video transcode usage, addon usage, and storage metrics. Stats can be retrieved for all users in a group (consolidated) or filtered by specific user ID. Def
  name: FileSpin Usage Stats API
  slug: filespin-io-usage-stats-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: User account management, settings, and preferences
  name: FileSpin Users & Settings API
  slug: filespin-io-users-settings-api
- baseURL: https://app.filespin.io
  baseurl_source: declared
  description: Manage webhook callbacks for asset events. Configure webhook URLs in account settings to receive automatic callback notifications. **Supported events:** `file-saved`, `file-processed`, `file-data-upda
  name: FileSpin Webhooks API
  slug: filespin-io-webhooks-api
artifact_total: 46
asyncapis:
- description: ''
  name: Filespin Io Webhooks
  slug: filespin-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/filespin-io/agentic-access/filespin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filespin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filespin-io/rate-limits/filespin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filespin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filespin-io/plans/filespin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filespin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/rules/filespin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/filespin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/json-ld/filespin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filespin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/filespin-io/vocabulary/filespin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filespin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filespin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/asyncapi/filespin-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/filespin-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/data-model/filespin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filespin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/components/filespin-io-components.yml
  title: ''
  type: Components
  url: components/filespin-io-components.yml
- group: operate
  href: https://artifacts.apis.io/filespin-io/changelog/filespin-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/filespin-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/conventions/filespin-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/filespin-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/conventions/filespin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filespin-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filespin-io/security/filespin-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filespin-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/FileSpin-io/filespin-agent-plugin/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/filespin-io/security/filespin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filespin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filespin-io/scopes/filespin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/filespin-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/lifecycle/filespin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filespin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/errors/filespin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filespin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filespin-io/conformance/filespin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filespin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filespin-io/llms/filespin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filespin-io-llms.txt
- group: build
  href: https://artifacts.apis.io/filespin-io/mcp/filespin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/filespin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filespin-io/mcp/filespin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filespin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/filespin-io/well-known/filespin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filespin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/filespin-io/hosts/filespin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/filespin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/filespin-io/integrations/filespin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/filespin-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/filespin-io/vendors/filespin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/filespin-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/filespin-io/packages/filespin-io-packages.yml
  title: ''
  type: SDKs
  url: packages/filespin-io-packages.yml
- group: build
  href: https://artifacts.apis.io/filespin-io/packages/filespin-io-packages.yml
  title: ''
  type: Packages
  url: packages/filespin-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/filespin-io/authentication/filespin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filespin-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/filespin-io/security/filespin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filespin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filespin.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.filespin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.filespin.io/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.filespin.io/api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.filespin.io/intro/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.filespin.io/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://filespin.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://filespin.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filespin.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filespin.io/terms-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://filespin.io/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.filespin.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FileSpin-io
- group: operate
  title: ''
  type: Support
  url: https://filespin.io/contact
- group: build
  title: ''
  type: Integrations
  url: https://filespin.io/integrations
- group: start
  title: ''
  type: Login
  url: https://dashboard.filespin.io/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://filespin.io/trust/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://filespin.io/trust/security
created: '2026-12-25'
description: FileSpin is a digital asset management and media processing platform for images, videos and documents. Its REST API at app.filespin.io covers asset upload and ingestion, metadata and custom schemas, full-text search, collections, image conversions and on-demand image transformation, video transcoding and HLS streaming, CDN delivery and purge, usage statistics, webhooks, and paid AI addons for face recognition, image analysis, background removal and print export. FileSpin also runs a hosted, OAuth-protected MCP server at mcp.filespin.io so AI agents can search, prepare and share media under the signed-in user's permissions. FileSpin is operated by Nidhi Nova Ltd., a limited company organized under the laws of England.
image: https://framerusercontent.com/images/Rl6V3oBssItWJveBED9NlHqXdg.png
json_schemas:
- name: BatchProcessEstimate
  property_count: 10
  slug: filespin-io-batch-process-estimate
- name: BulkUpdateDataRequest
  property_count: 8
  slug: filespin-io-bulk-update-data-request
- name: NotificationList
  property_count: 1
  slug: filespin-io-notification-list
- name: SearchRequest
  property_count: 17
  slug: filespin-io-search-request
- name: UpdateDataRequest
  property_count: 8
  slug: filespin-io-update-data-request
- name: UserProfile
  property_count: 16
  slug: filespin-io-user-profile
jsonld:
- class_count: 88
  name: Filespin Io Context
  property_count: 194
  slug: filespin-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.filespin.io over streamable HTTP requiring OAuth; 46 tools listed.
  name: FileSpin MCP server
  slug: io-filespin-filespin
modified: '2026-12-25'
name: FileSpin
nav: Providers
network: true
overview: 'FileSpin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Addons - Background Removal API, Addons - Face Recognition API, Addons - Image Analysis API, and 21 more. Tagged areas include Company, Digital Asset Management, Media, Image, and Video.


  The FileSpin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FileSpin''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: FileSpin Plans Pricing
  plan_count: 3
  slug: filespin-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: FileSpin Rate Limits
  slug: filespin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: FileSpin API Rules
  rule_count: 63
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 16
  slug: filespin-io-rules
scopes:
- name: FileSpin Scopes
  scope_count: 6
  slug: filespin-io-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.02
      facet: regulatory
      mean: 15.1
      score: 48.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.06
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: FileSpin Authentication
  slug: filespin-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: FileSpin Domain Security
  slug: filespin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FileSpin Vulnerability Disclosure
  slug: filespin-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: FileSpin Trust Center
  slug: filespin-io-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: filespin-io-bulk-metadata-with-undo
  slug: filespin-io-bulk-metadata-with-undo
  url: https://artifacts.apis.io/filespin-io/skills/filespin-io-bulk-metadata-with-undo.md
- name: filespin-io-search-and-collect
  slug: filespin-io-search-and-collect
  url: https://artifacts.apis.io/filespin-io/skills/filespin-io-search-and-collect.md
- name: filespin-io-transcode-and-clip-video
  slug: filespin-io-transcode-and-clip-video
  url: https://artifacts.apis.io/filespin-io/skills/filespin-io-transcode-and-clip-video.md
- name: filespin-io-upload-and-tag-asset
  slug: filespin-io-upload-and-tag-asset
  url: https://artifacts.apis.io/filespin-io/skills/filespin-io-upload-and-tag-asset.md
slug: filespin-io
tags:
- Company
- Digital Asset Management
- Media
- Image
- Video
- CDN
- Image Processing
- MCP
- Artificial Intelligence
website: https://filespin.io/
---
