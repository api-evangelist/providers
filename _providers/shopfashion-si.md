---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ShopFashion.si Agentic Access
  operation_count: 5
  slug: shopfashion-si-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://shopfashion.si
  baseurl_source: declared
  description: The Agent Tryon API from ShopFashion.si — 1 operation(s) for agent tryon.
  name: ShopFashion.si Agent Tryon API
  slug: shopfashion-si-agent-tryon-api
- baseURL: https://shopfashion.si
  baseurl_source: declared
  description: The Bundle API from ShopFashion.si — 2 operation(s) for bundle.
  name: ShopFashion.si Bundle API
  slug: shopfashion-si-bundle-api
- baseURL: https://shopfashion.si
  baseurl_source: declared
  description: The Shop API from ShopFashion.si — 1 operation(s) for shop.
  name: ShopFashion.si Shop API
  slug: shopfashion-si-shop-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/shopfashion-si/capabilities/shopfashion-si-capability-edges.yml
  title: ShopFashion.si Business Capability Map
  type: CapabilityMap
  url: capabilities/shopfashion-si-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shopfashion-si/agentic-access/shopfashion-si-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopfashion-si-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shopfashion-si/rate-limits/shopfashion-si-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopfashion-si-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shopfashion-si/rules/shopfashion-si-rules.yml
  title: ''
  type: Spectral
  url: rules/shopfashion-si-rules.yml
- group: design
  href: https://artifacts.apis.io/shopfashion-si/json-ld/shopfashion-si-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopfashion-si-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopfashion-si/vocabulary/shopfashion-si-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopfashion-si-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shopfashion-si/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shopfashion-si/data-model/shopfashion-si-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopfashion-si-data-model.yml
- group: design
  href: https://artifacts.apis.io/shopfashion-si/errors/shopfashion-si-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopfashion-si-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopfashion-si/conformance/shopfashion-si-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopfashion-si-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopfashion-si/llms/shopfashion-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopfashion-si-llms.txt
- group: agent
  href: https://artifacts.apis.io/shopfashion-si/well-known/shopfashion-si-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopfashion-si-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopfashion-si/hosts/shopfashion-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopfashion-si-hosts.yml
- group: other
  href: https://artifacts.apis.io/shopfashion-si/vendors/shopfashion-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shopfashion-si-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopfashion.si/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopfashion.si/privacy
- group: auth
  href: https://artifacts.apis.io/shopfashion-si/security/shopfashion-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopfashion-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopfashion.si/
- group: company
  title: ''
  type: Blog
  url: https://shopfashion.si/blog/
- group: company
  title: ''
  type: Press
  url: https://shopfashion.si/press/
created: '2026-11-24'
description: ShopFashion.si is an AI‑powered fashion concierge that curates personalized selections of dresses, jewelry, bags and vintage finds. Users receive 3‑6 outfit recommendations linked to Etsy and major retailers, with photo try‑on and outfit‑try‑on features. The service operates on an affiliate model, earning commissions from linked store purchases without selling products directly.
image: https://shopfashion.si/og-look.jpg
json_schemas:
- name: Bundle
  property_count: 9
  slug: shopfashion-si-bundle
- name: ShopRequest
  property_count: 7
  slug: shopfashion-si-shop-request
- name: ShopResponse
  property_count: 6
  slug: shopfashion-si-shop-response
jsonld:
- class_count: 5
  name: Shopfashion Si Context
  property_count: 30
  slug: shopfashion-si-context
layout: provider
modified: '2026-11-24'
name: ShopFashion.si
nav: Providers
network: true
overview: 'ShopFashion.si publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent Tryon API, Bundle API, and Shop API. Tagged areas include Artificial Intelligence, Fashion, Concierge, Affiliates, and Personalization.


  The ShopFashion.si catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShopFashion.si''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: ShopFashion.si Rate Limits
  slug: shopfashion-si-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ShopFashion.si API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: shopfashion-si-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 8.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ShopFashion.si Domain Security
  slug: shopfashion-si-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: shopping
  slug: shopfashion-si-shopping
  url: https://artifacts.apis.io/shopfashion-si/skills/shopfashion-si-shopping.md
slug: shopfashion-si
tags:
- Artificial Intelligence
- Fashion
- Concierge
- Affiliates
- Personalization
website: https://shopfashion.si/
---
