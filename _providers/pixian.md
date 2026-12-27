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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.pixian.ai
  baseurl_source: declared
  description: 'Pixian.AI API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Pixian.AI API
  slug: pixian-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/pixian/plans/pixian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixian-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pixian/rules/pixian-rules.yml
  title: ''
  type: Spectral
  url: rules/pixian-rules.yml
- group: design
  href: https://artifacts.apis.io/pixian/json-ld/pixian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixian-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixian/vocabulary/pixian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixian-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixian/data-model/pixian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixian-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixian/conformance/pixian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixian-conformance.yml
- group: other
  href: https://artifacts.apis.io/pixian/hosts/pixian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixian-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixian/vendors/pixian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixian-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixian/packages/pixian-packages.yml
  title: ''
  type: SDKs
  url: packages/pixian-packages.yml
- group: build
  href: https://artifacts.apis.io/pixian/packages/pixian-packages.yml
  title: ''
  type: Packages
  url: packages/pixian-packages.yml
- group: auth
  href: https://artifacts.apis.io/pixian/security/pixian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixian.ai
- group: docs
  title: ''
  type: Documentation
  url: https://pixian.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://pixian.ai/api
- group: commercial
  title: ''
  type: Pricing
  url: https://pixian.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://pixian.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixian.ai/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixian.ai/policies/privacy
- group: other
  title: ''
  type: EULA
  url: https://pixian.ai/policies/eula
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.pixian.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pixian.AI provides an AI-powered image background removal service, offering fully automatic background elimination for e‑commerce product photos, marketing materials, and more. Users can simply upload an image on the website and receive a cleaned version within seconds, streamlining workflows and reducing the need for manual editing. The platform emphasizes speed, convenience, and high‑quality results for businesses and individuals alike.
image: https://pixian.ai/cf/pai/images/example-og-image_75009c3699bf4696de1d452906c49ac7.jpeg
json_schemas:
- name: GetApiV2AccountResponse
  property_count: 4
  slug: pixian-get-api-v2-account-response
- name: PostV10RemovebgRequest
  property_count: 10
  slug: pixian-post-v10-removebg-request
- name: PostV10RemovebgResponse
  property_count: 15
  slug: pixian-post-v10-removebg-response
jsonld:
- class_count: 3
  name: Pixian Context
  property_count: 29
  slug: pixian-context
layout: provider
modified: '2026-11-21'
name: Pixian.AI
nav: Providers
network: true
overview: 'Pixian.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Processing, Background Removal, E-Commerce, and Automation.


  The Pixian.AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixian.AI''s developer surface includes documentation, API reference, pricing, support, and 15 more developer resources.'
plans:
- name: Pixian.AI Plans Pricing
  plan_count: 12
  slug: pixian-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Pixian.AI API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: pixian-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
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
  name: Pixian.AI Domain Security
  slug: pixian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pixian
tags:
- Artificial Intelligence
- Image Processing
- Background Removal
- E-Commerce
- Automation
website: https://pixian.ai
---
