---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.serqo.io
  baseurl_source: declared
  description: 'Serqo API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Serqo API
  slug: serqo-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/serqo/capabilities/serqo-capability-edges.yml
  title: Serqo Business Capability Map
  type: CapabilityMap
  url: capabilities/serqo-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/serqo/plans/serqo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serqo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serqo/rules/serqo-rules.yml
  title: ''
  type: Spectral
  url: rules/serqo-rules.yml
- group: design
  href: https://artifacts.apis.io/serqo/json-ld/serqo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serqo-context.jsonld
- group: design
  href: https://artifacts.apis.io/serqo/vocabulary/serqo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serqo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/serqo/data-model/serqo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serqo-data-model.yml
- group: design
  href: https://artifacts.apis.io/serqo/conventions/serqo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serqo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serqo/authentication/serqo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serqo-authentication.yml
- group: design
  href: https://artifacts.apis.io/serqo/conformance/serqo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serqo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serqo/llms/serqo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serqo-llms.txt
- group: other
  href: https://artifacts.apis.io/serqo/hosts/serqo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serqo-hosts.yml
- group: build
  href: https://artifacts.apis.io/serqo/packages/serqo-packages.yml
  title: ''
  type: SDKs
  url: packages/serqo-packages.yml
- group: build
  href: https://artifacts.apis.io/serqo/packages/serqo-packages.yml
  title: ''
  type: Packages
  url: packages/serqo-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://serqo.io/console/playground
- group: start
  title: ''
  type: Login
  url: https://serqo.io/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/serqo-io
- group: auth
  href: https://artifacts.apis.io/serqo/security/serqo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serqo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serqo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://serqo.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://serqo.io/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://serqo.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serqo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serqo.io/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://serqo.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Serqo provides a fast SERP API delivering real‑time Google and Bing search results through a simple HTTP interface. Developers can query web, images, news, maps and more with flexible pricing, free credits and roll‑over unused credits. The service supports multiple engines, rate limits per plan, and offers a playground for testing. It aims to simplify search integration for apps, tools and data pipelines.
image: https://serqo.io/assets/social-card.png
json_schemas:
- name: PostV1SearchRequest
  property_count: 5
  slug: serqo-post-v1-search-request
- name: PostV1SearchResponse
  property_count: 3
  slug: serqo-post-v1-search-response
jsonld:
- class_count: 2
  name: Serqo Context
  property_count: 5
  slug: serqo-context
layout: provider
modified: '2026-11-24'
name: Serqo
nav: Providers
network: true
overview: 'Serqo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Search, SERP, Google, and Bing.


  The Serqo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Serqo''s developer surface includes authentication, sandbox, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Serqo Plans Pricing
  plan_count: 4
  slug: serqo-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Serqo API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: serqo-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 4.8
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
    score: 20.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Serqo Authentication
  slug: serqo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Serqo Domain Security
  slug: serqo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serqo
tags:
- Search
- SERP
- Google
- Bing
website: https://serqo.io/
---
