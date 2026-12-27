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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.apiko.app
  baseurl_source: declared
  description: 'APIKO API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: APIKO API
  slug: apiko-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/apiko/capabilities/apiko-capability-edges.yml
  title: APIKO Business Capability Map
  type: CapabilityMap
  url: capabilities/apiko-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/apiko/rules/apiko-rules.yml
  title: ''
  type: Spectral
  url: rules/apiko-rules.yml
- group: design
  href: https://artifacts.apis.io/apiko/json-ld/apiko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiko-context.jsonld
- group: design
  href: https://artifacts.apis.io/apiko/vocabulary/apiko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apiko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apiko/data-model/apiko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apiko-data-model.yml
- group: auth
  href: https://artifacts.apis.io/apiko/authentication/apiko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiko-authentication.yml
- group: design
  href: https://artifacts.apis.io/apiko/lifecycle/apiko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apiko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apiko/errors/apiko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiko/conformance/apiko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiko-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiko/llms/apiko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiko-llms.txt
- group: other
  href: https://artifacts.apis.io/apiko/hosts/apiko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiko-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiko/vendors/apiko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiko-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apiko.app/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://apiko.app/status
- group: start
  title: ''
  type: SignUp
  url: https://apiko.app/sign-up?callbackUrl=%2Fdashboard%2Fapikeys
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apiko.app/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://apiko.app/docs/integration-guide/agent-skills/changelog
- group: auth
  href: https://artifacts.apis.io/apiko/security/apiko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiko.app
- group: docs
  title: ''
  type: Documentation
  url: https://apiko.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://apiko.app/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://apiko.app/#pricing
- group: company
  title: ''
  type: Blog
  url: https://apiko.app/blog
- group: other
  href: https://artifacts.apis.io/apiko/privacy/apiko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiko-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apiko.app/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-02'
  detail: Provider publishes documentation but no public OpenAPI spec; contract generated from docs.
  evidence:
  - status: 200
    url: https://apiko.app/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: APIKO provides a unified AI API platform that offers text, image, video, and audio generation models through a single key and balanced billing. Users can compare model prices and availability, access a catalog of models, and only pay for successful requests. The service includes endpoints for chat completions, image generation, video generation, and audio processing, with detailed documentation, quickstart guides, pricing information, and a public blog covering updates and best practices.
image: https://apiko.app/logo.svg
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: apiko-post-v1-chat-completions-request
- name: PostV1ImagesGenerationsRequest
  property_count: 4
  slug: apiko-post-v1-images-generations-request
- name: PostV1VideosRequest
  property_count: 6
  slug: apiko-post-v1-videos-request
- name: PostV1VideosResponse
  property_count: 6
  slug: apiko-post-v1-videos-response
jsonld:
- class_count: 4
  name: Apiko Context
  property_count: 14
  slug: apiko-context
layout: provider
modified: '2026-11-02'
name: APIKO
nav: Providers
network: true
overview: 'APIKO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Text Generation, Image Generation, and Video Generation.


  The APIKO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APIKO''s developer surface includes authentication, signup flow, changelog, documentation, getting-started guide, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: APIKO Plans Pricing
  plan_count: 0
  slug: apiko-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: APIKO Rate Limits
  slug: apiko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: APIKO API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: apiko-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.85
  coverage:
    artifact_dirs: 33
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 37.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apiko/apiko-2026-12-08T192430.png
security:
- kind: authentication
  name: APIKO Authentication
  slug: apiko-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: APIKO Domain Security
  slug: apiko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: apiko-agents
  slug: apiko-agents-SKILL
  url: https://artifacts.apis.io/apiko/skills/apiko-agents-SKILL.md
- name: apiko-api
  slug: apiko-api-SKILL
  url: https://artifacts.apis.io/apiko/skills/apiko-api-SKILL.md
slug: apiko
tags:
- Artificial Intelligence
- Machine Learning
- Text Generation
- Image Generation
- Video Generation
- Audio Generation
website: https://apiko.app
---
