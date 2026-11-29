---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Sketchfab Agentic Access
  operation_count: 24
  slug: sketchfab-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- description: Client-side JavaScript library for controlling an embedded Sketchfab 3D viewer. Exposes camera control, screenshot capture, annotation, material and texture manipulation, post-processing filters, anim
  name: Sketchfab Viewer API
  slug: sketchfab-viewer-api
- baseURL: https://api.sketchfab.com
  baseurl_source: spec
  description: Programmatic download of 3D models from Sketchfab's library in glTF, GLB, and USDZ formats. Requires end-user OAuth authentication. Source formats (FBX, OBJ, etc.) are not exposed through the public A
  name: Sketchfab Download API
  slug: sketchfab-download-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: Personal bookmarks.
  name: Sketchfab Bookmarks API
  slug: sketchfab-bookmarks-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public Sketchfab category taxonomy.
  name: Sketchfab Categories API
  slug: sketchfab-categories-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  conformant_ops: 1
  description: Group models into themed collections.
  name: Sketchfab Collections API
  slug: sketchfab-collections-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: Comments on a model.
  name: Sketchfab Comments API
  slug: sketchfab-comments-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: Likes (favorites) on a model.
  name: Sketchfab Likes API
  slug: sketchfab-likes-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  conformant_ops: 1
  description: Manage 3D models — upload, list, retrieve, update, delete.
  name: Sketchfab Models API
  slug: sketchfab-models-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: Organization, project, and member management.
  name: Sketchfab Orgs API
  slug: sketchfab-orgs-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  conformant_ops: 0
  description: Search public Sketchfab content.
  name: Sketchfab Search API
  slug: sketchfab-search-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  conformant_ops: 0
  description: Tag-based discovery.
  name: Sketchfab Tags API
  slug: sketchfab-tags-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: Retrieve user account information.
  name: Sketchfab Users API
  slug: sketchfab-users-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: oEmbed-protocol embed endpoint.
  name: Sketchfab o Embed API
  slug: sketchfab-o-embed-api
- baseURL: https://api.sketchfab.com
  baseurl_source: declared
  description: OAuth 2.0 authorization and token endpoints.
  name: Sketchfab O Auth API
  slug: sketchfab-oauth-api
artifact_total: 55
collections:
- collection_type: postman
  name: Sketchfab Download API
  slug: postman-sketchfab-download-api
- collection_type: postman
  name: Sketchfab Download OAuth API
  slug: postman-sketchfab-oauth-api
- collection_type: postman
  name: Sketchfab Download oEmbed API
  slug: postman-sketchfab-oembed-api
- collection_type: open
  name: Sketchfab Data Bookmarks API
  slug: open-sketchfab-bookmarks-api
- collection_type: open
  name: Sketchfab Data Categories API
  slug: open-sketchfab-categories-api
- collection_type: open
  name: Sketchfab Data Collections API
  slug: open-sketchfab-collections-api
- collection_type: open
  name: Sketchfab Data Comments API
  slug: open-sketchfab-comments-api
- collection_type: open
  name: Sketchfab Download API
  slug: open-sketchfab-download-api
- collection_type: open
  name: Sketchfab Data Likes API
  slug: open-sketchfab-likes-api
- collection_type: open
  name: Sketchfab Data Models API
  slug: open-sketchfab-models-api
- collection_type: open
  name: Sketchfab Download O Auth API
  slug: open-sketchfab-oauth-api
- collection_type: open
  name: Sketchfab Download O Embed API
  slug: open-sketchfab-oembed-api
- collection_type: open
  name: Sketchfab Data Orgs API
  slug: open-sketchfab-orgs-api
- collection_type: open
  name: Sketchfab Data Search API
  slug: open-sketchfab-search-api
- collection_type: open
  name: Sketchfab Data Tags API
  slug: open-sketchfab-tags-api
- collection_type: open
  name: Sketchfab Data Users API
  slug: open-sketchfab-users-api
common:
- group: company
  title: ''
  type: Website
  url: https://sketchfab.com
