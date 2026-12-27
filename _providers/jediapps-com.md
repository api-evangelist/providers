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
api_count: 2
apis:
- description: Public REST API for managing sorting strategies, collections and on‑demand sorts for Shopify stores.
  name: Jedi Public API
  slug: jedi-public
- description: 'Jedi Apps API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Jedi Apps API
  slug: jediapps-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/jediapps-com/plans/jediapps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jediapps-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jediapps-com/rules/jediapps-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jediapps-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jediapps-com/json-ld/jediapps-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jediapps-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jediapps-com/vocabulary/jediapps-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jediapps-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jediapps-com/data-model/jediapps-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jediapps-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/jediapps-com/conformance/jediapps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jediapps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jediapps-com/llms/jediapps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jediapps-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jediapps-com/hosts/jediapps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jediapps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jediapps-com/vendors/jediapps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jediapps-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jediapps.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://jediapps.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://jediapps.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://jediapps.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jediapps
- group: auth
  href: https://artifacts.apis.io/jediapps-com/security/jediapps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jediapps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jediapps.com/
coverage:
  checked: '2026-11-13'
  detail: Documentation provides API details but no OpenAPI/AsyncAPI/GraphQL contract is available.
  evidence:
  - status: 200
    url: https://jediapps.com/docs/public-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jedi Apps builds Shopify apps for collection sorting and merchandising. Its flagship app, Jedi Collection Sort Pro, automatically sorts products in Shopify collections, pushing sold‑out items to the bottom, surfacing best‑sellers, and offering AI‑weighted sorting, A/B testing, and analytics. The platform provides a public REST API and a native MCP server for AI assistants, with tiered pricing from a free plan to enterprise options.
json_schemas:
- name: PutCollectionsCollectionidRequest
  property_count: 2
  slug: jediapps-com-put-collections-collectionid-request
jsonld:
- class_count: 1
  name: Jediapps Com Context
  property_count: 2
  slug: jediapps-com-context
layout: provider
modified: '2026-11-12'
name: Jedi Apps
nav: Providers
network: true
overview: 'Jedi Apps is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopify, E-Commerce, Artificial Intelligence, and Collection.


  The Jedi Apps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jedi Apps'' developer surface includes pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Jedi Apps Plans Pricing
  plan_count: 8
  slug: jediapps-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Jedi Apps API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: jediapps-com-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.68
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.2
    catalog_earned_first_party: 12.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jediapps-com/jediapps-com-2026-12-08T221653.png
security:
- kind: domain-security
  name: Jedi Apps Domain Security
  slug: jediapps-com-domain-security
  summary_line: TLSv1.3
slug: jediapps-com
tags:
- Company
- Shopify
- E-Commerce
- Artificial Intelligence
- Collection
website: https://jediapps.com/
---
