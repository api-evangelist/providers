---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Google Photos Library Agentic Access
  operation_count: 19
  slug: google-photos-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 2
apis:
- baseURL: https://photoslibrary.googleapis.com/v1
  baseurl_source: declared
  description: The Albums API from Google Photos Library — 2 operation(s) for albums.
  name: Google Photos Library Albums API
  phrasing_intents:
  - id: photoslibrary.albums.share
    intent: Share an app-created album
    question: How do I make an album I created with the API shareable with others?
  - id: photoslibrary.albums.patch
    intent: Update an app-created album
    question: How do I rename an album my app created?
  - id: photoslibrary.albums.get
    intent: Get an app-created album
    question: What are the details of an album my app created?
  - id: photoslibrary.albums.batchRemoveMediaItems
    intent: Remove media items from an app-created album
    question: How do I take several photos out of an album my app created?
  - id: photoslibrary.albums.unshare
    intent: Unshare an app-created album
    question: How do I stop sharing an album my app created?
  - id: photoslibrary.albums.addEnrichment
    intent: Add an enrichment to an app-created album
    question: How do I insert an enrichment at a position in an album my app created?
  - id: photoslibrary.albums.create
    intent: Create an album in a user's library
    question: How do I create a new album in a user's Google Photos library?
  - id: photoslibrary.albums.list
    intent: List albums my app created
    question: Which albums has my app created in a user's library?
  phrasing_ops: 9
  slug: google-photos-albums-api
- baseURL: https://photoslibrary.googleapis.com
  baseurl_source: declared
  description: The SharedAlbums API from Google Photos Library — 4 operation(s) for sharedalbums.
  name: Google Photos Library Shared Albums API
  phrasing_intents:
  - id: photoslibrary.sharedAlbums.get
    intent: Open a shared album by share token
    question: How do I open a shared album when I only have its share token?
  - id: photoslibrary.sharedAlbums.join
    intent: Join a shared album
    question: How do I join a shared album I was invited to?
  - id: photoslibrary.sharedAlbums.leave
    intent: Leave a shared album
    question: How do I leave a shared album I joined?
  - id: photoslibrary.sharedAlbums.list
    intent: List shared albums
    question: Which shared albums appear in my Sharing tab?
  phrasing_ops: 4
  slug: google-photos-sharedalbums-api
- baseURL: https://photoslibrary.googleapis.com
  baseurl_source: declared
  description: The Media Items API from Google Photos Library — 5 operation(s) for media items.
  name: Google Photos Library Media Items API
  phrasing_intents:
  - id: photoslibrary.mediaItems.get
    intent: Get an app-created media item
    question: How do I fetch one media item my app uploaded to a user's library?
  - id: photoslibrary.mediaItems.patch
    intent: Update an app-created media item
    question: How do I change the description on a photo my app uploaded?
  - id: photoslibrary.mediaItems.list
    intent: List app-created media items
    question: Which photos has my app uploaded to a user's library?
  - id: photoslibrary.mediaItems.batchGet
    intent: Get several app-created media items
    question: How do I fetch a batch of app-created photos by their IDs?
  - id: photoslibrary.mediaItems.batchCreate
    intent: Upload several photos to a library
    question: How do I upload multiple photos to a user's library in one call?
  - id: photoslibrary.mediaItems.search
    intent: Search app-created media items
    question: Which photos did my app upload to a user's library?
  phrasing_ops: 6
  slug: google-photos-media-items-api
artifact_total: 28
collections:
- collection_type: open
  name: Google Photos Library Albums API
  slug: open-google-photos-albums-api
- collection_type: open
  name: Google Photos Library Albums MediaItems API
  slug: open-google-photos-mediaitems-api
- collection_type: open
  name: Google Photos Library Albums MediaItems:search API
  slug: open-google-photos-mediaitems-search-api
- collection_type: open
  name: Google Photos Library Albums SharedAlbums API
  slug: open-google-photos-sharedalbums-api
- collection_type: open
  name: Google Photos Library API
  slug: open-photos
common:
- group: other
  href: https://artifacts.apis.io/google-photos/capabilities/google-photos-capability-edges.yml
  title: Google Photos Library Business Capability Map
  type: CapabilityMap
  url: capabilities/google-photos-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-photos/rules/google-photos-rules.yml
  title: ''
  type: Spectral
  url: rules/google-photos-rules.yml
