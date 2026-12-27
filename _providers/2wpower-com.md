---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: derived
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: iGaming B2B directory API providing reference data on software providers, games and market profiles.
  name: 2WinPower API
  slug: 2winpower-api
- baseURL: https://api.2wpower.com
  baseurl_source: declared
  description: Published by [2WinPower](https://2wpower.com/en). Provides structured reference data on software providers, game metadata and selected country markets, together with wagering-requirement calculations.
  name: 2WinPower iGaming B2B Directory API API
  slug: 2winpower-igaming-b2b-directory-api-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/2wpower-com/plans/2wpower-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2wpower-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/2wpower-com/rules/2wpower-com-rules.yml
  title: ''
  type: Spectral
  url: rules/2wpower-com-rules.yml
- group: design
  href: https://artifacts.apis.io/2wpower-com/json-ld/2wpower-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/2wpower-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/2wpower-com/vocabulary/2wpower-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/2wpower-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/2wpower-com/data-model/2wpower-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/2wpower-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/2wpower-com/errors/2wpower-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/2wpower-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/2wpower-com/conformance/2wpower-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/2wpower-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/2wpower-com/llms/2wpower-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/2wpower-com-llms.txt
- group: other
  href: https://artifacts.apis.io/2wpower-com/hosts/2wpower-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/2wpower-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/2wpower-com/vendors/2wpower-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/2wpower-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://2wpower.com/en/turnkey-online-casino/pricing-business-models
- group: other
  title: ''
  type: Leadership
  url: https://2wpower.com/team/nell-gardner
- group: auth
  href: https://artifacts.apis.io/2wpower-com/security/2wpower-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2wpower-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://2wpower.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.2wpower.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.2wpower.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://2wpower.com/en/terms
created: '2026-11-16'
description: 2WinPower provides a B2B iGaming directory API offering structured reference data on casino software providers, game metadata, and market profiles. The service includes endpoints for searching providers, retrieving catalog entries, and accessing detailed game information, supporting integration and research for iGaming operators and developers.
image: https://2wpower.com/public/images/2wp-sharing-pic.jpg
json_schemas:
- name: CatalogResponse
  property_count: 10
  slug: 2wpower-com-catalog-response
- name: GameSearchResponse
  property_count: 3
  slug: 2wpower-com-game-search-response
- name: GeoResponse
  property_count: 11
  slug: 2wpower-com-geo-response
- name: ProviderListResponse
  property_count: 2
  slug: 2wpower-com-provider-list-response
- name: WageringCalculationResponse
  property_count: 6
  slug: 2wpower-com-wagering-calculation-response
- name: WageringRequest
  property_count: 5
  slug: 2wpower-com-wagering-request
jsonld:
- class_count: 19
  name: 2Wpower Com Context
  property_count: 89
  slug: 2wpower-com-context
layout: provider
modified: '2026-11-16'
name: 2WinPower
nav: Providers
network: true
overview: '2WinPower publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including iGaming B2B Directory API API, and 1 more. Tagged areas include Company, iGaming, B2B, and Directory.


  The 2WinPower catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  2WinPower''s developer surface includes pricing, documentation, API reference, and 14 more developer resources.'
plans:
- name: 2WinPower Plans Pricing
  plan_count: 2
  slug: 2wpower-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: 2WinPower API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: 2wpower-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.36
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 8.1
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/2wpower-com/2wpower-com-2026-12-08T090456.png
security:
- kind: domain-security
  name: 2WinPower Domain Security
  slug: 2wpower-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: 2wpower-com
tags:
- Company
- iGaming
- B2B
- Directory
website: https://2wpower.com
---
