---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Open Plant Data Agentic Access
  operation_count: 9
  slug: open-plant-data-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://portal.openplantdata.com
  baseurl_source: declared
  description: Company internal data
  name: Open Plant Data Company internal data API
  slug: open-plant-data-company-internal-data-api
- baseURL: https://portal.openplantdata.com
  baseurl_source: declared
  description: Lists
  name: Open Plant Data Lists API
  slug: open-plant-data-lists-api
- baseURL: https://portal.openplantdata.com
  baseurl_source: declared
  description: Plants
  name: Open Plant Data Plants API
  slug: open-plant-data-plants-api
- baseURL: https://portal.openplantdata.com
  baseurl_source: declared
  description: POS Exports
  name: Open Plant Data POS Exports API
  slug: open-plant-data-pos-exports-api
- baseURL: https://portal.openplantdata.com
  baseurl_source: declared
  description: POS Templates
  name: Open Plant Data POS Templates API
  slug: open-plant-data-pos-templates-api
- baseURL: https://portal.openplantdata.com
  baseurl_source: declared
  description: Wishlist
  name: Open Plant Data Wishlist API
  slug: open-plant-data-wishlist-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/open-plant-data/capabilities/open-plant-data-capability-edges.yml
  title: Open Plant Data Business Capability Map
  type: CapabilityMap
  url: capabilities/open-plant-data-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-plant-data/agentic-access/open-plant-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-plant-data-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/open-plant-data/plans/open-plant-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-plant-data-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/open-plant-data/rules/open-plant-data-rules.yml
  title: ''
  type: Spectral
  url: rules/open-plant-data-rules.yml
- group: design
  href: https://artifacts.apis.io/open-plant-data/json-ld/open-plant-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-plant-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-plant-data/vocabulary/open-plant-data-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-plant-data-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/open-plant-data/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/open-plant-data/data-model/open-plant-data-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-plant-data-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-plant-data/errors/open-plant-data-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-plant-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-plant-data/conformance/open-plant-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-plant-data-conformance.yml
- group: other
  href: https://artifacts.apis.io/open-plant-data/hosts/open-plant-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-plant-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-plant-data/vendors/open-plant-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-plant-data-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openplantdata.com/terms-conditions
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.openplantdata.com/
- group: auth
  href: https://artifacts.apis.io/open-plant-data/authentication/open-plant-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-plant-data-authentication.yml
- group: auth
  href: https://artifacts.apis.io/open-plant-data/security/open-plant-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-plant-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openplantdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.openplantdata.com/api/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openplantdata.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openplantdata.com/privacy-statement
created: '2026-12-04'
description: Open Plant Data provides structured botanical data, high‑resolution cultivar photos, detailed plant characteristics, and multilingual care information for horticultural software, garden centre product catalogs, and e‑commerce platforms. Their API enables developers to integrate plant taxonomy, growth requirements, and commercial product content into applications, supporting multilingual localization and rich media assets for a global gardening audience.
json_schemas:
- name: InternalDataBatchResponse
  property_count: 2
  slug: open-plant-data-internal-data-batch-response
- name: InternalDataDelete
  property_count: 3
  slug: open-plant-data-internal-data-delete
- name: InternalDataUpsert
  property_count: 7
  slug: open-plant-data-internal-data-upsert
- name: PlantListResponse
  property_count: 4
  slug: open-plant-data-plant-list-response
- name: PlantResponse
  property_count: 73
  slug: open-plant-data-plant-response
- name: WishlistItemInput
  property_count: 1
  slug: open-plant-data-wishlist-item-input
jsonld:
- class_count: 13
  name: Open Plant Data Context
  property_count: 97
  slug: open-plant-data-context
layout: provider
modified: '2026-12-04'
name: Open Plant Data
nav: Providers
network: true
overview: 'Open Plant Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Company internal data API, Lists API, Plants API, and 3 more. Tagged areas include Company, Horticulture, Plant Data, and E-Commerce.


  The Open Plant Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Plant Data''s developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Open Plant Data Plans Pricing
  plan_count: 4
  slug: open-plant-data-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Open Plant Data API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: open-plant-data-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 41.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 32.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Open Plant Data Authentication
  slug: open-plant-data-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open Plant Data Domain Security
  slug: open-plant-data-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: open-plant-data-match-plants
  slug: open-plant-data-match-plants
  url: https://artifacts.apis.io/open-plant-data/skills/open-plant-data-match-plants.md
- name: open-plant-data-plant-match-and-retrieve
  slug: open-plant-data-plant-match-and-retrieve
  url: https://artifacts.apis.io/open-plant-data/skills/open-plant-data-plant-match-and-retrieve.md
- name: open-plant-data-pos-exports-create-and-check
  slug: open-plant-data-pos-exports-create-and-check
  url: https://artifacts.apis.io/open-plant-data/skills/open-plant-data-pos-exports-create-and-check.md
slug: open-plant-data
tags:
- Company
- Horticulture
- Plant Data
- E-Commerce
website: https://www.openplantdata.com/
---