- group: other
  href: https://artifacts.apis.io/sketchfab/capabilities/sketchfab-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sketchfab-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sketchfab/overview
- group: agent
  href: https://artifacts.apis.io/sketchfab/agentic-access/sketchfab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sketchfab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sketchfab/security/sketchfab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sketchfab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sketchfab/authentication/sketchfab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sketchfab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sketchfab/scopes/sketchfab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sketchfab-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://sketchfab.com
- group: start
  title: ''
  type: Portal
  url: https://sketchfab.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://sketchfab.com/developers/data-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sketchfab.com/data-api/v3/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://sketchfab.com/developers/viewer
- group: docs
  title: ''
  type: Documentation
  url: https://sketchfab.com/developers/download-api
- group: docs
  title: ''
  type: Documentation
  url: https://sketchfab.com/developers/oembed
- group: docs
  title: ''
  type: Documentation
  url: https://sketchfab.com/developers/oauth
- group: docs
  title: ''
  type: Documentation
  url: https://sketchfab.com/developers/guidelines
- group: start
  title: ''
  type: GettingStarted
  url: https://sketchfab.com/developers
- group: start
  title: ''
  type: Signup
  url: https://sketchfab.com/signup
- group: start
  title: ''
  type: Login
  url: https://sketchfab.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sketchfab.com/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sketchfab.com/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sketchfab.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sketchfab.com/plans
- group: commercial
  href: https://artifacts.apis.io/sketchfab/plans/sketchfab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sketchfab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sketchfab/rate-limits/sketchfab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sketchfab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sketchfab/finops/sketchfab-finops.yml
  title: ''
  type: FinOps
  url: finops/sketchfab-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sketchfab.com/blogs/community
- group: operate
  title: ''
  type: Forums
  url: https://forum.sketchfab.com/
- group: operate
  title: ''
  type: Support
  url: https://support.fab.com/s/?ProductOrigin=Sketchfab
- group: other
  title: ''
  type: Labs
  url: https://labs.sketchfab.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sketchfab
- group: build
  title: ''
  type: SDKs
  url: https://github.com/sketchfab/viewer-api
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/sketchfab-viewer
- group: build
  title: ''
  type: SDKs
  url: https://github.com/sketchfab/sketchfab-oauth2
- group: build
  title: ''
  type: SDKs
  url: https://github.com/sketchfab/node-sketchfab
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/blender-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/unity-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/unreal-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/godot-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/c4d-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/maya-exporter
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/modo-exporter
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/3dsmax-exporter
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/lightwave-exporter
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/wordpress-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/ckeditor-plugin
- group: build
  title: ''
  type: Plugin
  url: https://github.com/sketchfab/phpbb-plugin
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/sketchfab/experiments
- group: build
  title: ''
  type: CodeExamples
  url: https://labs.sketchfab.com/experiments/configurator/
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/sketchfab/configurator-framework
- group: build
  title: ''
  type: Tools
  url: https://github.com/sketchfab/UnityGLTF
- group: build
  title: ''
  type: Tools
  url: https://github.com/sketchfab/Unity-glTF-Exporter
- group: other
  title: ''
  type: Acquirer
  url: https://www.epicgames.com/site/en-US/news/sketchfab-is-joining-epic-games
- group: other
  title: ''
  type: SuccessorPlatform
  url: https://www.fab.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sketchfab/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Sketchfab
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Sketchfab
- group: commercial
  href: https://artifacts.apis.io/sketchfab/terms/sketchfab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sketchfab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sketchfab/privacy/sketchfab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sketchfab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sketchfab/eligibility/sketchfab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sketchfab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sketchfab/ai-preferences/sketchfab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sketchfab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sketchfab/data-license/sketchfab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sketchfab-data-license.yml
