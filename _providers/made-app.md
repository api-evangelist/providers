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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Made Agentic Access
  operation_count: 29
  slug: made-app-agentic-access
  summary_line: 29 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: Balance, ledger and keys.
  name: Made Account API
  slug: made-app-account-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: Ad versions of one video.
  name: Made Batches API
  slug: made-app-batches-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: Reframe, expand and timeline renders.
  name: Made Editing API
  slug: made-app-editing-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: Run any model directly.
  name: Made Generations API
  slug: made-app-generations-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: Uploads for tools and reference media.
  name: Made Media API
  slug: made-app-media-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: The Meta API from Made — 1 operation(s) for meta.
  name: Made Meta API
  slug: made-app-meta-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: The catalog and its prices.
  name: Made Models API
  slug: made-app-models-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: Drop-in OpenAI Images endpoint.
  name: Made Open AI Compatible API
  slug: made-app-openai-compatible-api
- baseURL: https://www.made.app/api
  baseurl_source: declared
  description: 'Ready-made jobs: upload media, quote, run, poll.'
  name: Made Tools API
  slug: made-app-tools-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/made-app/capabilities/made-app-capability-edges.yml
  title: Made Business Capability Map
  type: CapabilityMap
  url: capabilities/made-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/made-app/agentic-access/made-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/made-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/made-app/plans/made-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/made-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/made-app/rules/made-app-rules.yml
  title: ''
  type: Spectral
  url: rules/made-app-rules.yml
- group: design
  href: https://artifacts.apis.io/made-app/json-ld/made-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/made-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/made-app/vocabulary/made-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/made-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/made-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/made-app/data-model/made-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/made-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/made-app/conventions/made-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/made-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/made-app/conventions/made-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/made-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/made-app/authentication/made-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/made-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/made-app/errors/made-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/made-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/made-app/conformance/made-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/made-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/made-app/llms/made-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/made-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/made-app/well-known/made-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/made-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/made-app/hosts/made-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/made-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/made-app/vendors/made-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/made-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.made.app/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.made.app/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.made.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.made.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.made.app/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.made.app/developers
- group: auth
  href: https://artifacts.apis.io/made-app/security/made-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/made-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://made.app/
created: '2026-11-17'
description: Made is an AI-powered video and image generation platform offering tools such as AI Image Generator, Face Swap, Outfit Swap, AI Influencer, and more. It provides a suite of creative AI models for image creation, editing, upscaling, and video generation, targeting creators and developers looking to integrate advanced visual AI capabilities.
image: https://www.made.app/images/social/made-rich-link.jpg
json_schemas:
- name: Cost
  property_count: 7
  slug: made-app-cost
- name: GenerationBatchRequest
  property_count: 4
  slug: made-app-generation-batch-request
- name: GenerationRequest
  property_count: 19
  slug: made-app-generation-request
- name: Job
  property_count: 12
  slug: made-app-job
- name: Model
  property_count: 5
  slug: made-app-model
- name: Tool
  property_count: 11
  slug: made-app-tool
jsonld:
- class_count: 16
  name: Made App Context
  property_count: 76
  slug: made-app-context
layout: provider
modified: '2026-11-17'
name: Made
nav: Providers
network: true
overview: 'Made publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Batches API, Editing API, and 6 more. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Creative Tools, and Platform.


  The Made catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Made''s developer surface includes authentication, sandbox, pricing, documentation, API reference, and 20 more developer resources.'
plans:
- name: Made Plans Pricing
  plan_count: 5
  slug: made-app-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Made API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 4
  slug: made-app-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.93
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/made-app/made-app-2026-12-08T225724.png
security:
- kind: authentication
  name: Made Authentication
  slug: made-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Made Domain Security
  slug: made-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: made-app-create-and-retrieve-generation
  slug: made-app-create-and-retrieve-generation
  url: https://artifacts.apis.io/made-app/skills/made-app-create-and-retrieve-generation.md
- name: made-app-manage-api-keys
  slug: made-app-manage-api-keys
  url: https://artifacts.apis.io/made-app/skills/made-app-manage-api-keys.md
slug: made-app
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Creative Tools
- Platform
website: https://made.app/
---
