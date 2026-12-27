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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Scribiz Agentic Access
  operation_count: 41
  slug: scribiz-agentic-access
  summary_line: 41 operations · 26 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Account API from Scribiz — 5 operation(s) for account.
  name: Scribiz Account API
  slug: scribiz-account-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Auth API from Scribiz — 3 operation(s) for auth.
  name: Scribiz Auth API
  slug: scribiz-auth-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Billing API from Scribiz — 5 operation(s) for billing.
  name: Scribiz Billing API
  slug: scribiz-billing-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Gemini proxy API from Scribiz — 1 operation(s) for gemini proxy.
  name: Scribiz Gemini proxy API
  slug: scribiz-gemini-proxy-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Jobs API from Scribiz — 5 operation(s) for jobs.
  name: Scribiz Jobs API
  slug: scribiz-jobs-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The MCP API from Scribiz — 1 operation(s) for mcp.
  name: Scribiz MCP API
  slug: scribiz-mcp-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Service API from Scribiz — 3 operation(s) for service.
  name: Scribiz Service API
  slug: scribiz-service-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The Uploads API from Scribiz — 5 operation(s) for uploads.
  name: Scribiz Uploads API
  slug: scribiz-uploads-api
- baseURL: https://scribiz.com/api
  baseurl_source: declared
  description: The YouTube captions API from Scribiz — 6 operation(s) for youtube captions.
  name: Scribiz YouTube captions API
  slug: scribiz-youtube-captions-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/scribiz/capabilities/scribiz-capability-edges.yml
  title: Scribiz Business Capability Map
  type: CapabilityMap
  url: capabilities/scribiz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scribiz/agentic-access/scribiz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scribiz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scribiz/plans/scribiz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scribiz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scribiz/rules/scribiz-rules.yml
  title: ''
  type: Spectral
  url: rules/scribiz-rules.yml
- group: design
  href: https://artifacts.apis.io/scribiz/json-ld/scribiz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scribiz-context.jsonld
- group: design
  href: https://artifacts.apis.io/scribiz/vocabulary/scribiz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scribiz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scribiz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scribiz/data-model/scribiz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scribiz-data-model.yml
- group: build
  href: https://artifacts.apis.io/scribiz/cli/scribiz-cli.yml
  title: ''
  type: CLI
  url: cli/scribiz-cli.yml
- group: operate
  href: https://artifacts.apis.io/scribiz/changelog/scribiz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scribiz-changelog.yml
- group: design
  href: https://artifacts.apis.io/scribiz/conventions/scribiz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scribiz-conventions.yml
- group: design
  href: https://artifacts.apis.io/scribiz/conventions/scribiz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scribiz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scribiz/authentication/scribiz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scribiz-authentication.yml
- group: design
  href: https://artifacts.apis.io/scribiz/errors/scribiz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scribiz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scribiz/conformance/scribiz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scribiz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scribiz/llms/scribiz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scribiz-llms.txt
- group: other
  href: https://artifacts.apis.io/scribiz/a2a/scribiz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scribiz-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scribiz/well-known/scribiz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scribiz-well-known.yml
- group: other
  href: https://artifacts.apis.io/scribiz/hosts/scribiz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribiz-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribiz/vendors/scribiz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribiz-vendors.yml
- group: build
  href: https://artifacts.apis.io/scribiz/packages/scribiz-packages.yml
  title: ''
  type: SDKs
  url: packages/scribiz-packages.yml
- group: build
  href: https://artifacts.apis.io/scribiz/packages/scribiz-packages.yml
  title: ''
  type: Packages
  url: packages/scribiz-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://scribiz.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://scribiz.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://scribiz.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/scribiz/security/scribiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribiz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribiz.com
- group: docs
  title: ''
  type: Documentation
  url: https://scribiz.com/video-mcp
- group: docs
  title: ''
  type: APIReference
  url: https://scribiz.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://scribiz.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://scribiz.com/blog
- group: operate
  title: ''
  type: Support
  url: https://scribiz.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scribiz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scribiz.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Illyism
created: '2026-11-08'
description: Scribiz provides AI‑powered transcription and summarization tools for video, audio, and social media content. Users can generate SRT, VTT, TXT, and Markdown transcripts from YouTube, TikTok, Instagram, podcasts, and uploaded files. The platform offers bulk processing, playlist handling, and advanced features like speaker diarization, timestamps, and searchable archives, catering to creators, marketers, and developers needing accurate, searchable captions and summaries.
image: https://scribiz.com/opengraph-image?48e597ce32a96d89
json_schemas:
- name: BillingOffer
  property_count: 4
  slug: scribiz-billing-offer
- name: CheckoutConfirmed
  property_count: 8
  slug: scribiz-checkout-confirmed
- name: ContextRequest
  property_count: 9
  slug: scribiz-context-request
- name: Context
  property_count: 12
  slug: scribiz-context
- name: JobCreated
  property_count: 10
  slug: scribiz-job-created
- name: Job
  property_count: 20
  slug: scribiz-job
- name: Status
  property_count: 8
  slug: scribiz-status
- name: UploadChunkAck
  property_count: 4
  slug: scribiz-upload-chunk-ack
- name: Upload
  property_count: 12
  slug: scribiz-upload
- name: UploadSessionCreated
  property_count: 4
  slug: scribiz-upload-session-created
- name: UploadSessionRequest
  property_count: 5
  slug: scribiz-upload-session-request
jsonld:
- class_count: 20
  name: Scribiz Context
  property_count: 107
  slug: scribiz-context
layout: provider
modified: '2026-11-08'
name: Scribiz
nav: Providers
network: true
overview: 'Scribiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Auth API, Billing API, and 6 more. Tagged areas include Transcript, Video, Audio, Subtitle, and Summarizer.


  The Scribiz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scribiz''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, pricing, and 28 more developer resources.'
plans:
- name: Scribiz Plans Pricing
  plan_count: 3
  slug: scribiz-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Scribiz API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 9
  slug: scribiz-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.73
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scribiz Authentication
  slug: scribiz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Scribiz Domain Security
  slug: scribiz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: scribiz-billing-checkout-flow
  slug: scribiz-billing-checkout-flow
  url: https://artifacts.apis.io/scribiz/skills/scribiz-billing-checkout-flow.md
- name: scribiz-create-and-monitor-job
  slug: scribiz-create-and-monitor-job
  url: https://artifacts.apis.io/scribiz/skills/scribiz-create-and-monitor-job.md
- name: scribiz-manage-api-keys
  slug: scribiz-manage-api-keys
  url: https://artifacts.apis.io/scribiz/skills/scribiz-manage-api-keys.md
slug: scribiz
tags:
- Transcript
- Video
- Audio
- Subtitle
- Summarizer
- OCR
- Mac App
website: https://scribiz.com
---
