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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Arpeggi Labs Agentic Access
  operation_count: 14
  slug: arpeggi-labs-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://arpeggi.io/api/kits/v1
  baseurl_source: declared
  description: Split an audio track into vocal and instrument stems.
  name: Arpeggi Labs Stem Splitter API
  slug: arpeggi-labs-stem-splitter-api
- baseURL: https://arpeggi.io/api/kits/v1
  baseurl_source: declared
  description: Isolate vocals from a mixed audio track.
  name: Arpeggi Labs Vocal Separation API
  slug: arpeggi-labs-vocal-separation-api
- baseURL: https://arpeggi.io/api/kits/v1
  baseurl_source: declared
  description: Blend two to four voice models into a new voice model.
  name: Arpeggi Labs Voice Blender API
  slug: arpeggi-labs-voice-blender-api
- baseURL: https://arpeggi.io/api/kits/v1
  baseurl_source: declared
  description: Convert an input performance to a target voice model.
  name: Arpeggi Labs Voice Conversion API
  slug: arpeggi-labs-voice-conversion-api
- baseURL: https://arpeggi.io/api/kits/v1
  baseurl_source: declared
  description: Browse and retrieve available voice models.
  name: Arpeggi Labs Voice Models API
  slug: arpeggi-labs-voice-models-api
artifact_total: 29
collections:
- collection_type: open
  name: Kits AI Stem Splitter API
  slug: open-arpeggi-labs-stem-splitter-api
- collection_type: open
  name: Kits AI Stem Splitter Vocal Separation API
  slug: open-arpeggi-labs-vocal-separation-api
- collection_type: open
  name: Kits AI Stem Splitter Voice Blender API
  slug: open-arpeggi-labs-voice-blender-api
- collection_type: open
  name: Kits AI Stem Splitter Voice Conversion API
  slug: open-arpeggi-labs-voice-conversion-api
- collection_type: open
  name: Kits AI Stem Splitter Voice Models API
  slug: open-arpeggi-labs-voice-models-api
common:
- group: agent
  href: https://artifacts.apis.io/arpeggi-labs/agentic-access/arpeggi-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arpeggi-labs-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arpeggi-labs/plans/arpeggi-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arpeggi-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/rules/arpeggi-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/arpeggi-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/json-ld/arpeggi-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arpeggi-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/vocabulary/arpeggi-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arpeggi-labs-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/arpeggi-labs/lifecycle/arpeggi-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/arpeggi-labs-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/arpeggi-labs/a2a/arpeggi-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arpeggi-labs-a2a.yml
- group: auth
  href: https://artifacts.apis.io/arpeggi-labs/well-known/arpeggi-labs-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arpeggi-labs-help-security.txt
- group: agent
  href: https://artifacts.apis.io/arpeggi-labs/well-known/arpeggi-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arpeggi-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/arpeggi-labs/hosts/arpeggi-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arpeggi-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/arpeggi-labs/vendors/arpeggi-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arpeggi-labs-vendors.yml
- group: other
  href: https://artifacts.apis.io/arpeggi-labs/capabilities/arpeggi-labs-capability-edges.yml
  title: Arpeggi Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/arpeggi-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/arpeggi-labs/overlays/arpeggi-labs-kits-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arpeggi-labs-kits-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/arpeggi-labs/security/arpeggi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arpeggi-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arpeggi-labs/authentication/arpeggi-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arpeggi-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://kits.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.kits.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kits.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kits.ai/api-reference/introduction/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kits.ai/api-reference/introduction/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.kits.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.kits.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arpeggi-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://app.kits.ai/subscriptions
- group: start
  title: ''
  type: SignUp
  url: https://app.kits.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kits.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kits.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/arpeggi-labs/llms/arpeggi-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arpeggi-labs-llms.txt
