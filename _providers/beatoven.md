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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Beatoven.ai Agentic Access
  operation_count: 2
  slug: beatoven-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://public-api.beatoven.ai
  baseurl_source: declared
  description: Poll asynchronous composition task status and retrieve generated assets.
  name: Beatoven.ai Tasks API
  phrasing_intents:
  - id: getTaskStatus
    intent: Check a composition task's status
    question: Has my music composition finished yet?
  phrasing_ops: 1
  slug: beatoven-tasks-api
- baseURL: https://public-api.beatoven.ai
  baseurl_source: declared
  description: Compose new tracks from natural language prompts.
  name: Beatoven.ai Tracks API
  phrasing_intents:
  - id: composeTrack
    intent: Compose a track from a prompt
    question: How do I generate a music track from a text prompt?
  phrasing_ops: 1
  slug: beatoven-tracks-api
artifact_total: 33
collections:
- collection_type: open
  name: Beatoven Composition API
  slug: open-beatoven-composition-api
- collection_type: open
  name: Beatoven Composition Tasks API
  slug: open-beatoven-tasks-api
- collection_type: open
  name: Beatoven Composition Tasks Tracks API
  slug: open-beatoven-tracks-api
common:
- group: design
  href: https://artifacts.apis.io/beatoven/rules/beatoven-rules.yml
  title: ''
  type: Spectral
  url: rules/beatoven-rules.yml
- group: design
  href: https://artifacts.apis.io/beatoven/rules/beatoven-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/beatoven-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/beatoven/rules/beatoven-composition-rules.yml
  title: ''
  type: Spectral
  url: rules/beatoven-composition-rules.yml
- group: design
  href: https://artifacts.apis.io/beatoven/vocabulary/beatoven-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beatoven-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beatoven/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beatoven/data-model/beatoven-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beatoven-data-model.yml
- group: design
  href: https://artifacts.apis.io/beatoven/errors/beatoven-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beatoven-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beatoven/conformance/beatoven-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beatoven-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beatoven/llms/beatoven-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beatoven-llms.txt
- group: other
  href: https://artifacts.apis.io/beatoven/hosts/beatoven-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beatoven-hosts.yml
- group: other
  href: https://artifacts.apis.io/beatoven/vendors/beatoven-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beatoven-vendors.yml
- group: other
  href: https://artifacts.apis.io/beatoven/capabilities/beatoven-capability-edges.yml
  title: Beatoven.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/beatoven-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/beatovenai/overview
- group: company
  title: ''
  type: Website
  url: https://www.beatoven.ai/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Beatoven/public-api/issues
- group: agent
  href: https://artifacts.apis.io/beatoven/agentic-access/beatoven-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beatoven-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beatoven/security/beatoven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beatoven-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beatoven/authentication/beatoven-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beatoven-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.beatoven.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.beatoven.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Beatoven/public-api
- group: start
  title: ''
  type: GettingStarted
  url: https://sync.beatoven.ai/apiDashboard
- group: start
  title: ''
  type: Signup
  url: https://sync.beatoven.ai/
- group: start
  title: API Dashboard
  type: Signup
  url: https://sync.beatoven.ai/apiDashboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Beatoven
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/Beatoven/public-api/tree/main/sdk
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/Beatoven/public-api/tree/main/examples
- group: build
  title: Make.com
  type: Integrations
  url: https://apps.make.com/beatoven-ai
- group: commercial
  href: https://artifacts.apis.io/beatoven/plans/beatoven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beatoven-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beatoven/rate-limits/beatoven-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beatoven-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beatoven/finops/beatoven-finops.yml
  title: ''
  type: FinOps
  url: finops/beatoven-finops.yml
- group: other
  title: ''
  type: Artists
  url: https://www.beatoven.ai/artists
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beatoven.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beatoven.ai/privacy
- group: operate
  title: hello@beatoven.ai
  type: Support
  url: mailto:hello@beatoven.ai