- group: design
  href: https://artifacts.apis.io/google-photos/rules/google-photos-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-photos-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-photos/json-ld/google-photos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-photos-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-photos/vocabulary/google-photos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-photos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-photos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-photos/data-model/google-photos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-photos-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-photos/changelog/google-photos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-photos-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-photos/conventions/google-photos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-photos-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/photos/support/updates
- group: design
  href: https://artifacts.apis.io/google-photos/lifecycle/google-photos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-photos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-photos/errors/google-photos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-photos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-photos/conformance/google-photos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-photos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-photos/llms/google-photos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-photos-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-photos/well-known/google-photos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-photos-security.txt
- group: agent
  href: https://artifacts.apis.io/google-photos/well-known/google-photos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-photos-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-photos/hosts/google-photos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-photos-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-photos/integrations/google-photos-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-photos-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-photos/packages/google-photos-packages.yml
  title: ''
  type: SDKs
  url: packages/google-photos-packages.yml
- group: build
  href: https://artifacts.apis.io/google-photos/packages/google-photos-packages.yml
  title: ''
  type: Packages
  url: packages/google-photos-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S556671407:1794453672231530
- group: operate
  href: https://artifacts.apis.io/google-photos/rate-limits/google-photos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-photos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-photos/finops/google-photos-finops.yml
  title: ''
  type: FinOps
  url: finops/google-photos-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-photos/agentic-access/google-photos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-photos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-photos/security/google-photos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-photos-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-photos/security/google-photos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-photos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-photos/authentication/google-photos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-photos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-photos/scopes/google-photos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-photos-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlesamples
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/photos/library/guides/get-started-library
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/photos
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/photos/library/reference/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/photos/support/release-notes
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: design
  href: https://artifacts.apis.io/google-photos/json-ld/photos.jsonld
  title: ''
  type: JSONLD
  url: json-ld/photos.jsonld
created: '2026-03-13'
description: The Google Photos Library API allows you to manage photos, videos, and albums in Google Photos. You can create and manage albums, upload and retrieve media items, search through your photo library, and share albums with other users. The API uses OAuth 2.0 for authentication and requires a Google account.
finops:
- has_sources: false
  method: generated
  name: Google Photos Library Finops
  primary_unit: request
  service_category: API
  slug: google-photos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-photos.png
json_schemas:
- name: Album
  property_count: 8
  slug: google-photos-album
- name: JoinSharedAlbumRequest
  property_count: 1
  slug: google-photos-join-shared-album-request
- name: JoinSharedAlbumResponse
  property_count: 1
  slug: google-photos-join-shared-album-response
- name: LeaveSharedAlbumRequest
  property_count: 1
  slug: google-photos-leave-shared-album-request
- name: LeaveSharedAlbumResponse
  property_count: 0
  slug: google-photos-leave-shared-album-response
- name: ListSharedAlbumsResponse
  property_count: 2
  slug: google-photos-list-shared-albums-response
- name: Google Photos Media Item
  property_count: 7
  slug: photos
jsonld:
- class_count: 47
  name: Google Photos Context
  property_count: 93
  slug: google-photos-context
- class_count: 13
  name: Photos Context
  property_count: 3
  slug: photos
layout: provider
modified: '2026-05-19'
name: Google Photos Library
nav: Providers
network: true
overview: 'Google Photos Library publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Albums API, Shared Albums API, and Media Items API. Tagged areas include Albums, Google, Image, Media, and Photos.


  The Google Photos Library catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Photos Library''s developer surface includes changelog, sandbox, authentication, getting-started guide, documentation, API reference, and 33 more developer resources.'
plans:
- name: Google Photos Library Plans Pricing
  plan_count: 0
  slug: google-photos-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Google Photos Library Rate Limits
  slug: google-photos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Photos Library — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-photos-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Photos Library API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: google-photos-rules
scopes:
- name: Google Photos Library Scopes
  scope_count: 6
  slug: google-photos-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.6
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 64.3
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-photos/google-photos-2026-06-20T182223.png
security:
- kind: authentication
  name: Google Photos Library Authentication
  slug: google-photos-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Photos Library Domain Security
  slug: google-photos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Photos Library Vulnerability Disclosure
  slug: google-photos-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: google-photos-upload-to-album
  slug: google-photos-upload-to-album
  url: https://artifacts.apis.io/google-photos/skills/google-photos-upload-to-album.md
slug: google-photos
tags:
- Albums
- Google
- Image
- Media
- Photos
- Sharing
- Storage
website: https://www.google.com/
---
