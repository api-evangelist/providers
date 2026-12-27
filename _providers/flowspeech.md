---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: FlowSpeech Agentic Access
  operation_count: 6
  slug: flowspeech-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://flowspeech.io
  baseurl_source: declared
  description: The Quota API from FlowSpeech — 1 operation(s) for quota.
  name: FlowSpeech Quota API
  slug: flowspeech-quota-api
- baseURL: https://flowspeech.io
  baseurl_source: declared
  description: The Tts API from FlowSpeech — 3 operation(s) for tts.
  name: FlowSpeech Tts API
  slug: flowspeech-tts-api
- baseURL: https://flowspeech.io
  baseurl_source: declared
  description: The Voices API from FlowSpeech — 1 operation(s) for voices.
  name: FlowSpeech Voices API
  slug: flowspeech-voices-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/flowspeech/capabilities/flowspeech-capability-edges.yml
  title: FlowSpeech Business Capability Map
  type: CapabilityMap
  url: capabilities/flowspeech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flowspeech/agentic-access/flowspeech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowspeech-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flowspeech/plans/flowspeech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowspeech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/rules/flowspeech-rules.yml
  title: ''
  type: Spectral
  url: rules/flowspeech-rules.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/json-ld/flowspeech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowspeech-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowspeech/vocabulary/flowspeech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowspeech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flowspeech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/data-model/flowspeech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowspeech-data-model.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/conventions/flowspeech-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flowspeech-conventions.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/conventions/flowspeech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowspeech-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flowspeech/authentication/flowspeech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowspeech-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/errors/flowspeech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowspeech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowspeech/conformance/flowspeech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowspeech-conformance.yml
- group: other
  href: https://artifacts.apis.io/flowspeech/hosts/flowspeech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowspeech-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowspeech/vendors/flowspeech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowspeech-vendors.yml
- group: build
  href: https://artifacts.apis.io/flowspeech/packages/flowspeech-packages.yml
  title: ''
  type: SDKs
  url: packages/flowspeech-packages.yml
- group: build
  href: https://artifacts.apis.io/flowspeech/packages/flowspeech-packages.yml
  title: ''
  type: Packages
  url: packages/flowspeech-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowspeech.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowspeech.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://flowspeech.io/pricing
- group: auth
  href: https://artifacts.apis.io/flowspeech/security/flowspeech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowspeech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowspeech.io/
- group: docs
  title: ''
  type: Documentation
  url: https://flowspeech.io/docs/public-api
created: '2026-11-08'
description: FlowSpeech provides a context‑aware text‑to‑speech service that converts text into human‑like audio with emotion, pause control, and over 30 AI voices. The API supports asynchronous job creation and retrieval of generated audio files, secured via Bearer API‑key authentication.
image: https://flowspeech.io/logo.png
json_schemas:
- name: CreateJob
  property_count: 2
  slug: flowspeech-create-job
- name: Job
  property_count: 13
  slug: flowspeech-job
- name: Quota
  property_count: 5
  slug: flowspeech-quota
jsonld:
- class_count: 5
  name: Flowspeech Context
  property_count: 23
  slug: flowspeech-context
layout: provider
modified: '2026-11-08'
name: FlowSpeech
nav: Providers
network: true
overview: 'FlowSpeech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Quota API, Tts API, and Voices API. Tagged areas include Company, Text-to-Speech, Artificial Intelligence, Voice, and Asynchronous.


  The FlowSpeech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlowSpeech''s developer surface includes authentication, pricing, documentation, and 20 more developer resources.'
plans:
- name: FlowSpeech Plans Pricing
  plan_count: 4
  slug: flowspeech-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: FlowSpeech API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: flowspeech-rules
score:
  band: developing
  composite: 43.1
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
    base: 43.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.11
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
    contract_governance: 35.6
    contract_quality: 66.8
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/flowspeech/flowspeech-2026-12-08T210105.png
security:
- kind: authentication
  name: FlowSpeech Authentication
  slug: flowspeech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FlowSpeech Domain Security
  slug: flowspeech-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: flowspeech-create-and-retrieve-speech-job
  slug: flowspeech-create-and-retrieve-speech-job
  url: https://artifacts.apis.io/flowspeech/skills/flowspeech-create-and-retrieve-speech-job.md
slug: flowspeech
tags:
- Company
- Text-to-Speech
- Artificial Intelligence
- Voice
- Asynchronous
website: https://flowspeech.io/
---
