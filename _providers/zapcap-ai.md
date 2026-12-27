---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: ZapCap Agentic Access
  operation_count: 44
  slug: zapcap-ai-agentic-access
  summary_line: 44 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.zapcap.ai
  baseurl_source: declared
  description: Your remaining API credit.
  name: ZapCap Billing API
  slug: zapcap-ai-billing-api
- baseURL: https://api.zapcap.ai
  baseurl_source: declared
  description: Upload your own fonts and use them in caption styles.
  name: ZapCap Fonts API
  slug: zapcap-ai-fonts-api
- baseURL: https://api.zapcap.ai
  baseurl_source: declared
  description: Caption styles to pass as `templateId` when you create a task.
  name: ZapCap Templates API
  slug: zapcap-ai-templates-api
- baseURL: https://api.zapcap.ai
  baseurl_source: declared
  description: What your video tasks cost, in total or split by the `tag` you set on each task.
  name: ZapCap Usage API
  slug: zapcap-ai-usage-api
- baseURL: https://api.zapcap.ai
  baseurl_source: declared
  description: Add videos, then caption, translate, dub, edit or clip them with tasks.
  name: ZapCap Videos API
  slug: zapcap-ai-videos-api
artifact_total: 21
asyncapis:
- description: ''
  name: Zapcap Ai Webhooks
  slug: zapcap-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/zapcap-ai/agentic-access/zapcap-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zapcap-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zapcap-ai/rate-limits/zapcap-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zapcap-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zapcap-ai/plans/zapcap-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zapcap-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zapcap-ai/rules/zapcap-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zapcap-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zapcap-ai/json-ld/zapcap-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zapcap-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zapcap-ai/vocabulary/zapcap-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zapcap-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zapcap-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zapcap-ai/asyncapi/zapcap-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zapcap-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zapcap-ai/data-model/zapcap-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zapcap-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zapcap-ai/authentication/zapcap-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zapcap-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/zapcap-ai/errors/zapcap-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zapcap-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zapcap-ai/conformance/zapcap-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zapcap-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zapcap-ai/llms/zapcap-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zapcap-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zapcap-ai/well-known/zapcap-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zapcap-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zapcap-ai/hosts/zapcap-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zapcap-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zapcap-ai/vendors/zapcap-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zapcap-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zapcap.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zapcap.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://app.zapcap.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.zapcap.ai/login
- group: company
  title: ''
  type: Blog
  url: https://zapcap.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.zapcap.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/zapcap-ai/security/zapcap-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zapcap-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zapcap.ai
- group: docs
  title: ''
  type: Documentation
  url: https://platform.zapcap.ai/docs/
created: '2026-12-15'
description: ZapCap provides AI-powered video captioning, translation, and dubbing services. Its platform automates subtitle generation, multi‑language dubbing, and video editing tools such as trimming, overlays, and auto‑tags. Users can create short‑form clips, add custom fonts, and integrate via API for dynamic caption overlays, webhooks, and make.com automation. The service targets creators, marketers, agencies, and developers seeking scalable video accessibility and engagement solutions.
image: https://media.zapcap.store/uploads/meta-home-social.jpg
json_schemas:
- name: CreateVideoClipTaskRequestDto
  property_count: 9
  slug: zapcap-ai-create-video-clip-task-request-dto
- name: CreateVideoTaskRequestDto
  property_count: 16
  slug: zapcap-ai-create-video-task-request-dto
- name: CreateVideoTranslationTasksRequestDto
  property_count: 14
  slug: zapcap-ai-create-video-translation-tasks-request-dto
- name: EditTaskResponseDto
  property_count: 7
  slug: zapcap-ai-edit-task-response-dto
- name: GetVideoTaskResponseDto
  property_count: 10
  slug: zapcap-ai-get-video-task-response-dto
- name: UpdateWordEntryDto
  property_count: 10
  slug: zapcap-ai-update-word-entry-dto
jsonld:
- class_count: 83
  name: Zapcap Ai Context
  property_count: 158
  slug: zapcap-ai-context
layout: provider
modified: '2026-12-15'
name: ZapCap
nav: Providers
network: true
overview: 'ZapCap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Fonts API, Templates API, and 2 more. Tagged areas include Company, Artificial Intelligence, Video, Captioning, and Dubbing.


  The ZapCap catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ZapCap''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: ZapCap Plans Pricing
  plan_count: 3
  slug: zapcap-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: ZapCap Rate Limits
  slug: zapcap-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: ZapCap API Rules
  rule_count: 71
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 9
  slug: zapcap-ai-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.31
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ZapCap Authentication
  slug: zapcap-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ZapCap Domain Security
  slug: zapcap-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: zapcap-ai-font-management
  slug: zapcap-ai-font-management
  url: https://artifacts.apis.io/zapcap-ai/skills/zapcap-ai-font-management.md
- name: zapcap-ai-upload-and-process-video
  slug: zapcap-ai-upload-and-process-video
  url: https://artifacts.apis.io/zapcap-ai/skills/zapcap-ai-upload-and-process-video.md
slug: zapcap-ai
tags:
- Company
- Artificial Intelligence
- Video
- Captioning
- Dubbing
website: https://zapcap.ai
---
