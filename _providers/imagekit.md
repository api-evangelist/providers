---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: ImageKit Agentic Access
  operation_count: 48
  slug: imagekit-agentic-access
  summary_line: 48 operations · 32 acting
api_count: 4
apis:
- baseURL: https://api.imagekit.io
  baseurl_source: declared
  description: The Account Management API API from ImageKit — 5 operation(s) for account management api.
  name: ImageKit Account Management API
  slug: imagekit-account-management-api-api
- baseURL: https://api.imagekit.io
  baseurl_source: declared
  description: The Caching API from ImageKit — 2 operation(s) for caching.
  name: ImageKit Caching API
  slug: imagekit-caching-api
- baseURL: https://api.imagekit.io
  baseurl_source: declared
  description: The Digital Asset Management (DAM) API from ImageKit — 22 operation(s) for digital asset management (dam).
  name: ImageKit Digital Asset Management (DAM) API
  slug: imagekit-digital-asset-management-dam-api
- baseURL: https://api.imagekit.io
  baseurl_source: declared
  description: The Dummy Test API from ImageKit — 1 operation(s) for dummy test.
  name: ImageKit Dummy Test API
  slug: imagekit-dummy-test-api
- baseURL: https://api.imagekit.io
  baseurl_source: declared
  description: The File Metadata API from ImageKit — 2 operation(s) for file metadata.
  name: ImageKit File Metadata API
  slug: imagekit-file-metadata-api
- baseURL: https://api.imagekit.io
  baseurl_source: declared
  description: The Upload File API from ImageKit — 2 operation(s) for upload file.
  name: ImageKit Upload File API
  slug: imagekit-upload-file-api
artifact_total: 68
asyncapis:
- description: ''
  name: Imagekit Webhooks
  slug: imagekit-webhooks
collections:
- collection_type: open
  name: ImageKit Account Management API API
  slug: open-imagekit-account-management-api-api
- collection_type: open
  name: ImageKit Account Management API Caching API
  slug: open-imagekit-caching-api
- collection_type: open
  name: ImageKit Account Management API Custom metadata fields API
  slug: open-imagekit-custom-metadata-fields-api
- collection_type: open
  name: ImageKit Account Management API Digital Asset Management (DAM) API
  slug: open-imagekit-digital-asset-management-dam-api
- collection_type: open
  name: ImageKit Account Management API Dummy Test API
  slug: open-imagekit-dummy-test-api
- collection_type: open
  name: ImageKit Account Management API File Metadata API
  slug: open-imagekit-file-metadata-api
- collection_type: open
  name: ImageKit Account Management API Managing assets API
  slug: open-imagekit-managing-assets-api
- collection_type: open
  name: ImageKit Account Management API Managing folders API
  slug: open-imagekit-managing-folders-api
- collection_type: open
  name: ImageKit Account Management API Origins API
  slug: open-imagekit-origins-api
- collection_type: open
  name: ImageKit Account Management API Saved Extensions API
  slug: open-imagekit-saved-extensions-api
- collection_type: open
  name: ImageKit Account Management API Upload File API
  slug: open-imagekit-upload-file-api
- collection_type: open
  name: ImageKit Account Management API URL endpoints API
  slug: open-imagekit-url-endpoints-api
common:
- group: start
  title: ''
  type: Login
  url: https://imagekit.io/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://imagekit.io/docs/quick-start-guides
- group: design
  href: https://artifacts.apis.io/imagekit/rules/imagekit-rules.yml
  title: ''
  type: Spectral
  url: rules/imagekit-rules.yml
- group: design
  href: https://artifacts.apis.io/imagekit/rules/imagekit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/imagekit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/imagekit/json-ld/imagekit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imagekit-context.jsonld
- group: agent
  href: https://artifacts.apis.io/imagekit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/imagekit/asyncapi/imagekit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/imagekit-webhooks.yml
- group: design
  href: https://artifacts.apis.io/imagekit/data-model/imagekit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imagekit-data-model.yml
- group: design
  href: https://artifacts.apis.io/imagekit/errors/imagekit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imagekit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imagekit/conformance/imagekit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imagekit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imagekit/llms/imagekit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagekit-llms.txt
- group: agent
  href: https://artifacts.apis.io/imagekit/well-known/imagekit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagekit-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagekit/hosts/imagekit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imagekit-hosts.yml
- group: build
  href: https://artifacts.apis.io/imagekit/integrations/imagekit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/imagekit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/imagekit/vendors/imagekit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imagekit-vendors.yml
- group: build
  href: https://artifacts.apis.io/imagekit/packages/imagekit-packages.yml
  title: ''
  type: SDKs
  url: packages/imagekit-packages.yml
- group: build
  href: https://artifacts.apis.io/imagekit/packages/imagekit-packages.yml
  title: ''
  type: Packages
  url: packages/imagekit-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://imagekit.io/website-analyzer/console/
- group: other
  href: https://artifacts.apis.io/imagekit/capabilities/imagekit-capability-edges.yml
  title: ImageKit Business Capability Map
  type: X-CapabilityMap
  url: capabilities/imagekit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/imagekit/agentic-access/imagekit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imagekit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imagekit/security/imagekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagekit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/imagekit/authentication/imagekit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imagekit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://imagekit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://imagekit.io/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/imagekit-developer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imagekit-io
- group: company
  title: ''
  type: Blog
  url: https://imagekit.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://imagekit.io/plans/
- group: operate
  title: ''
  type: StatusPage
  url: https://imagekitio.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ImagekitIo
- group: commercial
  href: https://artifacts.apis.io/imagekit/plans/imagekit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagekit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imagekit/rate-limits/imagekit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imagekit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imagekit/finops/imagekit-finops.yml
  title: ''
  type: FinOps
  url: finops/imagekit-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://imagekit.io/blog/rss.xml
