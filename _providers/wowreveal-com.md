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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: WowReveal Agentic Access
  operation_count: 46
  slug: wowreveal-com-agentic-access
  summary_line: 46 operations · 28 acting
api_count: 1
apis:
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The Account API from WowReveal — 9 operation(s) for account.
  name: WowReveal Account API
  slug: wowreveal-com-account-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The AI Clipper API from WowReveal — 3 operation(s) for ai clipper.
  name: WowReveal AI Clipper API
  slug: wowreveal-com-ai-clipper-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The AI Studio API from WowReveal — 4 operation(s) for ai studio.
  name: WowReveal AI Studio API
  slug: wowreveal-com-ai-studio-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The Shorts API from WowReveal — 4 operation(s) for shorts.
  name: WowReveal Shorts API
  slug: wowreveal-com-shorts-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The Text tools API from WowReveal — 6 operation(s) for text tools.
  name: WowReveal Text tools API
  slug: wowreveal-com-text-tools-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The Tools API from WowReveal — 5 operation(s) for tools.
  name: WowReveal Tools API
  slug: wowreveal-com-tools-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The Uploads API from WowReveal — 3 operation(s) for uploads.
  name: WowReveal Uploads API
  slug: wowreveal-com-uploads-api
- baseURL: https://wowreveal.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from WowReveal — 4 operation(s) for webhooks.
  name: WowReveal Webhooks API
  slug: wowreveal-com-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Wowreveal Com Webhooks
  slug: wowreveal-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/wowreveal-com/capabilities/wowreveal-com-capability-edges.yml
  title: WowReveal Business Capability Map
  type: CapabilityMap
  url: capabilities/wowreveal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wowreveal-com/agentic-access/wowreveal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wowreveal-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wowreveal-com/plans/wowreveal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wowreveal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/rules/wowreveal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wowreveal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/json-ld/wowreveal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wowreveal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wowreveal-com/vocabulary/wowreveal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wowreveal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wowreveal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/asyncapi/wowreveal-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wowreveal-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/data-model/wowreveal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wowreveal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/conventions/wowreveal-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wowreveal-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/conventions/wowreveal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wowreveal-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wowreveal-com/security/wowreveal-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wowreveal-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/errors/wowreveal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wowreveal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wowreveal-com/conformance/wowreveal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wowreveal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wowreveal-com/llms/wowreveal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wowreveal-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wowreveal-com/well-known/wowreveal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wowreveal-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wowreveal-com/well-known/wowreveal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wowreveal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wowreveal-com/hosts/wowreveal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wowreveal-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wowreveal-com/authentication/wowreveal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wowreveal-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wowreveal-com/security/wowreveal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wowreveal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wowreveal-com/security/wowreveal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wowreveal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wowreveal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wowreveal.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://wowreveal.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://wowreveal.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wowreveal.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wowreveal.com/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://wowreveal.com/signup
created: '2026-11-28'
description: WowReveal provides an AI-powered platform that creates short-form video reels and stories for social media platforms such as Facebook, Instagram, TikTok, YouTube Shorts, and Threads. Users can upload or link videos, and the service automatically writes scripts, generates voiceovers in 27 languages, adds captions, music, and branding, delivering ready‑to‑post 9:16 videos. The platform offers credit‑based pricing plans, a free starter tier, and tools for creators, marketers, and agencies to produce engaging short‑form content quickly and at scale.
image: https://wowreveal.com/og/site-en.3c26f467.jpg
json_schemas:
- name: ClipPlan
  property_count: 7
  slug: wowreveal-com-clip-plan
- name: Generation
  property_count: 10
  slug: wowreveal-com-generation
- name: Project
  property_count: 20
  slug: wowreveal-com-project
- name: Upload
  property_count: 8
  slug: wowreveal-com-upload
- name: WebhookDelivery
  property_count: 11
  slug: wowreveal-com-webhook-delivery
- name: Webhook
  property_count: 7
  slug: wowreveal-com-webhook
jsonld:
- class_count: 8
  name: Wowreveal Com Context
  property_count: 43
  slug: wowreveal-com-context
layout: provider
modified: '2026-11-28'
name: WowReveal
nav: Providers
network: true
overview: 'WowReveal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, AI Clipper API, AI Studio API, and 5 more. Tagged areas include Video Editing, AI Voiceover, and Reels.


  The WowReveal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WowReveal''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: WowReveal Plans Pricing
  plan_count: 9
  slug: wowreveal-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: WowReveal API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: wowreveal-com-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.15
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.2
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WowReveal Authentication
  slug: wowreveal-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WowReveal Domain Security
  slug: wowreveal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WowReveal Vulnerability Disclosure
  slug: wowreveal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: wowreveal-com-main-skill
  slug: wowreveal-com-main-skill
  url: https://artifacts.apis.io/wowreveal-com/skills/wowreveal-com-main-skill.md
slug: wowreveal-com
tags:
- Video Editing
- AI Voiceover
- Reels
website: https://wowreveal.com/
---
