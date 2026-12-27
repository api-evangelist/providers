---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real prices for PC games, including checkout fees, and the cheapest way to play.
  name: Fairly API
  slug: fairly-api
- baseURL: https://api.fairly.gg/
  baseurl_source: declared
  description: 'Real prices for PC games, including checkout fees, and the cheapest way to play. Data is licensed CC BY 4.0, attribution: "Fairly"; game cover images are not covered by that license. Versioning and de'
  name: Fairly API API
  slug: fairly-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/fairly-gg/rules/fairly-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/fairly-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/fairly-gg/json-ld/fairly-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fairly-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/fairly-gg/vocabulary/fairly-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fairly-gg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fairly-gg/data-model/fairly-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fairly-gg-data-model.yml
- group: design
  href: https://artifacts.apis.io/fairly-gg/errors/fairly-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fairly-gg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fairly-gg/conformance/fairly-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairly-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fairly-gg/llms/fairly-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairly-gg-llms.txt
- group: agent
  href: https://artifacts.apis.io/fairly-gg/well-known/fairly-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairly-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairly-gg/hosts/fairly-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairly-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairly-gg/vendors/fairly-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairly-gg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fairly-gg/security/fairly-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairly-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairly.gg/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fairly.gg/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api.fairly.gg/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.fairly.gg/docs/interactive
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fairly.gg/privacy
- group: company
  title: ''
  type: About
  url: https://fairly.gg/about
created: '2026-11-07'
description: Fairly (https://fairly.gg) compares PC game prices across authorized stores and game subscriptions. It shows the real checkout price, the cheapest way to play, all-time lows and what is leaving Game Pass. Prices are shown per region and currency (US/USD, EU/EUR, UK/GBP, TR/TRY). Some store links are affiliate links; the price does not change and ranking never depends on them.
image: https://fairly.gg/opengraph-image?d79f5c868234ad53
json_schemas:
- name: ApiResponseOfDiscoverPageModel
  property_count: 8
  slug: fairly-gg-api-response-of-discover-page-model
- name: ApiResponseOfIReadOnlyListOfDiscoverTierModel
  property_count: 8
  slug: fairly-gg-api-response-of-iread-only-list-of-discover-tier-model
- name: ApiResponseOfIReadOnlyListOfGameSummary
  property_count: 8
  slug: fairly-gg-api-response-of-iread-only-list-of-game-summary
- name: ApiResponseOfIReadOnlyListOfHistoryPoint
  property_count: 8
  slug: fairly-gg-api-response-of-iread-only-list-of-history-point
- name: ApiResponseOfIReadOnlyListOfSourceStatus
  property_count: 8
  slug: fairly-gg-api-response-of-iread-only-list-of-source-status
- name: ApiResponseOfIReadOnlyListOfSubscriptionSummaryModel
  property_count: 8
  slug: fairly-gg-api-response-of-iread-only-list-of-subscription-summary-model
jsonld:
- class_count: 68
  name: Fairly Gg Context
  property_count: 155
  slug: fairly-gg-context
layout: provider
modified: '2026-11-07'
name: Fairly
nav: Providers
network: true
overview: 'Fairly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Gaming, Price Comparison, Open Data, and Fair Pricing.


  The Fairly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fairly''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Fairly API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 3
  slug: fairly-gg-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: domain-security
  name: Fairly Domain Security
  slug: fairly-gg-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fairly-gg
tags:
- Gaming
- Price Comparison
- Open Data
- Fair Pricing
website: https://fairly.gg/
---
