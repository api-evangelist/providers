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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SeedVideo AI Agentic Access
  operation_count: 3
  slug: seeddance-io-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Use the SeedVideo AI API to create video tasks, track their status, and check your available credits.
  name: SeedVideo AI
  slug: seedvideo-ai
- baseURL: https://www.seeddance.io
  baseurl_source: declared
  description: Check total, reserved, and available credits.
  name: SeedVideo AI Credits API
  slug: seeddance-io-credits-api
- baseURL: https://www.seeddance.io
  baseurl_source: declared
  description: Check the status of tasks created by your account.
  name: SeedVideo AI Tasks API
  slug: seeddance-io-tasks-api
- baseURL: https://www.seeddance.io
  baseurl_source: declared
  description: Create videos with Seedance models.
  name: SeedVideo AI Video generation API
  slug: seeddance-io-video-generation-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/seeddance-io/capabilities/seeddance-io-capability-edges.yml
  title: SeedVideo AI Business Capability Map
  type: CapabilityMap
  url: capabilities/seeddance-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/seeddance-io/rate-limits/seeddance-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seeddance-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/seeddance-io/conventions/seeddance-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seeddance-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/seeddance-io/agentic-access/seeddance-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seeddance-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/seeddance-io/rules/seeddance-io-rules.yml
  title: ''
  type: Spectral
  url: rules/seeddance-io-rules.yml
- group: design
  href: https://artifacts.apis.io/seeddance-io/json-ld/seeddance-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seeddance-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/seeddance-io/vocabulary/seeddance-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seeddance-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/seeddance-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seeddance-io/data-model/seeddance-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seeddance-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/seeddance-io/errors/seeddance-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seeddance-io-problem-types.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.seeddance.io/press
- group: commercial
  href: https://artifacts.apis.io/seeddance-io/plans/seeddance-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seeddance-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seeddance-io/changelog/seeddance-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seeddance-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/seeddance-io/authentication/seeddance-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seeddance-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/seeddance-io/conformance/seeddance-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seeddance-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seeddance-io/llms/seeddance-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seeddance-io-llms.txt
- group: other
  href: https://artifacts.apis.io/seeddance-io/hosts/seeddance-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seeddance-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/seeddance-io/vendors/seeddance-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seeddance-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seeddance.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.seeddance.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seeddance.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seeddance.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.seeddance.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.seeddance.io/blog
- group: auth
  href: https://artifacts.apis.io/seeddance-io/security/seeddance-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seeddance-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seeddance.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.seeddance.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.seeddance.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.seeddance.io/docs/createVideoGeneration
created: '2026-11-04'
description: SeedVideo AI provides all‑in‑one access to Seedance, Veo, Kling and other top‑tier video models. The platform enables developers to create production‑ready videos from text, images or video in seconds via a REST API, offering generation, upscaling, and model selection capabilities for AI‑driven video creation.
image: https://www.seeddance.io/uploads/a27d29e09f0572ad727363ef49ac2fca.png
json_schemas:
- name: Credits
  property_count: 3
  slug: seeddance-io-credits
- name: TaskAccepted
  property_count: 3
  slug: seeddance-io-task-accepted
- name: Task
  property_count: 8
  slug: seeddance-io-task
- name: VideoGenerationRequest
  property_count: 13
  slug: seeddance-io-video-generation-request
jsonld:
- class_count: 6
  name: Seeddance Io Context
  property_count: 24
  slug: seeddance-io-context
layout: provider
modified: '2026-12-03'
name: SeedVideo AI
nav: Providers
network: true
overview: 'SeedVideo AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including SeedVideo AI, Credits API, Tasks API, and 1 more. Tagged areas include AI Video Generation, Video Generation, Image-to-Video, and Creative Tools.


  The SeedVideo AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeedVideo AI''s developer surface includes changelog, authentication, support, pricing, engineering blog, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: SeedVideo AI Plans Pricing
  plan_count: 3
  slug: seeddance-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: SeedVideo AI Rate Limits
  slug: seeddance-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SeedVideo AI API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: seeddance-io-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.86
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SeedVideo AI Authentication
  slug: seeddance-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SeedVideo AI Domain Security
  slug: seeddance-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: video-generation
  slug: seeddance-io-video-generation-skill
  url: https://artifacts.apis.io/seeddance-io/skills/seeddance-io-video-generation-skill.md
slug: seeddance-io
tags:
- AI Video Generation
- Video Generation
- Image-to-Video
- Creative Tools
website: https://www.seeddance.io
---
