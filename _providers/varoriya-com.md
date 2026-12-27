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
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Varoriya AI Agentic Access
  operation_count: 34
  slug: varoriya-com-agentic-access
  summary_line: 34 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Account info, coin balance & generation history.
  name: Varoriya AI Account API
  slug: varoriya-com-account-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Buy VaroCoins via Thai PromptPay QR (Omise).
  name: Varoriya AI Billing API
  slug: varoriya-com-billing-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Upload input media (reference / edit / frames / pdf)
  name: Varoriya AI Files API
  slug: varoriya-com-files-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Create media
  name: Varoriya AI Generate API
  slug: varoriya-com-generate-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Track a generation
  name: Varoriya AI Jobs API
  slug: varoriya-com-jobs-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Varo Path — short-lived shareable file links. Powers the **Varo Path** desktop app (Windows now, macOS coming soon; download at https://dev.varoriya.com/varopath). AI agents on **any OS** don't need t
  name: Varoriya AI Path API
  slug: varoriya-com-path-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: Coin prices & quotes
  name: Varoriya AI Pricing API
  slug: varoriya-com-pricing-api
- baseURL: https://api.varoriya.com
  baseurl_source: declared
  description: 'Register (certify) digital creations — image, video, or audio — on the Varoriya Registry (Polygon blockchain). These endpoints live on **varoriya.com/wp-json/varoroute/v1** (not api.varoriya.com) but '
  name: Varoriya AI Registry API
  slug: varoriya-com-registry-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/varoriya-com/capabilities/varoriya-com-capability-edges.yml
  title: Varoriya AI Business Capability Map
  type: CapabilityMap
  url: capabilities/varoriya-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/varoriya-com/agentic-access/varoriya-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/varoriya-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/varoriya-com/rules/varoriya-com-rules.yml
  title: ''
  type: Spectral
  url: rules/varoriya-com-rules.yml
- group: design
  href: https://artifacts.apis.io/varoriya-com/json-ld/varoriya-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/varoriya-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/varoriya-com/vocabulary/varoriya-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/varoriya-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/varoriya-com/data-model/varoriya-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/varoriya-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/varoriya-com/errors/varoriya-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/varoriya-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/varoriya-com/conformance/varoriya-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/varoriya-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/varoriya-com/llms/varoriya-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varoriya-com-llms.txt
- group: other
  href: https://artifacts.apis.io/varoriya-com/hosts/varoriya-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/varoriya-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://varoriya.com/en/register/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://varoriya.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://varoriya.com/en/press/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.varoriya.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.varoriya.com/reference/
- group: auth
  href: https://artifacts.apis.io/varoriya-com/authentication/varoriya-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/varoriya-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/varoriya-com/security/varoriya-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varoriya-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varoriya.com/
created: '2026-11-27'
description: Varoriya AI provides a user‑friendly AI‑powered creative service platform that generates images, videos, and audio across a wide range of artistic styles. Accessible via web and browser extensions, the service offers tools such as Flux, Grok, Varo360, and many specialized models for image upscaling, text‑to‑speech, and custom content creation. The platform targets creators, developers, and enterprises seeking generative media solutions, with detailed usage guidelines and API rate limits documented on its site.
json_schemas:
- name: AudioRequest
  property_count: 4
  slug: varoriya-com-audio-request
- name: GenerateRequest
  property_count: 5
  slug: varoriya-com-generate-request
- name: ImageRequest
  property_count: 9
  slug: varoriya-com-image-request
- name: JobStatus
  property_count: 9
  slug: varoriya-com-job-status
- name: ModelPricing
  property_count: 9
  slug: varoriya-com-model-pricing
- name: VideoRequest
  property_count: 8
  slug: varoriya-com-video-request
jsonld:
- class_count: 11
  name: Varoriya Com Context
  property_count: 38
  slug: varoriya-com-context
layout: provider
modified: '2026-11-27'
name: Varoriya AI
nav: Providers
network: true
overview: 'Varoriya AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Billing API, Files API, and 5 more. Tagged areas include Company, Artificial Intelligence, Generative Media, Image Generation, and Video Generation.


  The Varoriya AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Varoriya AI''s developer surface includes signup flow, documentation, API reference, authentication, and 14 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Varoriya AI API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 1
  slug: varoriya-com-rules
score:
  band: thin
  composite: 36.8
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
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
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
  name: Varoriya AI Authentication
  slug: varoriya-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Varoriya AI Domain Security
  slug: varoriya-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: varoriya-com
tags:
- Company
- Artificial Intelligence
- Generative Media
- Image Generation
- Video Generation
- Audio Generation
website: https://varoriya.com/
---
