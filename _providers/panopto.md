---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Panopto Agentic Access
  operation_count: 89
  slug: panopto-agentic-access
  summary_line: 89 operations · 49 acting
api_count: 1
apis:
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Accessibility API
  name: Panopto Accessibility API
  slug: panopto-accessibility-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Authentication API
  name: Panopto Auth API
  slug: panopto-auth-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Caption Providers API
  name: Panopto CaptionProviders API
  slug: panopto-captionproviders-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Folder API
  name: Panopto Folders API
  slug: panopto-folders-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Group API
  name: Panopto Groups API
  slug: panopto-groups-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Playlist API
  name: Panopto Playlists API
  slug: panopto-playlists-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: 'Remote Recorder Device API. Warning: this endpoint is for Panopto''s hardware partners only and cannot be used without a partner API key.'
  name: Panopto RemoteRecorderAPI API
  slug: panopto-remoterecorderapi-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Remote Recorder Management API
  name: Panopto RemoteRecorders API
  slug: panopto-remoterecorders-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Reports API
  name: Panopto Reports API
  slug: panopto-reports-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Scheduled Recording API
  name: Panopto ScheduledRecordings API
  slug: panopto-scheduledrecordings-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Search Index Integration API
  name: Panopto SearchIndexSyncUpdates API
  slug: panopto-searchindexsyncupdates-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Session API
  name: Panopto Sessions API
  slug: panopto-sessions-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Stream API
  name: Panopto Streams API
  slug: panopto-streams-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Tag API
  name: Panopto Tags API
  slug: panopto-tags-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: User API
  name: Panopto Users API
  slug: panopto-users-api
- baseURL: https://{tenant}.hosted.panopto.com/Panopto/api/v1
  baseurl_source: declared
  description: Portals API
  name: Panopto XfpUserProfiles API
  slug: panopto-xfpuserprofiles-api
artifact_total: 40
collections:
- collection_type: open
  name: Panopto Public Accessibility API
  slug: open-panopto-accessibility-api
- collection_type: open
  name: Panopto Public Accessibility Auth API
  slug: open-panopto-auth-api
- collection_type: open
  name: Panopto Public Accessibility CaptionProviders API
  slug: open-panopto-captionproviders-api
- collection_type: open
  name: Panopto Public Accessibility Folders API
  slug: open-panopto-folders-api
- collection_type: open
  name: Panopto Public Accessibility Groups API
  slug: open-panopto-groups-api
- collection_type: open
  name: Panopto Public Accessibility Playlists API
  slug: open-panopto-playlists-api
- collection_type: open
  name: Panopto Public Accessibility RemoteRecorderAPI API
  slug: open-panopto-remoterecorderapi-api
- collection_type: open
  name: Panopto Public Accessibility RemoteRecorders API
  slug: open-panopto-remoterecorders-api
- collection_type: open
  name: Panopto Public Accessibility Reports API
  slug: open-panopto-reports-api
- collection_type: open
  name: Panopto Public Accessibility ScheduledRecordings API
  slug: open-panopto-scheduledrecordings-api
- collection_type: open
  name: Panopto Public Accessibility SearchIndexSyncUpdates API
  slug: open-panopto-searchindexsyncupdates-api
- collection_type: open
  name: Panopto Public Accessibility Sessions API
  slug: open-panopto-sessions-api
- collection_type: open
  name: Panopto Public Accessibility Streams API
  slug: open-panopto-streams-api
- collection_type: open
  name: Panopto Public Accessibility Tags API
  slug: open-panopto-tags-api
- collection_type: open
  name: Panopto Public Accessibility Users API
  slug: open-panopto-users-api
- collection_type: open
  name: Panopto Public Accessibility XfpUserProfiles API
  slug: open-panopto-xfpuserprofiles-api
common:
- group: agent
  href: https://artifacts.apis.io/panopto/agentic-access/panopto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/panopto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/panopto/security/panopto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/panopto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/panopto/security/panopto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panopto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.panopto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.panopto.com/s/topic/0TO39000000EowMGAS/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Panopto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/panopto
- group: company
  title: ''
  type: Blog
  url: https://www.panopto.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.panopto.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.panopto.com/
- group: other
  title: ''
  type: X
  url: https://x.com/Panopto
- group: commercial
  href: https://artifacts.apis.io/panopto/plans/panopto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/panopto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/panopto/rate-limits/panopto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/panopto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/panopto/finops/panopto-finops.yml
  title: ''
  type: FinOps
  url: finops/panopto-finops.yml
created: '2026-06-13'
description: Panopto is a video management platform for education and enterprise that provides a REST API for managing recordings, folders, sessions, users, and video analytics. Organizations use Panopto to capture, store, search, and share video content in corporate training and academic settings. The API supports OAuth2 authentication and enables automation of recording schedules, user and group provisioning, content organization, and integration with LMS platforms such as Canvas, Blackboard, Moodle, and D2L.
finops:
- has_sources: false
  method: generated
  name: Panopto Finops
  primary_unit: ''
  service_category: ''
  slug: panopto-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/panopto.png
json_schemas:
- name: Panopto REST API Schemas
  property_count: 0
  slug: panopto-rest-api
layout: provider
modified: '2026-06-13'
name: Panopto
nav: Providers
network: true
overview: 'Panopto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accessibility API, Auth API, CaptionProviders API, and 13 more. Tagged areas include Video Management, Education Technology, Enterprise Video, Recording, and LMS.


  The Panopto catalog on APIs.io includes 1 Spectral governance ruleset.


  Panopto''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Panopto Plans Pricing
  plan_count: 2
  slug: panopto-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Panopto Rate Limits
  slug: panopto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Panopto — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: panopto-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 18.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 44.6
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/panopto/panopto-2026-06-20T191340.png
security:
- kind: domain-security
  name: Panopto Domain Security
  slug: panopto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Panopto Vulnerability Disclosure
  slug: panopto-vulnerability-disclosure
  summary_line: no policy recorded
slug: panopto
tags:
- Video Management
- Education Technology
- Enterprise Video
- Recording
- LMS
- Video Analytics
- Content Management
website: https://www.panopto.com/
---
