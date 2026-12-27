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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Proxylang provides AI‑powered website translation API documented at the developer docs.
  name: Proxylang API
  slug: proxylang-api
- baseURL: https://proxylang.dev
  baseurl_source: declared
  description: 'Proxylang API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Proxylang API
  slug: proxylang-dev-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/proxylang-dev/capabilities/proxylang-dev-capability-edges.yml
  title: Proxylang Business Capability Map
  type: CapabilityMap
  url: capabilities/proxylang-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/proxylang-dev/plans/proxylang-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxylang-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxylang-dev/rules/proxylang-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/proxylang-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/proxylang-dev/json-ld/proxylang-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxylang-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxylang-dev/vocabulary/proxylang-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxylang-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/proxylang-dev/data-model/proxylang-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxylang-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/proxylang-dev/conformance/proxylang-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxylang-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxylang-dev/llms/proxylang-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxylang-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/proxylang-dev/well-known/proxylang-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxylang-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxylang-dev/hosts/proxylang-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxylang-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxylang-dev/vendors/proxylang-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proxylang-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://proxylang.dev/login
- group: company
  title: ''
  type: Blog
  url: https://blog.proxylang.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://proxylang.dev/guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Proxylang
- group: auth
  href: https://artifacts.apis.io/proxylang-dev/security/proxylang-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxylang-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxylang.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://proxylang.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://proxylang.dev/pricing
- group: company
  title: ''
  type: About
  url: https://proxylang.dev/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxylang.dev/docs/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxylang.dev/docs/terms
coverage:
  checked: '2026-11-22'
  detail: Documentation site renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.proxylang.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Proxylang provides AI-powered website translation, enabling sites to be instantly available in over 77 languages without code changes. Their mission is to make every website accessible in a visitor’s native language, offering seamless, context‑aware translations that preserve brand voice and SEO. The platform combines machine translation with custom models, targeting global growth for businesses of all sizes.
image: https://proxylang.dev/social/proxylang-card-v2.jpg
json_schemas:
- name: GetImagesImageidResponse
  property_count: 2
  slug: proxylang-dev-get-images-imageid-response
- name: PostApiV1ImagesQuoteRequest
  property_count: 2
  slug: proxylang-dev-post-api-v1-images-quote-request
- name: PostImagesQuoteRequest
  property_count: 4
  slug: proxylang-dev-post-images-quote-request
- name: PostImagesQuoteResponse
  property_count: 8
  slug: proxylang-dev-post-images-quote-response
- name: PostImagesTranslateRequest
  property_count: 6
  slug: proxylang-dev-post-images-translate-request
- name: PostImagesTranslateResponse
  property_count: 7
  slug: proxylang-dev-post-images-translate-response
jsonld:
- class_count: 6
  name: Proxylang Dev Context
  property_count: 15
  slug: proxylang-dev-context
layout: provider
modified: '2026-11-22'
name: Proxylang
nav: Providers
network: true
overview: 'Proxylang is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Translation, Artificial Intelligence, Localization, Software-as-a-Service, and Multilingual.


  The Proxylang catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proxylang''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 18 more developer resources.'
plans:
- name: Proxylang Plans Pricing
  plan_count: 5
  slug: proxylang-dev-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Proxylang API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: proxylang-dev-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 33.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proxylang Domain Security
  slug: proxylang-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proxylang-dev
tags:
- Translation
- Artificial Intelligence
- Localization
- Software-as-a-Service
- Multilingual
website: https://proxylang.dev/
---
