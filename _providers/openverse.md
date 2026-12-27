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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Openverse Agentic Access
  operation_count: 17
  slug: openverse-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.openverse.org/v1
  baseurl_source: declared
  description: These are endpoints pertaining to audio files.
  name: Openverse Audio API
  phrasing_intents:
  - id: audio_search
    intent: Search audio files
    question: How do I find public domain music tracks on Openverse?
  - id: audio_detail
    intent: Get details of an audio file
    question: What are the license, duration and file size of a specific audio track?
  - id: audio_related
    intent: Find audio tracks related to one
    question: What other audio files are similar to a given track?
  - id: audio_report
    intent: Report an audio file
    question: How do I report a music track that contains mature content?
  - id: audio_thumb
    intent: Get a thumbnail of an audio track
    question: Can I get a thumbnail image of an audio file's artwork?
  - id: audio_waveform
    intent: Get waveform peaks for an audio track
    question: Can I get the waveform peaks of a music track?
  - id: audio_stats
    intent: List audio sources and counts
    question: Which content sources have the most audio files in Openverse?
  - id: images_thumb
    intent: Get a thumbnail of an image
    question: Can I get a thumbnail of an image in the Openverse catalog?
  phrasing_ops: 8
  slug: openverse-audio-api
- baseURL: https://api.openverse.org/v1
  baseurl_source: declared
  description: Openverse provides free and open access to the Openverse API to anonymous and registered users. [Refer to the API documentation site for information on how to register](https://api.openverse.org/v1/#t
  name: Openverse Auth API
  phrasing_intents:
  - id: register
    intent: Register an application for API access
    question: How do I get a client ID and secret to call the Openverse API?
  - id: token
    intent: Get an access token for API calls
    question: How do I exchange my client credentials for an access token?
  - id: key_info
    intent: Check my API key usage and rate limit
    question: How many API requests has my key made today?
  phrasing_ops: 3
  slug: openverse-auth-api
- baseURL: https://api.openverse.org/v1
  baseurl_source: declared
  description: These are endpoints pertaining to images.
  name: Openverse Images API
  phrasing_intents:
  - id: images_search
    intent: Search openly-licensed images
    question: How do I find public domain photos of a building?
  - id: images_detail
    intent: Get details of one image
    question: What license and creator does a specific image have?
  - id: images_related
    intent: Find images related to one
    question: What other images are similar to a given image?
  - id: images_report
    intent: Report an image
    question: How do I report a photo that contains mature content?
  - id: images_oembed
    intent: Get embed data for an image URL
    question: How do I get structured embed data for an image URL?
  - id: images_stats
    intent: List content sources in the catalog
    question: Which content sources have the most images in Openverse?
  phrasing_ops: 6
  slug: openverse-images-api
artifact_total: 109
collections:
- collection_type: open
  name: Openverse audio API
  slug: open-openverse-audio-api
- collection_type: open
  name: Openverse audio auth API
  slug: open-openverse-auth-api
- collection_type: open
  name: Openverse audio images API
  slug: open-openverse-images-api
common:
- group: design
  href: https://artifacts.apis.io/openverse/rules/openverse-rules.yml
  title: ''
  type: Spectral
  url: rules/openverse-rules.yml
- group: design
  href: https://artifacts.apis.io/openverse/rules/openverse-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openverse-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/openverse/json-ld/openverse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openverse-context.jsonld
- group: design
  href: https://artifacts.apis.io/openverse/vocabulary/openverse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openverse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openverse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openverse/data-model/openverse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openverse-data-model.yml
- group: design
  href: https://artifacts.apis.io/openverse/errors/openverse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openverse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openverse/conformance/openverse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openverse-conformance.yml
- group: other
  href: https://artifacts.apis.io/openverse/overlays/openverse-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openverse-audio-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/openverse/hosts/openverse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openverse-hosts.yml
- group: build
  href: https://artifacts.apis.io/openverse/integrations/openverse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openverse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openverse/vendors/openverse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openverse-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openverse.org/api/guides/quickstart.html
- group: commercial
  href: https://artifacts.apis.io/openverse/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/openverse/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openverse/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://openverse.org
- group: other
  href: https://artifacts.apis.io/openverse/capabilities/openverse-capability-edges.yml
  title: Openverse Business Capability Map
  type: CapabilityMap
  url: capabilities/openverse-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/WordPress/openverse/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/WordPress/openverse/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/WordPress/.github/blob/trunk/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/WordPress/openverse/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/WordPress/openverse/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openverse/agentic-access/openverse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openverse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openverse/security/openverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openverse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openverse/authentication/openverse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openverse-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://make.wordpress.org/openverse/feed/
coverage:
  checked: '2026-12-10'
  detail: Documentation is available at https://docs.openverse.org but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec could be found.
  evidence:
  - status: 200
    url: https://docs.openverse.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Openverse is a search engine providing programmatic access to the world's largest openly-licensed media catalog, covering 800M+ images and audio tracks from cultural institutions, museums, and creative commons sources including Flickr, Wikimedia Commons, iNaturalist, Europeana, Freesound, Jamendo, and more. Built by WordPress/Automattic under Creative Commons licensing principles.
examples:
- key_count: 30
  name: Audio_Detail_200
  slug: audio_detail_200
- key_count: 1
  name: Audio_Detail_401
  slug: audio_detail_401
- key_count: 1
  name: Audio_Detail_404
  slug: audio_detail_404
- key_count: 6
  name: Audio_Related_200
  slug: audio_related_200
- key_count: 1
  name: Audio_Related_401
  slug: audio_related_401
- key_count: 1
  name: Audio_Related_404
  slug: audio_related_404
- key_count: 3
  name: Audio_Report_201
  slug: audio_report_201
- key_count: 1
  name: Audio_Report_400
  slug: audio_report_400
- key_count: 1
  name: Audio_Report_401
  slug: audio_report_401
- key_count: 1
  name: Audio_Report_404
  slug: audio_report_404
- key_count: 6
  name: Audio_Search_200
  slug: audio_search_200
- key_count: 3
  name: Audio_Search_400
  slug: audio_search_400
- key_count: 1
  name: Audio_Search_401
  slug: audio_search_401
- key_count: 1
  name: Audio_Stats_401
  slug: audio_stats_401
- key_count: 4
  name: Audio_Thumb_401_Stub
  slug: audio_thumb_401_stub
- key_count: 4
  name: Audio_Thumb_404_Stub
  slug: audio_thumb_404_stub
- key_count: 2
  name: Audio_Waveform_200
  slug: audio_waveform_200
- key_count: 1
  name: Audio_Waveform_401
  slug: audio_waveform_401
- key_count: 1
  name: Audio_Waveform_404
  slug: audio_waveform_404
- key_count: 25
  name: Images_Detail_200
  slug: images_detail_200
- key_count: 1
  name: Images_Detail_401
  slug: images_detail_401
- key_count: 1
  name: Images_Detail_404
  slug: images_detail_404
- key_count: 8
  name: Images_Oembed_200
  slug: images_oembed_200
- key_count: 1
  name: Images_Oembed_400
  slug: images_oembed_400
- key_count: 1
  name: Images_Oembed_401
  slug: images_oembed_401
- key_count: 1
  name: Images_Oembed_404
  slug: images_oembed_404
- key_count: 6
  name: Images_Related_200
  slug: images_related_200
- key_count: 1
  name: Images_Related_401
  slug: images_related_401
- key_count: 1
  name: Images_Related_404
  slug: images_related_404
- key_count: 3
  name: Images_Report_201
  slug: images_report_201
- key_count: 1
  name: Images_Report_400
  slug: images_report_400
- key_count: 1
  name: Images_Report_401
  slug: images_report_401
- key_count: 1
  name: Images_Report_404
  slug: images_report_404
- key_count: 6
  name: Images_Search_200
  slug: images_search_200
- key_count: 3
  name: Images_Search_400
  slug: images_search_400
- key_count: 1
  name: Images_Search_401
  slug: images_search_401
- key_count: 1
  name: Images_Stats_401
  slug: images_stats_401
- key_count: 4
  name: Images_Thumb_401_Stub
  slug: images_thumb_401_stub
- key_count: 4
  name: Images_Thumb_404_Stub
  slug: images_thumb_404_stub
- key_count: 3
  name: Key_Info_200
  slug: key_info_200
- key_count: 1
  name: Key_Info_401
  slug: key_info_401
- key_count: 4
  name: Key_Info_429_Stub
  slug: key_info_429_stub
- key_count: 1
  name: Key_Info_500
  slug: key_info_500
- key_count: 3
  name: Register_201
  slug: register_201
- key_count: 1
  name: Register_400
  slug: register_400
- key_count: 4
  name: Register_401_Stub
  slug: register_401_stub
- key_count: 4
  name: Register_429_Stub
  slug: register_429_stub
- key_count: 4
  name: Token_200
  slug: token_200
- key_count: 4
  name: Token_400_Stub
  slug: token_400_stub
- key_count: 1
  name: Token_401
  slug: token_401
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://openverse.org/openverse-logo.svg
json_schemas:
- name: APIException
  property_count: 1
  slug: apiexception
- name: Audio
  property_count: 29
  slug: audio
- name: AudioAltFile
  property_count: 5
  slug: audioaltfile
- name: AudioReportRequest
  property_count: 3
  slug: audioreportrequest
- name: AudioSet
  property_count: 7
  slug: audioset
- name: AudioWaveform
  property_count: 2
  slug: audiowaveform
- name: AuthenticationFailed
  property_count: 1
  slug: authenticationfailed
- name: GrantTypeEnum
  property_count: 0
  slug: granttypeenum
- name: Image
  property_count: 24
  slug: image
- name: ImageReportRequest
  property_count: 3
  slug: imagereportrequest
- name: NotAuthenticated
  property_count: 1
  slug: notauthenticated
- name: NotFound
  property_count: 1
  slug: notfound
- name: OAuth2Application
  property_count: 4
  slug: oauth2application
- name: OAuth2KeyInfo
  property_count: 4
  slug: oauth2keyinfo
- name: OAuth2Registration
  property_count: 3
  slug: oauth2registration
- name: OAuth2Token
  property_count: 4
  slug: oauth2token
- name: OAuth2TokenRequest
  property_count: 3
  slug: oauth2tokenrequest
- name: Oembed
  property_count: 8
  slug: oembed
- name: AudioReportRequest
  property_count: 3
  slug: openverse-audio-report-request
- name: Audio
  property_count: 29
  slug: openverse-audio
- name: AudioWaveform
  property_count: 2
  slug: openverse-audio-waveform
- name: ImageReportRequest
  property_count: 3
  slug: openverse-image-report-request
- name: Image
  property_count: 24
  slug: openverse-image
- name: OAuth2Application
  property_count: 4
  slug: openverse-oauth2-application
- name: OAuth2KeyInfo
  property_count: 4
  slug: openverse-oauth2-key-info
- name: OAuth2Registration
  property_count: 3
  slug: openverse-oauth2-registration
- name: OAuth2TokenRequest
  property_count: 3
  slug: openverse-oauth2-token-request
- name: OAuth2Token
  property_count: 4
  slug: openverse-oauth2-token
- name: Oembed
  property_count: 8
  slug: openverse-oembed
- name: PaginatedAudioList
  property_count: 6
  slug: openverse-paginated-audio-list
- name: PaginatedImageList
  property_count: 6
  slug: openverse-paginated-image-list
- name: Source
  property_count: 5
  slug: openverse-source
- name: PaginatedAudioList
  property_count: 6
  slug: paginatedaudiolist
- name: PaginatedImageList
  property_count: 6
  slug: paginatedimagelist
- name: ReasonEnum
  property_count: 0
  slug: reasonenum
- name: Source
  property_count: 5
  slug: source
- name: Tag
  property_count: 3
  slug: tag
- name: TypeEnum
  property_count: 0
  slug: typeenum
- name: ValidationError
  property_count: 1
  slug: validationerror
- name: VersionEnum
  property_count: 0
  slug: versionenum
jsonld:
- class_count: 30
  name: context Context
  property_count: 9
  slug: context
- class_count: 26
  name: Openverse Context
  property_count: 68
  slug: openverse-context
- class_count: 0
  name: Openverse Context
  property_count: 0
  slug: openverse
layout: provider
modified: '2026-09-16'
name: Openverse
nav: Providers
network: true
overview: 'Openverse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Audio API, Auth API, and Images API. Tagged areas include Image, Audio, Creative Commons, Open Media, and Search.


  The Openverse catalog on APIs.io includes 3 JSON-LD contexts and 2 Spectral governance rulesets.


  Openverse''s developer surface includes getting-started guide, authentication, engineering blog, and 24 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 23
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Openverse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openverse-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Openverse API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 5
  slug: openverse-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 13.3
      score: 11.6
      weight: 0.15
    - against: base
      contribution: 2.66
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.1
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openverse/openverse-2026-06-20T191047.png
security:
- kind: authentication
  name: Openverse Authentication
  slug: openverse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Openverse Domain Security
  slug: openverse-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: openverse-auth-register-token-keyinfo
  slug: openverse-auth-register-token-keyinfo
  url: https://artifacts.apis.io/openverse/skills/openverse-auth-register-token-keyinfo.md
- name: openverse-images-search-detail-related
  slug: openverse-images-search-detail-related
  url: https://artifacts.apis.io/openverse/skills/openverse-images-search-detail-related.md
slug: openverse
tags:
- Image
- Audio
- Creative Commons
- Open Media
- Search
- Open Data
- Cultural Heritage
- Museums
website: https://openverse.org
---
