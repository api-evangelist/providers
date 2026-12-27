---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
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
    operation_distinctiveness: na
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://tonn.roexaudio.com
  baseurl_source: declared
  description: 'RoEx Tonn API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: RoEx Tonn API
  slug: roexaudio-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/roexaudio/plans/roexaudio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roexaudio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roexaudio/rules/roexaudio-rules.yml
  title: ''
  type: Spectral
  url: rules/roexaudio-rules.yml
- group: design
  href: https://artifacts.apis.io/roexaudio/json-ld/roexaudio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roexaudio-context.jsonld
- group: design
  href: https://artifacts.apis.io/roexaudio/vocabulary/roexaudio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roexaudio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roexaudio/data-model/roexaudio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roexaudio-data-model.yml
- group: design
  href: https://artifacts.apis.io/roexaudio/conformance/roexaudio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roexaudio-conformance.yml
- group: other
  href: https://artifacts.apis.io/roexaudio/hosts/roexaudio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roexaudio-hosts.yml
- group: other
  href: https://artifacts.apis.io/roexaudio/vendors/roexaudio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roexaudio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tonn-portal.roexaudio.com/tos
- group: build
  title: ''
  type: SDKs
  url: https://tonn-portal.roexaudio.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tonn-portal.roexaudio.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tonn-portal.roexaudio.com/pricing
- group: start
  title: ''
  type: Login
  url: https://tonn-portal.roexaudio.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.roexaudio.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://tonn-portal.roexaudio.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://tonn-portal.roexaudio.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/roexaudio/security/roexaudio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roexaudio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tonn-portal.roexaudio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tonn-portal.roexaudio.com/docs/
coverage:
  checked: '2026-11-10'
  detail: No public API specification or documentation was found at the advertised /openapi.json or /docs endpoints.
  evidence:
  - status: 308
    url: https://roexaudio.com/openapi.json
  - status: 404
    url: https://www.roexaudio.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: RoEx Tonn provides an API that enables developers to add AI‑powered audio mixing, mastering, enhancement, and post‑production services to their products. The service processes multitrack mixes (2‑32 tracks), full‑track mastering, stem separation, and audio cleanup for music, film, TV, streaming, advertising, and podcast platforms. Access is based on prepaid credit packages, with free previews while credits remain, and pricing starts at $1.76 per full master in the Large pack rate.
image: https://tonn-portal.roexaudio.com/static/images/api.png
json_schemas:
- name: PostMixenhanceRequest
  property_count: 13
  slug: roexaudio-post-mixenhance-request
- name: PostMixenhancepreviewRequest
  property_count: 13
  slug: roexaudio-post-mixenhancepreview-request
- name: PostMixpreviewRequest
  property_count: 11
  slug: roexaudio-post-mixpreview-request
- name: PostRetrieverecombineResponse
  property_count: 13
  slug: roexaudio-post-retrieverecombine-response
- name: PostRetrieverecombinepreviewResponse
  property_count: 4
  slug: roexaudio-post-retrieverecombinepreview-response
- name: PostRetrievestemsResponse
  property_count: 9
  slug: roexaudio-post-retrievestems-response
jsonld:
- class_count: 40
  name: Roexaudio Context
  property_count: 64
  slug: roexaudio-context
layout: provider
modified: '2026-11-10'
name: RoEx Tonn
nav: Providers
network: true
overview: 'RoEx Tonn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio Mixing, Mastering, Post‑Production, Cloud Audio Processing, and Credits‑Based Pricing.


  The RoEx Tonn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RoEx Tonn''s developer surface includes pricing, getting-started guide, API reference, documentation, and 15 more developer resources.'
plans:
- name: RoEx Tonn Plans Pricing
  plan_count: 3
  slug: roexaudio-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: RoEx Tonn API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 5
  slug: roexaudio-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RoEx Tonn Domain Security
  slug: roexaudio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: roexaudio
tags:
- Audio Mixing
- Mastering
- Post‑Production
- Cloud Audio Processing
- Credits‑Based Pricing
- Multitrack Mixing
website: https://tonn-portal.roexaudio.com/
---
