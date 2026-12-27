---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Immopix AI services
  name: Immopix API
  slug: immopix-api
- description: 'Immopix API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Immopix API
  slug: immopix-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/immopix-ai/capabilities/immopix-ai-capability-edges.yml
  title: Immopix Business Capability Map
  type: CapabilityMap
  url: capabilities/immopix-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/immopix-ai/rate-limits/immopix-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/immopix-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/immopix-ai/plans/immopix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/immopix-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/immopix-ai/rules/immopix-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/immopix-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/immopix-ai/json-ld/immopix-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/immopix-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/immopix-ai/vocabulary/immopix-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/immopix-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/immopix-ai/data-model/immopix-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/immopix-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/immopix-ai/conformance/immopix-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immopix-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/immopix-ai/llms/immopix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immopix-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/immopix-ai/well-known/immopix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immopix-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/immopix-ai/hosts/immopix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immopix-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/immopix-ai/vendors/immopix-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immopix-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immopix.ai/en/terms/
- group: auth
  title: ''
  type: Security
  url: https://immopix.ai/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immopix.ai/en/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://immopix.ai/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://immopix.ai/login/
- group: docs
  title: ''
  type: Documentation
  url: https://immopix.ai/docs/api/
- group: company
  title: ''
  type: Blog
  url: https://immopix.ai/blog/
- group: auth
  href: https://artifacts.apis.io/immopix-ai/security/immopix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immopix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immopix.ai/
coverage:
  checked: '2026-11-12'
  detail: API documentation page is HTML with JavaScript and provides no machine‑readable contract.
  evidence:
  - status: 200
    url: https://immopix.ai/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: 'immopix-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://immopix.ai/static/images/og/immopix-og-de-v3.jpg
json_schemas:
- name: GetApiV1JobsJobidResponse
  property_count: 12
  slug: immopix-ai-get-api-v1-jobs-jobid-response
- name: GetApiV1PhotosIdResponse
  property_count: 10
  slug: immopix-ai-get-api-v1-photos-id-response
- name: GetApiV1PropertiesIdResponse
  property_count: 5
  slug: immopix-ai-get-api-v1-properties-id-response
- name: GetApiV1PropertiesResponse
  property_count: 3
  slug: immopix-ai-get-api-v1-properties-response
- name: PostApiV1JobsJobidDiscardResponse
  property_count: 5
  slug: immopix-ai-post-api-v1-jobs-jobid-discard-response
- name: PostApiV1PropertiesResponse
  property_count: 4
  slug: immopix-ai-post-api-v1-properties-response
jsonld:
- class_count: 15
  name: Immopix Ai Context
  property_count: 34
  slug: immopix-ai-context
layout: provider
modified: '2026-11-12'
name: Immopix
nav: Providers
network: true
overview: 'Immopix is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Immopix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Immopix''s developer surface includes pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Immopix Plans Pricing
  plan_count: 4
  slug: immopix-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Immopix Rate Limits
  slug: immopix-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Immopix API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: immopix-ai-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 33.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 35.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immopix-ai/immopix-ai-2026-12-08T220149.png
security:
- kind: domain-security
  name: Immopix Domain Security
  slug: immopix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: immopix-ai
tags:
- Company
website: https://immopix.ai/
---