created: '2026-05-25'
description: Sketchfab is the largest dedicated platform for publishing, sharing, discovering, buying, and embedding interactive 3D content on the web. Founded in Paris in 2012 by Cedric Pinson and Alban Denoyel and acquired by Epic Games on July 21, 2021, Sketchfab hosts millions of 3D models from artists, museums, scanning rigs, and studios — much of it Creative Commons licensed. The platform exposes a public REST Data API for programmatic upload and content management, a JavaScript Viewer API for controlling the embedded WebGL/WebXR viewer, a Download API delivering glTF/GLB/USDZ, an oEmbed endpoint, and OAuth 2.0 authentication, alongside native exporters for every major 3D / DCC tool. Following the Fab.com launch in 2024 the Sketchfab Store has been retired into Epic's unified content marketplace while the publishing, viewing, and developer APIs remain on sketchfab.com.
features:
- REST Data API v3 at https://api.sketchfab.com/v3/ — models, users, collections, comments, likes, bookmarks, search, organizations, projects
- OAuth 2.0 with Authorization Code, Implicit, and Password grants plus refresh-token rotation; bearer access tokens expire after one month
- Personal API tokens for server-to-server access (issued from account settings)
- JavaScript Viewer API for embedded 3D viewer control — camera, materials, textures, annotations, animation, post-processing, screenshot capture, event stream
- Download API exposing glTF, GLB, and USDZ formats; source formats (FBX, OBJ) reserved for direct contracts
- oEmbed endpoint at /oembed for one-call iframe embedding (16:9 viewer aspect)
- Public model search covering Sketchfab's library of millions of 3D models, much of it Creative Commons licensed
- Native plugins / exporters for Blender, Unity, Unreal, Godot, Cinema 4D, Maya, Modo, 3ds Max, Lightwave, ZBrush, SketchUp, KSP, Minecraft (Mineways)
- WordPress, CKEditor, phpBB, NodeBB, and Vanilla Forums content plugins for embedding models in CMS and forum platforms
- VR / AR / WebXR-ready viewer with USDZ Quick Look support for iOS Safari
- Labs experiments (annotations sync, configurator, watch configurator, screenshot generator, viewer sharing)
- Configurator framework for building product configurators on the Sketchfab viewer
- Owned by Epic Games since July 21, 2021; commerce surface migrating to Fab.com (Epic's unified marketplace launched 2024)
- Free, Plus, Premium, Premium Pro, and Enterprise plans for creators; separate Store buyer surface
finops:
- has_sources: true
  method: derived
  name: Sketchfab Finops
  primary_unit: account
  service_category: ''
  slug: sketchfab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sketchfab.png
json_schemas:
- name: Sketchfab Model
  property_count: 24
  slug: sketchfab-model
jsonld:
- class_count: 0
  name: Sketchfab Context
  property_count: 6
  slug: sketchfab-context
layout: provider
modified: '2026-09-16'
name: Sketchfab
nav: Providers
network: true
overview: 'Sketchfab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Download API, Bookmarks API, Categories API, and 11 more. Tagged areas include 3D, Models, Marketplace, Viewer, and WebGL.


  The Sketchfab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sketchfab''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 55 more developer resources.'
plans:
- name: Sketchfab Plans Pricing
  plan_count: 3
  slug: sketchfab-plans-pricing
- name: Sketchfab Price Estimates
  plan_count: 0
  slug: sketchfab-price-estimates
random_paper: 3
rate_limits:
- limit_count: 5
  name: Sketchfab Rate Limits
  slug: sketchfab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sketchfab — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sketchfab-jsonschema-spectral-rules
scopes:
- name: Sketchfab Scopes
  scope_count: 1
  slug: sketchfab-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 30
    catalog_earned: 63.7
    catalog_earned_first_party: 12.0
    catalog_gap: 51.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 9.8
    contract_quality: 71.5
    developer_ergonomics: 65.5
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sketchfab/sketchfab-2026-06-20T194108.png
security:
- kind: authentication
  name: Sketchfab Authentication
  slug: sketchfab-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sketchfab Domain Security
  slug: sketchfab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sketchfab
tags:
- 3D
- Models
- Marketplace
- Viewer
- WebGL
- glTF
- Augmented Reality
- Virtual Reality
- Creative
- Epic Games
website: https://sketchfab.com
---
