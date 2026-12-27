---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Narrador Agentic Access
  operation_count: 12
  slug: narrador-io-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.narrador.io
  baseurl_source: declared
  description: Identity and credits
  name: Narrador Account API
  slug: narrador-io-account-api
- baseURL: https://api.narrador.io
  baseurl_source: declared
  description: Voices, uploads, and audio jobs
  name: Narrador narrador files API
  slug: narrador-io-narrador-files-api
- baseURL: https://api.narrador.io
  baseurl_source: declared
  description: Post audio generations
  name: Narrador narrador X API
  slug: narrador-io-narrador-x-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/narrador-io/capabilities/narrador-io-capability-edges.yml
  title: Narrador Business Capability Map
  type: CapabilityMap
  url: capabilities/narrador-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/narrador-io/agentic-access/narrador-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/narrador-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/narrador-io/plans/narrador-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/narrador-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/narrador-io/rules/narrador-io-rules.yml
  title: ''
  type: Spectral
  url: rules/narrador-io-rules.yml
- group: design
  href: https://artifacts.apis.io/narrador-io/json-ld/narrador-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/narrador-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/narrador-io/vocabulary/narrador-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/narrador-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/narrador-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/narrador-io/data-model/narrador-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/narrador-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/narrador-io/errors/narrador-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/narrador-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/narrador-io/conformance/narrador-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/narrador-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/narrador-io/well-known/narrador-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/narrador-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/narrador-io/hosts/narrador-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/narrador-io-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://narrador.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://narrador.io/x/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://narrador.io/developers
- group: company
  title: ''
  type: Blog
  url: https://narrador.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.narrador.io/docs
- group: auth
  href: https://artifacts.apis.io/narrador-io/authentication/narrador-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/narrador-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/narrador-io/security/narrador-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narrador-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://narrador.io/
created: '2026-11-19'
description: Narrador provides a hosted text‑to‑speech service that converts documents (PDF, Word, EPUB, PowerPoint) and X (Twitter) posts into natural‑sounding audio and video. Users can upload files via the web app or call the REST/MCP API to generate speech, with optional word‑highlighted video for X posts. The platform offers a free tier, pay‑as‑you‑go credits, and integrates with AI agents such as Cursor and Claude. It emphasizes privacy, not selling user data, and supports OAuth or API‑key authentication.
image: https://narrador.io/opengraph-image
json_schemas:
- name: FilesGenerateJson
  property_count: 6
  slug: narrador-io-files-generate-json
- name: FilesJobFromText
  property_count: 5
  slug: narrador-io-files-job-from-text
- name: FilesJobFromUpload
  property_count: 5
  slug: narrador-io-files-job-from-upload
- name: FilesVoice
  property_count: 10
  slug: narrador-io-files-voice
- name: PublicApiMe
  property_count: 4
  slug: narrador-io-public-api-me
- name: XGenerationCreate
  property_count: 0
  slug: narrador-io-xgeneration-create
jsonld:
- class_count: 14
  name: Narrador Io Context
  property_count: 40
  slug: narrador-io-context
layout: provider
modified: '2026-11-19'
name: Narrador
nav: Providers
network: true
overview: 'Narrador publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, narrador files API, and narrador X API. Tagged areas include Text-to-Speech, Audio, Video, Document Conversion, and X Posts.


  The Narrador catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Narrador''s developer surface includes pricing, engineering blog, API reference, authentication, and 16 more developer resources.'
plans:
- name: Narrador Plans Pricing
  plan_count: 2
  slug: narrador-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Narrador API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 8
  slug: narrador-io-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 17.9
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Narrador Authentication
  slug: narrador-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Narrador Domain Security
  slug: narrador-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: narrador-io-generate-audio
  slug: narrador-io-generate-audio
  url: https://artifacts.apis.io/narrador-io/skills/narrador-io-generate-audio.md
slug: narrador-io
tags:
- Text-to-Speech
- Audio
- Video
- Document Conversion
- X Posts
website: https://narrador.io/
---
