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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Audio AI API Platform providing scalable REST APIs for stem separation, dialogue/music/effects isolation and lyric alignment.
  name: Gaudio Audio AI API
  slug: gaudio-audio-ai-api
- description: Gaudiolabinc API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Gaudiolabinc API
  slug: gaudiolabinc-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/gaudiolabinc/rate-limits/gaudiolabinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gaudiolabinc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gaudiolabinc/plans/gaudiolabinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gaudiolabinc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gaudiolabinc/rules/gaudiolabinc-rules.yml
  title: ''
  type: Spectral
  url: rules/gaudiolabinc-rules.yml
- group: design
  href: https://artifacts.apis.io/gaudiolabinc/json-ld/gaudiolabinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gaudiolabinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/gaudiolabinc/vocabulary/gaudiolabinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gaudiolabinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gaudiolabinc/data-model/gaudiolabinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gaudiolabinc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gaudiolabinc/authentication/gaudiolabinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gaudiolabinc-authentication.yml
- group: design
  href: https://artifacts.apis.io/gaudiolabinc/conformance/gaudiolabinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gaudiolabinc-conformance.yml
- group: build
  href: https://artifacts.apis.io/gaudiolabinc/packages/gaudiolabinc-packages.yml
  title: ''
  type: SDKs
  url: packages/gaudiolabinc-packages.yml
- group: build
  href: https://artifacts.apis.io/gaudiolabinc/packages/gaudiolabinc-packages.yml
  title: ''
  type: Packages
  url: packages/gaudiolabinc-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gaudiolab.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.gaudiolab.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.gaudiolab.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gaudiolab.com/docs/developers/guide/getting-started/overview
- group: other
  href: https://artifacts.apis.io/gaudiolabinc/hosts/gaudiolabinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gaudiolabinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/gaudiolabinc/vendors/gaudiolabinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gaudiolabinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gaudiolabinc/security/gaudiolabinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaudiolabinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gaudiolab.com
coverage:
  checked: '2026-12-22'
  detail: Developers page loads via JavaScript; no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.gaudiolab.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gaudio Lab provides audio AI solutions, including spatial audio, AI karaoke, text‑speech synchronization, loudness normalization, and stem separation. Its technologies are used by partners, customers, and creators for content localization, dubbing, and music production. The company offers an API platform for developers to integrate its audio processing capabilities.
image: https://www.gaudiolab.com/og-default.png
json_schemas:
- name: PostDevelopersApiV1FilesUploadMultipartCompleteRequest
  property_count: 2
  slug: gaudiolabinc-post-developers-api-v1-files-upload-multipart-complete-request
- name: PostDevelopersApiV1FilesUploadMultipartCompleteResponse
  property_count: 2
  slug: gaudiolabinc-post-developers-api-v1-files-upload-multipart-complete-response
- name: PostDevelopersApiV1FilesUploadMultipartCreateRequest
  property_count: 2
  slug: gaudiolabinc-post-developers-api-v1-files-upload-multipart-create-request
- name: PostDevelopersApiV1FilesUploadMultipartCreateResponse
  property_count: 2
  slug: gaudiolabinc-post-developers-api-v1-files-upload-multipart-create-response
- name: PostDevelopersApiV1GsepMusicHqV1JobsResponse
  property_count: 2
  slug: gaudiolabinc-post-developers-api-v1-gsep-music-hq-v1-jobs-response
- name: PutDevelopersApiV1FilesUploadMultipartCompleteResponse
  property_count: 2
  slug: gaudiolabinc-put-developers-api-v1-files-upload-multipart-complete-response
jsonld:
- class_count: 7
  name: Gaudiolabinc Context
  property_count: 8
  slug: gaudiolabinc-context
layout: provider
modified: '2026-12-02'
name: Gaudiolabinc
nav: Providers
network: true
overview: 'Gaudiolabinc is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Audio AI, Speech Processing, Music Separation, Karaoke, and Spatial Audio.


  The Gaudiolabinc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gaudiolabinc''s developer surface includes authentication, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: Gaudiolabinc Plans Pricing
  plan_count: 4
  slug: gaudiolabinc-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Gaudiolabinc Rate Limits
  slug: gaudiolabinc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Gaudiolabinc API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: gaudiolabinc-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 29.7
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 41.9
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gaudiolabinc/gaudiolabinc-2026-12-08T211436.png
security:
- kind: authentication
  name: Gaudiolabinc Authentication
  slug: gaudiolabinc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gaudiolabinc Domain Security
  slug: gaudiolabinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gaudiolabinc
tags:
- Audio AI
- Speech Processing
- Music Separation
- Karaoke
- Spatial Audio
- Content Localization
- Developer Platform
website: https://www.gaudiolab.com
---
