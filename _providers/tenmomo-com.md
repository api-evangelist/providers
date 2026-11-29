---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tenmomo Agentic Access
  operation_count: 6
  slug: tenmomo-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: The Activate API from Tenmomo — 1 operation(s) for activate.
  name: Tenmomo Activate API
  slug: tenmomo-com-activate-api
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: The Categories API from Tenmomo — 2 operation(s) for categories.
  name: Tenmomo Categories API
  slug: tenmomo-com-categories-api
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: The Deals API from Tenmomo — 1 operation(s) for deals.
  name: Tenmomo Deals API
  slug: tenmomo-com-deals-api
- baseURL: https://tenmomo.com/api/v1
  baseurl_source: declared
  description: The Stores API from Tenmomo — 2 operation(s) for stores.
  name: Tenmomo Stores API
  slug: tenmomo-com-stores-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/agentic-access/tenmomo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenmomo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/rules/tenmomo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tenmomo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/json-ld/tenmomo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenmomo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenmomo-com/vocabulary/tenmomo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenmomo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/data-model/tenmomo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenmomo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/errors/tenmomo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenmomo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenmomo-com/conformance/tenmomo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenmomo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tenmomo-com/llms/tenmomo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenmomo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tenmomo-com/hosts/tenmomo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenmomo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tenmomo-com/vendors/tenmomo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenmomo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenmomo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenmomo.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://tenmomo.com/login
- group: company
  title: ''
  type: Blog
  url: https://tenmomo.com/blog
- group: auth
  href: https://artifacts.apis.io/tenmomo-com/authentication/tenmomo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenmomo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tenmomo-com/security/tenmomo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenmomo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenmomo.com/
created: '2026-11-26'
description: Tenmomo is a cashback and coupon aggregation platform that partners with online retailers to provide discount codes and cash-back offers at checkout. It curates a wide range of store categories, from software and financial services to health, beauty, and electronics, helping shoppers save money while earning cashback. Tenmomo operates as a consumer‑focused service, offering a searchable catalog of deals, a blog with shopping guides, and a loyalty program for repeat users.
image: https://tenmomo.com/frontend/img/open-graph.png
json_schemas:
- name: ActivationResult
  property_count: 6
  slug: tenmomo-com-activation-result
- name: Category
  property_count: 3
  slug: tenmomo-com-category
- name: Deal
  property_count: 7
  slug: tenmomo-com-deal
- name: Pagination
  property_count: 4
  slug: tenmomo-com-pagination
- name: StoreDetail
  property_count: 10
  slug: tenmomo-com-store-detail
- name: StoreSummary
  property_count: 6
  slug: tenmomo-com-store-summary
jsonld:
- class_count: 6
  name: Tenmomo Com Context
  property_count: 25
  slug: tenmomo-com-context
layout: provider
modified: '2026-11-26'
name: Tenmomo
nav: Providers
network: true
overview: 'Tenmomo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Activate API, Categories API, Deals API, and 1 more. Tagged areas include Cashback, Coupons, Shopping, Deals, and E-Commerce.


  The Tenmomo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tenmomo''s developer surface includes engineering blog, authentication, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Tenmomo API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: tenmomo-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 16.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tenmomo Authentication
  slug: tenmomo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tenmomo Domain Security
  slug: tenmomo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: tenmomo-com-activate-cashback-for-store
  slug: tenmomo-com-activate-cashback-for-store
- name: tenmomo-com-get-store-details
  slug: tenmomo-com-get-store-details
slug: tenmomo-com
tags:
- Cashback
- Coupons
- Shopping
- Deals
- E-Commerce
website: https://tenmomo.com/
---