- group: design
  href: https://artifacts.apis.io/imagekit/vocabulary/imagekit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imagekit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imagekit/json-ld/imagekit-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/imagekit-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/imagekit-developer/skills
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagekit.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagekit.io/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://imagekit.io/docs
created: '2026-06-12'
description: Real-time image and video optimization CDN with a REST API for media management, transformations, folder operations, and performance analytics. ImageKit provides a unified URL-based API with 50+ transformations, intelligent format optimization, compression, and an integrated Digital Asset Management (DAM) platform for managing and delivering media at scale.
examples:
- key_count: 2
  name: ImageKit Bulk Add Tags
  slug: imagekit-bulk-add-tags
- key_count: 2
  name: ImageKit Custom Metadata Field
  slug: imagekit-custom-metadata-field
- key_count: 3
  name: ImageKit List Files Request
  slug: imagekit-list-files-request
- key_count: 2
  name: ImageKit Purge Cache Request
  slug: imagekit-purge-cache-request
- key_count: 2
  name: ImageKit Upload File Response
  slug: imagekit-upload-file-response
- key_count: 3
  name: ImageKit Upload File
  slug: imagekit-upload-file
finops:
- has_sources: false
  method: generated
  name: ImageKit Finops
  primary_unit: ''
  service_category: ''
  slug: imagekit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imagekit.png
json_schemas:
- name: Create Saved Extension
  property_count: 3
  slug: imagekit-create-saved-extension
- name: CustomMetadataField
  property_count: 4
  slug: imagekit-custom-metadata-field
- name: CustomMetadataField
  property_count: 4
  slug: imagekit-custommetadatafield
- name: File & File Version
  property_count: 28
  slug: imagekit-file-details
- name: FileUploadV1
  property_count: 23
  slug: imagekit-file-upload-v1
- name: FileUploadV2
  property_count: 20
  slug: imagekit-file-upload-v2
- name: File & File Version
  property_count: 28
  slug: imagekit-filedetails
- name: FileUploadV1
  property_count: 23
  slug: imagekit-fileuploadv1
- name: FileUploadV2
  property_count: 20
  slug: imagekit-fileuploadv2
- name: Folder
  property_count: 7
  slug: imagekit-folder-details
- name: Folder
  property_count: 7
  slug: imagekit-folderdetails
- name: Get Image Attributes Options
  property_count: 11
  slug: imagekit-get-image-attributes-options
- name: Async Bulk Job Response
  property_count: 1
  slug: imagekit-jobresponse
- name: Metadata
  property_count: 14
  slug: imagekit-metadata
- name: Metadata
  property_count: 14
  slug: imagekit-metadata
- name: Origin request
  property_count: 0
  slug: imagekit-origin-request
- name: Origin Response
  property_count: 0
  slug: imagekit-origin-response
- name: OverlayPosition
  property_count: 6
  slug: imagekit-overlay-position
- name: Saved Extension
  property_count: 6
  slug: imagekit-saved-extension
- name: Saved Extension
  property_count: 6
  slug: imagekit-savedextension
- name: Source Options
  property_count: 7
  slug: imagekit-src-options
- name: SubtitleOverlayTransformation
  property_count: 7
  slug: imagekit-subtitle-overlay-transformation
- name: TextOverlayTransformation
  property_count: 13
  slug: imagekit-text-overlay-transformation
- name: Transformation
  property_count: 55
  slug: imagekit-transformation
- name: Update file request
  property_count: 0
  slug: imagekit-update-file-request
- name: Upload
  property_count: 25
  slug: imagekit-upload
- name: Upload
  property_count: 25
  slug: imagekit-upload
- name: URL Endpoint Schema
  property_count: 4
  slug: imagekit-url-endpoint-request
- name: URL‑endpoint Response
  property_count: 5
  slug: imagekit-url-endpoint-response
- name: UsageAnalyticsResponse
  property_count: 23
  slug: imagekit-usage-analytics-response
- name: VersionInfo
  property_count: 2
  slug: imagekit-versioninfo
jsonld:
- class_count: 0
  name: Imagekit Context
  property_count: 50
  slug: imagekit-context
layout: provider
modified: '2026-09-16'
name: ImageKit
nav: Providers
network: true
overview: 'ImageKit publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account Management API, Caching API, Digital Asset Management (DAM) API, and 3 more. Tagged areas include Image, Video, CDN, Media, and Optimization.


  The ImageKit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  ImageKit''s developer surface includes getting-started guide, sandbox, authentication, documentation, GitHub presence, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: ImageKit Plans Pricing
  plan_count: 7
  slug: imagekit-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: ImageKit Rate Limits
  slug: imagekit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ImageKit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: imagekit-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ImageKit API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 10
  slug: imagekit-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.52
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.8
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 83.4
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imagekit/imagekit-2026-06-20T183243.png
security:
- kind: authentication
  name: ImageKit Authentication
  slug: imagekit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ImageKit Domain Security
  slug: imagekit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: imagekit-list-and-view-assets
  slug: imagekit-list-and-view-assets
  url: https://artifacts.apis.io/imagekit/skills/imagekit-list-and-view-assets.md
- name: imagekit-purge-cache-status
  slug: imagekit-purge-cache-status
  url: https://artifacts.apis.io/imagekit/skills/imagekit-purge-cache-status.md
- name: imagekit-upload-file
  slug: imagekit-upload-file
  url: https://artifacts.apis.io/imagekit/skills/imagekit-upload-file.md
slug: imagekit
tags:
- Image
- Video
- CDN
- Media
- Optimization
- Transformation
- Digital Asset Management
- Storage
- Cache
- Upload
website: https://imagekit.io/
---