- group: commercial
  href: https://artifacts.apis.io/beatoven/terms/beatoven-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beatoven-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beatoven/privacy/beatoven-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beatoven-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beatoven/eligibility/beatoven-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beatoven-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beatoven/ai-preferences/beatoven-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beatoven-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beatoven/data-license/beatoven-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beatoven-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: API documentation is served as a JavaScript-rendered page with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.beatoven.ai/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-24'
description: Beatoven.ai is an Indian generative-music startup (Bengaluru, founded 2021) building text-to-music and text-to-sound-effects models for video creators, podcasters, game developers, and brands. Its Maestro Music and Maestro SFX models render royalty-free background tracks and foley from natural-language prompts, with downloads delivered as mp3, aac, or wav plus separately rendered stems (bass, chords, melody, percussion). Beatoven is Fairly Trained certified - musicians whose work appears in the training corpus receive equitable compensation. The company exposes a public REST Composition API (public-api.beatoven.ai) plus an open-source Python SDK (github.com/Beatoven/public-api), a Make.com integration, and a self-serve API dashboard. The company has raised an ~$1.3M pre-Series A led by Capital 2B and IvyCap Ventures, claims 2M+ creators and 15M+ tracks generated, and reports 96% of its revenue from international markets.
examples:
- key_count: 3
  name: Beatoven.ai Compose Request Example
  slug: beatoven-compose-request-example
- key_count: 2
  name: Beatoven.ai Compose Response Example
  slug: beatoven-compose-response-example
- key_count: 2
  name: Beatoven.ai Task Status Response Example
  slug: beatoven-task-status-response-example
features:
- Maestro Music - text-to-music generation rendered as mp3, aac, or wav
- Maestro SFX - text-to-sound-effects generation
- Stems delivery on every track - bass, chords, melody, and percussion as separate audio files
- Asynchronous task-based REST API with status polling (composing / running / composed)
- Optional looping flag for loopable backgrounds
- Bearer-token authentication, single endpoint surface (POST /api/v1/tracks/compose, GET /api/v1/tasks/{task_id})
- Open-source Python SDK (pip install via git+ subdirectory) with async/await client
- Make.com integration - Create and Compose Track, Composition Status, Make an API Call modules
- Royalty-free, non-exclusive perpetual commercial license on downloads
- Fairly Trained certification - musicians in the training set receive compensation
- Web product tiers (Trial, Creator $10/mo, Visionary $20/mo) and Pay-as-You-Go at $3/minute
- 2M+ creators, 15M+ tracks generated, 96% revenue from international markets
finops:
- has_sources: true
  method: generated
  name: Beatoven.ai Finops
  primary_unit: minute
  service_category: AI and Machine Learning
  slug: beatoven-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beatoven.png
json_schemas:
- name: Beatoven Compose Request
  property_count: 3
  slug: beatoven-compose-request
- name: Beatoven Track
  property_count: 3
  slug: beatoven-track
jsonld:
- class_count: 0
  name: Beatoven Context
  property_count: 4
  slug: beatoven-context
layout: provider
modified: '2026-05-24'
name: Beatoven.ai
nav: Providers
network: true
overview: 'Beatoven.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Tasks API and Tracks API. Tagged areas include Artificial Intelligence, Music, Music Generation, Generative Audio, and Text-to-Music.


  The Beatoven.ai catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Beatoven.ai''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, code examples, support, and 33 more developer resources.'
plans:
- name: Beatoven.ai Plans Pricing
  plan_count: 5
  slug: beatoven-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Beatoven.ai Rate Limits
  slug: beatoven-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Beatoven.ai — composition rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 2
  slug: beatoven-composition-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Beatoven.ai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: beatoven-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Beatoven.ai API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: beatoven-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.06
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 71.7
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Beatoven.ai Authentication
  slug: beatoven-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Beatoven.ai Domain Security
  slug: beatoven-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: compose-track
  slug: beatoven-compose-track
  url: https://artifacts.apis.io/beatoven/skills/beatoven-compose-track.md
slug: beatoven
tags:
- Artificial Intelligence
- Music
- Music Generation
- Generative Audio
- Text-to-Music
- Text To SFX
- Royalty-Free Music
- Background Music
- Video Creators
- Podcasts
- Stems
- Fairly Trained
- India
website: https://www.beatoven.ai/
---
