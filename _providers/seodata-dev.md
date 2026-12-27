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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free SEO data API for AI agents and developers providing keyword search volume, CPC, competition, and usage limits.
  name: Seodata API
  slug: seodata-api
- baseURL: https://api.seodata.dev
  baseurl_source: declared
  description: 'Seodata API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Seodata API
  slug: seodata-dev-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/seodata-dev/plans/seodata-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seodata-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seodata-dev/rules/seodata-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/seodata-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/seodata-dev/json-ld/seodata-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seodata-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/seodata-dev/vocabulary/seodata-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seodata-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seodata-dev/data-model/seodata-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seodata-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/seodata-dev/conformance/seodata-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seodata-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seodata-dev/llms/seodata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seodata-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/seodata-dev/well-known/seodata-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seodata-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/seodata-dev/hosts/seodata-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seodata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/seodata-dev/vendors/seodata-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seodata-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seodata.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://www.seodata.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seodata.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seodata.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.seodata.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://www.seodata.dev/blog
- group: auth
  href: https://artifacts.apis.io/seodata-dev/security/seodata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seodata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seodata.dev/
coverage:
  checked: '2026-11-24'
  detail: Documentation is provided as plain text llms.txt without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.seodata.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Seodata provides keyword search volume, cost‑per‑click, competition and related data for AI agents and developers. It offers a free tier with 50 keyword lookups per day and paid plans for unlimited access, covering over 50 countries. The service aims to give agents real market demand signals to improve content strategy and product decisions.
image: https://www.seodata.dev/og.png
json_schemas:
- name: GetV1AccountResponse
  property_count: 5
  slug: seodata-dev-get-v1-account-response
- name: GetV1KeywordResponse
  property_count: 6
  slug: seodata-dev-get-v1-keyword-response
- name: PostV1RegisterRequest
  property_count: 1
  slug: seodata-dev-post-v1-register-request
- name: PostV1VerifyRequest
  property_count: 2
  slug: seodata-dev-post-v1-verify-request
jsonld:
- class_count: 4
  name: Seodata Dev Context
  property_count: 12
  slug: seodata-dev-context
layout: provider
modified: '2026-11-24'
name: Seodata
nav: Providers
network: true
overview: 'Seodata is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Keyword Data, Artificial Intelligence, and SEO.


  The Seodata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Seodata''s developer surface includes support, pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Seodata Plans Pricing
  plan_count: 2
  slug: seodata-dev-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Seodata API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: seodata-dev-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 27.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seodata Domain Security
  slug: seodata-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seodata-dev
tags:
- Company
- Keyword Data
- Artificial Intelligence
- SEO
website: https://seodata.dev/
---
