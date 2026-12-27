---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: ai& Agentic Access
  operation_count: 27
  slug: aiand-com-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.aiand.com
  baseurl_source: declared
  description: The files API from ai& — 3 operation(s) for files.
  name: ai& Files API
  slug: aiand-com-files-api
- baseURL: https://api.aiand.com
  baseurl_source: declared
  description: The logs API from ai& — 4 operation(s) for logs.
  name: ai& Logs API
  slug: aiand-com-logs-api
- baseURL: https://api.aiand.com
  baseurl_source: declared
  conformant_ops: 1
  description: The openai API from ai& — 3 operation(s) for openai.
  name: ai& Openai API
  slug: aiand-com-openai-api
- baseURL: https://api.aiand.com
  baseurl_source: declared
  description: The uploads API from ai& — 4 operation(s) for uploads.
  name: ai& Uploads API
  slug: aiand-com-uploads-api
- baseURL: https://api.aiand.com
  baseurl_source: declared
  conformant_ops: 1
  description: The videos API from ai& — 6 operation(s) for videos.
  name: ai& Videos API
  slug: aiand-com-videos-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/aiand-com/capabilities/aiand-com-capability-edges.yml
  title: ai& Business Capability Map
  type: CapabilityMap
  url: capabilities/aiand-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aiand-com/agentic-access/aiand-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiand-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aiand-com/rules/aiand-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aiand-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aiand-com/json-ld/aiand-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiand-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiand-com/vocabulary/aiand-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiand-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aiand-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiand-com/data-model/aiand-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiand-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/aiand-com/cli/aiand-com-cli.yml
  title: ''
  type: CLI
  url: cli/aiand-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/aiand-com/authentication/aiand-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiand-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/aiand-com/lifecycle/aiand-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aiand-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiand-com/errors/aiand-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiand-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiand-com/conformance/aiand-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiand-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiand-com/llms/aiand-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiand-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/aiand-com/well-known/aiand-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiand-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/aiand-com/well-known/aiand-com-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiand-com-console-security.txt
- group: auth
  href: https://artifacts.apis.io/aiand-com/well-known/aiand-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiand-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/aiand-com/well-known/aiand-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiand-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiand-com/hosts/aiand-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiand-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiand-com/vendors/aiand-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiand-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aiand.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.aiand.com/models/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.aiand.com</span
- group: auth
  href: https://artifacts.apis.io/aiand-com/security/aiand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiand-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiand.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aiand.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aiand.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aiand.com/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.aiand.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.aiand.com/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiand.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiand.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/aiand-com/security/aiand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiand-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aiand.com/
- group: commercial
  href: https://artifacts.apis.io/aiand-com/terms/aiand-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiand-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiand-com/privacy/aiand-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiand-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiand-com/eligibility/aiand-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiand-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiand-com/ai-preferences/aiand-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiand-com-ai-preferences.yml
created: '2026-11-01'
description: ai& is a Japan‑based, inference‑first intelligence company built across the full stack, delivering OpenAI‑compatible inference APIs with built‑in billing, low latency, and no cross‑border data egress. We put what AI makes possible within everyone’s reach, offering chat, completions, vision, video, and tool‑calling capabilities. Meet ai&, explore our approach, latest news, leadership, and careers.
image: https://framerusercontent.com/assets/7TnIvxoqGUzFt7diCqbcTNXWxg.png
json_schemas:
- name: AddUploadPartRequest
  property_count: 1
  slug: aiand-com-add-upload-part-request
- name: CompleteUploadRequest
  property_count: 2
  slug: aiand-com-complete-upload-request
- name: CreateChatCompletionRequest
  property_count: 25
  slug: aiand-com-create-chat-completion-request
- name: CreateChatCompletionResponse
  property_count: 7
  slug: aiand-com-create-chat-completion-response
- name: CreateFileRequest
  property_count: 2
  slug: aiand-com-create-file-request
- name: CreateResponseRequest
  property_count: 22
  slug: aiand-com-create-response-request
- name: CreateResponseResponse
  property_count: 23
  slug: aiand-com-create-response-response
- name: CreateUploadRequest
  property_count: 4
  slug: aiand-com-create-upload-request
- name: CreateVideoJobRequest
  property_count: 0
  slug: aiand-com-create-video-job-request
- name: FileDeleted
  property_count: 3
  slug: aiand-com-file-deleted
- name: FileList
  property_count: 5
  slug: aiand-com-file-list
- name: FileObject
  property_count: 8
  slug: aiand-com-file-object
- name: UploadObject
  property_count: 9
  slug: aiand-com-upload-object
- name: UploadPartObject
  property_count: 4
  slug: aiand-com-upload-part-object
- name: VideoJobObject
  property_count: 12
  slug: aiand-com-video-job-object
jsonld:
- class_count: 25
  name: Aiand Com Context
  property_count: 84
  slug: aiand-com-context
layout: provider
modified: '2026-11-01'
name: ai&
nav: Providers
network: true
overview: 'ai& publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Files API, Logs API, Openai API, and 2 more. Tagged areas include Artificial Intelligence, Japan, Inference, Machine Learning, and Startups.


  The ai& catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ai&''s developer surface includes CLI, authentication, pricing, documentation, API reference, getting-started guide, support, and 30 more developer resources.'
plans:
- name: ai& Plans Pricing
  plan_count: 0
  slug: aiand-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: ai& API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: aiand-com-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 66.7
    discoverability: 83.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ai& Authentication
  slug: aiand-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ai& Domain Security
  slug: aiand-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: chat-completions
  slug: aiand-com-chat-completions
  url: https://artifacts.apis.io/aiand-com/skills/aiand-com-chat-completions.md
- name: files
  slug: aiand-com-files
  url: https://artifacts.apis.io/aiand-com/skills/aiand-com-files.md
- name: models
  slug: aiand-com-models
  url: https://artifacts.apis.io/aiand-com/skills/aiand-com-models.md
- name: videos
  slug: aiand-com-videos
  url: https://artifacts.apis.io/aiand-com/skills/aiand-com-videos.md
slug: aiand-com
tags:
- Artificial Intelligence
- Japan
- Inference
- Machine Learning
- Startups
website: https://www.aiand.com/
---
