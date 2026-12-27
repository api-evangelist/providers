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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 17.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://aideepfake.io
  baseurl_source: declared
  description: Face AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Face AI API
  slug: aideepfake-io-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/aideepfake-io/capabilities/aideepfake-io-capability-edges.yml
  title: Face AI Business Capability Map
  type: CapabilityMap
  url: capabilities/aideepfake-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/aideepfake-io/plans/aideepfake-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aideepfake-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aideepfake-io/rules/aideepfake-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aideepfake-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aideepfake-io/json-ld/aideepfake-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aideepfake-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aideepfake-io/vocabulary/aideepfake-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aideepfake-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aideepfake-io/data-model/aideepfake-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aideepfake-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/aideepfake-io/conformance/aideepfake-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aideepfake-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aideepfake-io/llms/aideepfake-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aideepfake-io-llms.txt
- group: other
  href: https://artifacts.apis.io/aideepfake-io/hosts/aideepfake-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aideepfake-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aideepfake-io/vendors/aideepfake-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aideepfake-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aideepfake.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aideepfake.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aideepfake.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://aideepfake.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://aideepfake.io/blog
- group: auth
  href: https://artifacts.apis.io/aideepfake-io/security/aideepfake-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aideepfake-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aideepfake.io
- group: docs
  title: ''
  type: Documentation
  url: https://aideepfake.io/face-swap-api
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://aideepfake.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Face AI provides an online AI face swap tool that lets users upload a source face and a target photo or video to replace the target's face. The service operates in the browser, deletes uploads after 24 hours, and charges users through one‑time credit packs ranging from 200 to 20,000 credits. It is marketed for entertainment, memes, and creative projects and requires users to have permission for the faces they upload.
image: https://aideepfake.io/og.png
json_schemas:
- name: PostApiV1FaceSwapRequest
  property_count: 7
  slug: aideepfake-io-post-api-v1-face-swap-request
- name: PostApiV1FaceSwapResponse
  property_count: 3
  slug: aideepfake-io-post-api-v1-face-swap-response
- name: PostApiV1UploadsRequest
  property_count: 2
  slug: aideepfake-io-post-api-v1-uploads-request
- name: PutApiV1FaceSwapRequest
  property_count: 3
  slug: aideepfake-io-put-api-v1-face-swap-request
jsonld:
- class_count: 4
  name: Aideepfake Io Context
  property_count: 12
  slug: aideepfake-io-context
layout: provider
modified: '2026-11-26'
name: Face AI
nav: Providers
network: true
overview: 'Face AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Face Swap, Deepfake, AI Tools, Synthetic Media, and Credit Pricing.


  The Face AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Face AI''s developer surface includes pricing, changelog, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Face AI Plans Pricing
  plan_count: 12
  slug: aideepfake-io-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Face AI API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: aideepfake-io-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 17.9
      score: 13.8
      weight: 0.15
    base: 30.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.27
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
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
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aideepfake-io/aideepfake-io-2026-12-08T092118.png
security:
- kind: domain-security
  name: Face AI Domain Security
  slug: aideepfake-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aideepfake-io
tags:
- Face Swap
- Deepfake
- AI Tools
- Synthetic Media
- Credit Pricing
website: https://aideepfake.io
---
