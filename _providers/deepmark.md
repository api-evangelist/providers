---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.deepmark.me
  baseurl_source: declared
  description: DeepMark Client API for audio, image and video watermarking and detection. Jobs run asynchronously (upload a file, get a job ID, download the result) and every request carries an X-Client-Api-Key head
  name: DeepMark Client API
  slug: deepmark-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/deepmark/rate-limits/deepmark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepmark-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/deepmark/rules/deepmark-rules.yml
  title: ''
  type: Spectral
  url: rules/deepmark-rules.yml
- group: design
  href: https://artifacts.apis.io/deepmark/json-ld/deepmark-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepmark-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepmark/vocabulary/deepmark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepmark-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deepmark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deepmark/data-model/deepmark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepmark-data-model.yml
- group: design
  href: https://artifacts.apis.io/deepmark/conventions/deepmark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deepmark-conventions.yml
- group: auth
  href: https://artifacts.apis.io/deepmark/authentication/deepmark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepmark-authentication.yml
- group: operate
  href: https://artifacts.apis.io/deepmark/lifecycle/deepmark-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/deepmark-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deepmark/lifecycle/deepmark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deepmark-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deepmark/errors/deepmark-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepmark-error-codes.yml
- group: design
  href: https://artifacts.apis.io/deepmark/errors/deepmark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepmark-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepmark/conformance/deepmark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepmark-conformance.yml
- group: other
  href: https://artifacts.apis.io/deepmark/overlays/deepmark-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deepmark-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deepmark/llms/deepmark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepmark-llms.txt
- group: other
  href: https://artifacts.apis.io/deepmark/hosts/deepmark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepmark-hosts.yml
- group: build
  href: https://artifacts.apis.io/deepmark/packages/deepmark-packages.yml
  title: ''
  type: SDKs
  url: packages/deepmark-packages.yml
- group: build
  href: https://artifacts.apis.io/deepmark/packages/deepmark-packages.yml
  title: ''
  type: Packages
  url: packages/deepmark-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.deepmark.me/
- group: auth
  href: https://artifacts.apis.io/deepmark/security/deepmark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepmark-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.deepmark.me/docs/vigil/overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.deepmark.me/docs/api/audio-watermarking
- group: company
  title: ''
  type: Blog
  url: https://www.deepmark.me/blog
- group: operate
  title: ''
  type: Support
  url: https://www.deepmark.me/contact
- group: start
  title: ''
  type: Login
  url: https://app.deepmark.me/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepmark
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deepmark-me
created: '2026-12-15'
description: DeepMark Inc. (deepmark.me) is a Y Combinator-backed company building AI-driven, imperceptible watermarking that embeds machine-verifiable identity into generated media. Its Vigil audio watermark acts as caller ID for AI voice agents, and its Client API offers audio, image and video watermarking and detection to support authentication, content provenance and EU AI Act Article 50 transparency compliance. It also publishes open-source audio research tools such as ANNI, AWARE and PhoneSim.
image: https://www.deepmark.me/assets/img/seo/seo.jpg
json_schemas:
- name: GetClientInferenceJobsEmbedJobIdDownloadResponse
  property_count: 1
  slug: deepmark-get-client-inference-jobs-embed-job-id-download-response
- name: GetClientModelsResponse
  property_count: 2
  slug: deepmark-get-client-models-response
- name: PostClientEmbedResponse
  property_count: 2
  slug: deepmark-post-client-embed-response
- name: PostClientInferenceJobsEmbedJobIdCancelResponse
  property_count: 1
  slug: deepmark-post-client-inference-jobs-embed-job-id-cancel-response
jsonld:
- class_count: 5
  name: Deepmark Context
  property_count: 3
  slug: deepmark-context
layout: provider
modified: '2026-12-15'
name: DeepMark
nav: Providers
network: true
overview: 'DeepMark is listed with 1 API on the [APIs.io](https://apis.io/) network: Client API. Tagged areas include Company, Watermarking, Artificial Intelligence, Voice AI, and Audio.


  The DeepMark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DeepMark''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 22 more developer resources.'
plans:
- name: DeepMark Plans Pricing
  plan_count: 0
  slug: deepmark-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: DeepMark Rate Limits
  slug: deepmark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: DeepMark API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: deepmark-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 17.9
      score: 11.7
      weight: 0.15
    base: 32.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.66
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DeepMark Authentication
  slug: deepmark-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DeepMark Domain Security
  slug: deepmark-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: cancel-a-watermark-job
  slug: deepmark-cancel-a-job
  url: https://artifacts.apis.io/deepmark/skills/deepmark-cancel-a-job.md
- name: watermark-and-verify-media
  slug: deepmark-watermark-and-verify-media
  url: https://artifacts.apis.io/deepmark/skills/deepmark-watermark-and-verify-media.md
slug: deepmark
tags:
- Company
- Watermarking
- Artificial Intelligence
- Voice AI
- Audio
- Content Provenance
- Authentication
- Compliance
- Deepfake Detection
website: https://www.deepmark.me/
---
