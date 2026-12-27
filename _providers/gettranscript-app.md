---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Transcripts of public YouTube videos via a REST API.
  name: GetTranscript API
  slug: gettranscript-api
- baseURL: https://gettranscript.app/api
  baseurl_source: declared
  description: The GetTranscript API returns the existing captions (creator-provided or auto-generated) of public YouTube videos. It does not transcribe audio, so videos without captions fail and are refunded.
  name: GetTranscript API API
  slug: gettranscript-api-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/gettranscript-app/plans/gettranscript-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gettranscript-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gettranscript-app/rules/gettranscript-app-rules.yml
  title: ''
  type: Spectral
  url: rules/gettranscript-app-rules.yml
- group: design
  href: https://artifacts.apis.io/gettranscript-app/json-ld/gettranscript-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gettranscript-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/gettranscript-app/vocabulary/gettranscript-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gettranscript-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gettranscript-app/data-model/gettranscript-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gettranscript-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/gettranscript-app/errors/gettranscript-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gettranscript-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gettranscript-app/conformance/gettranscript-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gettranscript-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gettranscript-app/well-known/gettranscript-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gettranscript-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/gettranscript-app/hosts/gettranscript-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gettranscript-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/gettranscript-app/vendors/gettranscript-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gettranscript-app-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://gettranscript.app/sign-up
- group: auth
  href: https://artifacts.apis.io/gettranscript-app/security/gettranscript-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gettranscript-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gettranscript.app
- group: docs
  title: ''
  type: Documentation
  url: https://gettranscript.app/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gettranscript.app/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://gettranscript.app/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://gettranscript.app/youtube-video-to-text
- group: commercial
  title: ''
  type: Pricing
  url: https://gettranscript.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://gettranscript.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gettranscript.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gettranscript.app/terms
- group: operate
  title: ''
  type: Support
  url: https://gettranscript.app/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetTranscript
created: '2026-12-19'
description: GetTranscript provides a web-based tool and REST API for extracting YouTube video transcripts in multiple formats such as TXT, JSON, CSV, SRT, VTT, and Markdown. Users can obtain single video transcripts for free, while bulk extraction for playlists and channels uses a credit‑based pricing model. The service emphasizes privacy, does not store video content, and offers AI‑generated summaries in various languages. It supports integration with AI assistants like ChatGPT, Claude, and Gemini, and includes a developer dashboard for managing API keys and usage.
image: https://gettranscript.app/images/og-image.jpg
json_schemas:
- name: CreateJobRequest
  property_count: 1
  slug: gettranscript-app-create-job-request
- name: CreateJobResponse
  property_count: 4
  slug: gettranscript-app-create-job-response
- name: DownloadRequest
  property_count: 7
  slug: gettranscript-app-download-request
- name: JobListResponse
  property_count: 5
  slug: gettranscript-app-job-list-response
- name: JobStatusResponse
  property_count: 3
  slug: gettranscript-app-job-status-response
- name: TranscriptJson
  property_count: 5
  slug: gettranscript-app-transcript-json
jsonld:
- class_count: 10
  name: Gettranscript App Context
  property_count: 33
  slug: gettranscript-app-context
layout: provider
modified: '2026-12-19'
name: GetTranscript
nav: Providers
network: true
overview: 'GetTranscript publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Transcript Extraction, YouTube, Bulk Extraction, AI Summarization, and Export Formats.


  The GetTranscript catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetTranscript''s developer surface includes signup flow, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: GetTranscript Plans Pricing
  plan_count: 4
  slug: gettranscript-app-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: GetTranscript API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: gettranscript-app-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.75
  coverage:
    artifact_dirs: 16
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: GetTranscript Domain Security
  slug: gettranscript-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gettranscript-app
tags:
- Transcript Extraction
- YouTube
- Bulk Extraction
- AI Summarization
- Export Formats
website: https://gettranscript.app
---
