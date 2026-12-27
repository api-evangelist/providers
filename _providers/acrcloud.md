---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: ACRCloud Agentic Access
  operation_count: 21
  slug: acrcloud-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 1
apis:
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Upload and manage audio files and fingerprints within a bucket.
  name: ACRCloud Audio Files API
  slug: acrcloud-audio-files-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Manage broadcast-database monitoring projects and result callbacks.
  name: ACRCloud Broadcast Monitoring API
  slug: acrcloud-broadcast-monitoring-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Manage custom recognition buckets.
  name: ACRCloud Buckets API
  slug: acrcloud-buckets-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Manage file-scanning containers that detect content from buckets.
  name: ACRCloud File Scanning API
  slug: acrcloud-file-scanning-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Recognize music, custom audio, and humming from a sample or fingerprint.
  name: ACRCloud Identification API
  slug: acrcloud-identification-api
- baseURL: https://identify-eu-west-1.acrcloud.com/v1
  baseurl_source: declared
  description: Look up enriched third-party music metadata.
  name: ACRCloud Metadata API
  slug: acrcloud-metadata-api
artifact_total: 38
collections:
- collection_type: open
  name: ACRCloud Audio Files API
  slug: open-acrcloud-audio-files-api
- collection_type: open
  name: ACRCloud Audio Files Broadcast Monitoring API
  slug: open-acrcloud-broadcast-monitoring-api
- collection_type: open
  name: ACRCloud Audio Files Buckets API
  slug: open-acrcloud-buckets-api
- collection_type: open
  name: ACRCloud Audio Files File Scanning API
  slug: open-acrcloud-file-scanning-api
- collection_type: open
  name: ACRCloud Audio Files Identification API
  slug: open-acrcloud-identification-api
- collection_type: open
  name: ACRCloud Audio Files Metadata API
  slug: open-acrcloud-metadata-api
- collection_type: open
  name: ACRCloud API
  slug: open-acrcloud
common:
- group: design
  href: https://artifacts.apis.io/acrcloud/rules/acrcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/acrcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/acrcloud/json-ld/acrcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acrcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/acrcloud/vocabulary/acrcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acrcloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acrcloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acrcloud/data-model/acrcloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acrcloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/acrcloud/conformance/acrcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acrcloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acrcloud/llms/acrcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acrcloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/acrcloud/well-known/acrcloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acrcloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/acrcloud/hosts/acrcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acrcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/acrcloud/vendors/acrcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acrcloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/acrcloud/packages/acrcloud-packages.yml
  title: ''
  type: SDKs
  url: packages/acrcloud-packages.yml
- group: build
  href: https://artifacts.apis.io/acrcloud/packages/acrcloud-packages.yml
  title: ''
  type: Packages
  url: packages/acrcloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acrcloud.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acrcloud.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.acrcloud.com/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.acrcloud.com/get-started/tutorials
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.acrcloud.com\
- group: agent
  href: https://artifacts.apis.io/acrcloud/agentic-access/acrcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acrcloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acrcloud/security/acrcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acrcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acrcloud/authentication/acrcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acrcloud-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acrcloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acrcloud
- group: company
  title: ''
  type: Website
  url: https://www.acrcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acrcloud.com
- group: commercial
  href: https://artifacts.apis.io/acrcloud/plans/acrcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acrcloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acrcloud/rate-limits/acrcloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acrcloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acrcloud/finops/acrcloud-finops.yml
  title: ''
  type: FinOps
  url: finops/acrcloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://acrcloud.com/blog
coverage:
  checked: '2026-12-07'
  detail: Documentation is provided in markdown but no OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 200
    url: https://docs.acrcloud.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-21'
description: ACRCloud is a B2B automatic content recognition company offering audio recognition APIs for music identification, broadcast monitoring, copyright compliance, and metadata enrichment. Its services include HMAC‑signed Identification API for recognizing songs, humming, custom audio and live streams, as well as Console and Metadata APIs for managing buckets, file‑scanning containers, broadcast‑monitoring projects, and accessing extensive third‑party music metadata. The platform powers second‑screen experiences, copyright workflows, and speech‑to‑text features across millions of tracks.
finops:
- has_sources: true
  method: generated
  name: ACRCloud Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: acrcloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acrcloud.png
json_schemas:
- name: AudioFileList
  property_count: 2
  slug: acrcloud-audio-file-list
- name: AudioFile
  property_count: 9
  slug: acrcloud-audio-file
- name: AudioFileUpload
  property_count: 4
  slug: acrcloud-audio-file-upload
- name: BmProjectCreate
  property_count: 3
  slug: acrcloud-bm-project-create
- name: BmProject
  property_count: 5
  slug: acrcloud-bm-project
- name: BucketCreate
  property_count: 6
  slug: acrcloud-bucket-create
- name: BucketList
  property_count: 2
  slug: acrcloud-bucket-list
- name: Bucket
  property_count: 8
  slug: acrcloud-bucket
- name: FsContainerCreate
  property_count: 9
  slug: acrcloud-fs-container-create
- name: FsContainer
  property_count: 6
  slug: acrcloud-fs-container
- name: IdentifyRequest
  property_count: 7
  slug: acrcloud-identify-request
- name: IdentifyResponse
  property_count: 3
  slug: acrcloud-identify-response
- name: MetadataTrack
  property_count: 9
  slug: acrcloud-metadata-track
jsonld:
- class_count: 15
  name: Acrcloud Context
  property_count: 49
  slug: acrcloud-context
layout: provider
modified: '2026-06-21'
name: ACRCloud
nav: Providers
network: true
overview: 'ACRCloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audio Files API, Broadcast Monitoring API, Buckets API, and 3 more. Tagged areas include Audio, Music Recognition, Audio Fingerprinting, Broadcast Monitoring, and Metadata.


  The ACRCloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ACRCloud''s developer surface includes getting-started guide, authentication, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: ACRCloud Plans Pricing
  plan_count: 5
  slug: acrcloud-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: ACRCloud Rate Limits
  slug: acrcloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ACRCloud API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: acrcloud-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.82
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acrcloud/acrcloud-2026-07-25T181514.png
security:
- kind: authentication
  name: ACRCloud Authentication
  slug: acrcloud-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ACRCloud Domain Security
  slug: acrcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: acrcloud-audio-files-workflow
  slug: acrcloud-audio-files-workflow
  url: https://artifacts.apis.io/acrcloud/skills/acrcloud-audio-files-workflow.md
- name: acrcloud-broadcast-monitoring-setup
  slug: acrcloud-broadcast-monitoring-setup
  url: https://artifacts.apis.io/acrcloud/skills/acrcloud-broadcast-monitoring-setup.md
- name: acrcloud-identify-skill
  slug: acrcloud-identify-skill
  url: https://artifacts.apis.io/acrcloud/skills/acrcloud-identify-skill.md
- name: acrcloud-manage-file-scanning-containers
  slug: acrcloud-manage-file-scanning-containers
  url: https://artifacts.apis.io/acrcloud/skills/acrcloud-manage-file-scanning-containers.md
slug: acrcloud
tags:
- Audio
- Music Recognition
- Audio Fingerprinting
- Broadcast Monitoring
- Metadata
- Music
website: https://www.acrcloud.com
---
