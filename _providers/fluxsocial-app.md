---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for FluxSocial platform providing AI‑generated promo videos, captions and social‑media post ideas.
  name: FluxSocial API
  slug: fluxsocial-api
- description: 'FluxSocial API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FluxSocial API
  slug: fluxsocial-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/fluxsocial-app/capabilities/fluxsocial-app-capability-edges.yml
  title: FluxSocial Business Capability Map
  type: CapabilityMap
  url: capabilities/fluxsocial-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/fluxsocial-app/plans/fluxsocial-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxsocial-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluxsocial-app/rules/fluxsocial-app-rules.yml
  title: ''
  type: Spectral
  url: rules/fluxsocial-app-rules.yml
- group: design
  href: https://artifacts.apis.io/fluxsocial-app/json-ld/fluxsocial-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluxsocial-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluxsocial-app/vocabulary/fluxsocial-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluxsocial-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fluxsocial-app/data-model/fluxsocial-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluxsocial-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/fluxsocial-app/conformance/fluxsocial-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluxsocial-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluxsocial-app/well-known/fluxsocial-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxsocial-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxsocial-app/hosts/fluxsocial-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluxsocial-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fluxsocial.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fluxsocial.app/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.fluxsocial.app/guides
- group: auth
  href: https://artifacts.apis.io/fluxsocial-app/security/fluxsocial-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxsocial-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fluxsocial.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fluxsocial.app/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fluxsocial.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.fluxsocial.app/sign-up
coverage:
  checked: '2026-11-08'
  detail: Developer portal pages are rendered client‑side JavaScript, providing no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.fluxsocial.app/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FluxSocial provides AI‑generated promo videos, captions and social‑media post ideas from a single text prompt or website URL. Users can create short reels for TikTok, Instagram Reels or YouTube Shorts, edit the output via chat, and get brand‑voice‑consistent captions. The platform also suggests next‑post ideas and automates visual creation, targeting small businesses and creators looking to boost engagement.
image: https://www.fluxsocial.app/opengraph-image?d1e48450e9a40bcc
json_schemas:
- name: GetApiV1AccountsResponse
  property_count: 5
  slug: fluxsocial-app-get-api-v1-accounts-response
- name: PostApiV1ContentRequest
  property_count: 6
  slug: fluxsocial-app-post-api-v1-content-request
- name: PostApiV1ContentSug001ScheduleRequest
  property_count: 2
  slug: fluxsocial-app-post-api-v1-content-sug001-schedule-request
- name: PostApiV1ContentUploadMediaRequest
  property_count: 7
  slug: fluxsocial-app-post-api-v1-content-upload-media-request
- name: PostApiV1CreditsBalanceResponse
  property_count: 4
  slug: fluxsocial-app-post-api-v1-credits-balance-response
- name: PostApiV1VideoRequest
  property_count: 4
  slug: fluxsocial-app-post-api-v1-video-request
jsonld:
- class_count: 19
  name: Fluxsocial App Context
  property_count: 40
  slug: fluxsocial-app-context
layout: provider
modified: '2026-11-08'
name: FluxSocial
nav: Providers
network: true
overview: 'FluxSocial is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Video Generation, Marketing, and Automation.


  The FluxSocial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FluxSocial''s developer surface includes documentation, pricing, signup flow, and 14 more developer resources.'
plans:
- name: FluxSocial Plans Pricing
  plan_count: 4
  slug: fluxsocial-app-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: FluxSocial API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: fluxsocial-app-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.34
  coverage:
    artifact_dirs: 17
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 31.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluxsocial-app/fluxsocial-app-2026-12-08T210154.png
security:
- kind: domain-security
  name: FluxSocial Domain Security
  slug: fluxsocial-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fluxsocial-app
tags:
- Artificial Intelligence
- Social Media
- Video Generation
- Marketing
- Automation
website: https://www.fluxsocial.app/
---
