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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides Japanese and English anime‑style text‑to‑speech services with streaming and customizable voice designs.
  name: Aniwaffle Text-to-Speech API
  slug: aniwaffle-text-to-speech-api
- baseURL: https://aniwaffle.com
  baseurl_source: declared
  description: Aniwaffle API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Aniwaffle API
  slug: aniwaffle-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/aniwaffle-com/plans/aniwaffle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aniwaffle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aniwaffle-com/rules/aniwaffle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aniwaffle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aniwaffle-com/json-ld/aniwaffle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aniwaffle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aniwaffle-com/vocabulary/aniwaffle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aniwaffle-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aniwaffle-com/data-model/aniwaffle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aniwaffle-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/aniwaffle-com/cli/aniwaffle-com-cli.yml
  title: ''
  type: CLI
  url: cli/aniwaffle-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/aniwaffle-com/changelog/aniwaffle-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aniwaffle-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/aniwaffle-com/authentication/aniwaffle-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aniwaffle-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/aniwaffle-com/conformance/aniwaffle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aniwaffle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aniwaffle-com/llms/aniwaffle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aniwaffle-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aniwaffle-com/hosts/aniwaffle-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aniwaffle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aniwaffle-com/vendors/aniwaffle-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aniwaffle-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/aniwaffle-com/packages/aniwaffle-com-packages.yml
  title: ''
  type: SDKs
  url: packages/aniwaffle-com-packages.yml
- group: build
  href: https://artifacts.apis.io/aniwaffle-com/packages/aniwaffle-com-packages.yml
  title: ''
  type: Packages
  url: packages/aniwaffle-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aniwaffle.com/terms.html
- group: start
  title: ''
  type: Sandbox
  url: https://aniwaffle.com/app/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aniwaffle.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.aniwaffle.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aniwaffle.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://aniwaffle.com/register
- group: auth
  href: https://artifacts.apis.io/aniwaffle-com/security/aniwaffle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aniwaffle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aniwaffle.com
- group: docs
  title: ''
  type: Documentation
  url: https://aniwaffle.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://aniwaffle.com/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://aniwaffle.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://aniwaffle.com/learn
coverage:
  checked: '2026-12-22'
  detail: Documentation provides endpoint details but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://aniwaffle.com/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Aniwaffle provides Japanese and English anime‑style text‑to‑speech services powered by Narya.ai. It offers expressive AI‑generated voice samples for companions, games, and characters, with streaming capabilities and customizable voice designs. The platform targets developers creating immersive audio experiences in entertainment and interactive media.
image: https://aniwaffle.com/social/aniwaffle-1116.jpg
json_schemas:
- name: PostV1AudioSpeechRequest
  property_count: 1
  slug: aniwaffle-com-post-v1-audio-speech-request
- name: PostV1AudioSpeechResponse
  property_count: 3
  slug: aniwaffle-com-post-v1-audio-speech-response
- name: PostV1VoicesResponse
  property_count: 1
  slug: aniwaffle-com-post-v1-voices-response
jsonld:
- class_count: 3
  name: Aniwaffle Com Context
  property_count: 5
  slug: aniwaffle-com-context
layout: provider
modified: '2026-12-22'
name: Aniwaffle
nav: Providers
network: true
overview: 'Aniwaffle is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Text-to-Speech, Voice Cloning, AI Companion, VTuber, and Real-Time Streaming.


  The Aniwaffle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aniwaffle''s developer surface includes CLI, changelog, authentication, sandbox, signup flow, documentation, API reference, and 19 more developer resources.'
plans:
- name: Aniwaffle Plans Pricing
  plan_count: 5
  slug: aniwaffle-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Aniwaffle API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: aniwaffle-com-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.02
      facet: regulatory
      mean: 17.9
      score: 18.0
      weight: 0.15
    base: 43.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aniwaffle Authentication
  slug: aniwaffle-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aniwaffle Domain Security
  slug: aniwaffle-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aniwaffle-com
tags:
- Text-to-Speech
- Voice Cloning
- AI Companion
- VTuber
- Real-Time Streaming
- Japanese
- Adult Content
website: https://aniwaffle.com
---