- group: operate
  href: https://artifacts.apis.io/arpeggi-labs/rate-limits/arpeggi-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arpeggi-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/errors/arpeggi-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arpeggi-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/conventions/arpeggi-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arpeggi-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/lifecycle/arpeggi-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arpeggi-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/data-model/arpeggi-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arpeggi-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/arpeggi-labs/conformance/arpeggi-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arpeggi-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arpeggi-labs/mcp/arpeggi-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arpeggi-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arpeggi-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/arpeggi-labs/terms/arpeggi-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arpeggi-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arpeggi-labs/eligibility/arpeggi-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arpeggi-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arpeggi-labs/ai-preferences/arpeggi-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arpeggi-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arpeggi-labs/data-license/arpeggi-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arpeggi-labs-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: The provider’s docs list an OpenAPI spec URL but fetching it returns 404, so no machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://docs.kits.ai/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Arpeggi Labs is the company behind Kits AI, a studio-quality AI music and audio platform for musicians, producers, and developers. Kits AI provides voice cloning and conversion, an AI singing generator with 100+ royalty-free artist voice models, vocal isolation, stem separation, AI mastering, and a voice-model blender, alongside an ethically sourced "Earn" program that pays vocalists to license digital clones of their voice. The Kits AI API exposes these capabilities as asynchronous inference jobs over a REST interface at arpeggi.io/api/kits/v1, authenticated with a bearer API key: create a voice conversion, vocal separation, stem split, or voice-blend job, then poll for the signed output file URLs. Arpeggi Labs is an a16z portfolio company; its earlier product was Arpeggi Studio, a web3 in-browser music creation platform.'
image: https://kits.ai/opengraph-image
json_schemas:
- name: InferenceJob
  property_count: 11
  slug: arpeggi-labs-inference-job
- name: PaginatedInferenceJobs
  property_count: 2
  slug: arpeggi-labs-paginated-inference-jobs
- name: PaginatedSeparationJobs
  property_count: 2
  slug: arpeggi-labs-paginated-separation-jobs
- name: PaginationMeta
  property_count: 9
  slug: arpeggi-labs-pagination-meta
- name: PostProcessingEffects
  property_count: 4
  slug: arpeggi-labs-post-processing-effects
- name: PreProcessingEffects
  property_count: 4
  slug: arpeggi-labs-pre-processing-effects
- name: SeparationJob
  property_count: 11
  slug: arpeggi-labs-separation-job
- name: VoiceBlenderJob
  property_count: 11
  slug: arpeggi-labs-voice-blender-job
- name: VoiceModel
  property_count: 11
  slug: arpeggi-labs-voice-model
jsonld:
- class_count: 10
  name: Arpeggi Labs Context
  property_count: 54
  slug: arpeggi-labs-context
layout: provider
modified: '2026-07-18'
name: Arpeggi Labs
nav: Providers
network: true
overview: 'Arpeggi Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Stem Splitter API, Vocal Separation API, Voice Blender API, and 2 more. Tagged areas include Company, Music, Audio, Artificial Intelligence, and Voice.


  The Arpeggi Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arpeggi Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Arpeggi Labs Plans Pricing
  plan_count: 4
  slug: arpeggi-labs-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Arpeggi Labs Rate Limits
  slug: arpeggi-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Arpeggi Labs API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: arpeggi-labs-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 17.9
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.17
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 40.5
  previous_composite: 60.1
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arpeggi-labs/arpeggi-labs-2026-07-25T201241.png
security:
- kind: authentication
  name: Arpeggi Labs Authentication
  slug: arpeggi-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Arpeggi Labs Domain Security
  slug: arpeggi-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: blend-voice-models-into-a-new-voice
  slug: arpeggi-labs-blend-voices
  url: https://artifacts.apis.io/arpeggi-labs/skills/arpeggi-labs-blend-voices.md
- name: convert-a-performance-to-a-kits-ai-voice
  slug: arpeggi-labs-convert-voice
  url: https://artifacts.apis.io/arpeggi-labs/skills/arpeggi-labs-convert-voice.md
- name: separate-vocals-and-stems-from-a-track
  slug: arpeggi-labs-separate-stems
  url: https://artifacts.apis.io/arpeggi-labs/skills/arpeggi-labs-separate-stems.md
slug: arpeggi-labs
tags:
- Company
- Music
- Audio
- Artificial Intelligence
- Voice
- Machine Learning
- Generative AI
- Media
website: https://kits.ai
---
