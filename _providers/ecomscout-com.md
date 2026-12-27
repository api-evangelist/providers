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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: EcomScout Agentic Access
  operation_count: 72
  slug: ecomscout-com-agentic-access
  summary_line: 72 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Market rollups for briefing / screening
  name: EcomScout Analytics API
  slug: ecomscout-com-analytics-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Shopify app catalog + install base
  name: EcomScout Apps API
  slug: ecomscout-com-apps-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Segment sizing, compact exports, enrichment, lookalikes, saved audiences. Rows are tiers, not raw metrics; per-store detail stays on /v1/stores/{domain}.
  name: EcomScout Audiences API
  slug: ecomscout-com-audiences-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Observation diffs
  name: EcomScout Changes API
  slug: ecomscout-com-changes-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Docs and health — no API key
  name: EcomScout Discovery API
  slug: ecomscout-com-discovery-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Product ideas, store listings, and price changes
  name: EcomScout Products API
  slug: ecomscout-com-products-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: On-demand store scrape — same as Request a store (async + callback)
  name: EcomScout Scrapes API
  slug: ecomscout-com-scrapes-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: Your competitor watches — sales, ads, insights (user-scoped)
  name: EcomScout Signals API
  slug: ecomscout-com-signals-api
- baseURL: https://api.ecomscout.com
  baseurl_source: declared
  description: 'Merchant search, profile, compare, contacts. Subresources: traffic, products, apps, history, changes, contacts.'
  name: EcomScout Stores API
  slug: ecomscout-com-stores-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/ecomscout-com/capabilities/ecomscout-com-capability-edges.yml
  title: EcomScout Business Capability Map
  type: CapabilityMap
  url: capabilities/ecomscout-com-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://ecomscout.com/security-policy
- group: agent
  href: https://artifacts.apis.io/ecomscout-com/agentic-access/ecomscout-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecomscout-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ecomscout-com/plans/ecomscout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecomscout-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ecomscout-com/rules/ecomscout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ecomscout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ecomscout-com/json-ld/ecomscout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecomscout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecomscout-com/vocabulary/ecomscout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecomscout-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecomscout-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecomscout-com/data-model/ecomscout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecomscout-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecomscout-com/errors/ecomscout-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecomscout-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecomscout-com/conformance/ecomscout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecomscout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecomscout-com/llms/ecomscout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecomscout-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ecomscout-com/well-known/ecomscout-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ecomscout-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ecomscout-com/well-known/ecomscout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecomscout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecomscout-com/hosts/ecomscout-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecomscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecomscout-com/vendors/ecomscout-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecomscout-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.ecomscout.com/sign-in
- group: auth
  href: https://artifacts.apis.io/ecomscout-com/authentication/ecomscout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecomscout-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ecomscout-com/security/ecomscout-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ecomscout-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ecomscout-com/security/ecomscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecomscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecomscout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ecomscout.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ecomscout.com/v1/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ecomscout.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ecomscout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecomscout.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.ecomscout.com/
created: '2026-11-06'
description: EcomScout provides a Shopify store database and analytics platform that tracks competitor revenue, discovers trending products, and offers tools, reports, and an API for e‑commerce intelligence. Founded in 2025, the service aggregates data from over 1 million stores, delivering insights to help merchants outsmart competition and optimize their Shopify stores.
finops:
- has_sources: true
  method: derived
  name: EcomScout Finops
  primary_unit: ''
  service_category: ''
  slug: ecomscout-com-finops
  template: true
image: https://ecomscout.com/opengraph-image?d2ca908f3e140500
json_schemas:
- name: AudienceDefinition
  property_count: 39
  slug: ecomscout-com-audience-definition
- name: CompetitorStore
  property_count: 17
  slug: ecomscout-com-competitor-store
- name: ProductInventoryProbe
  property_count: 9
  slug: ecomscout-com-product-inventory-probe
- name: StoreInventoryProbe
  property_count: 12
  slug: ecomscout-com-store-inventory-probe
jsonld:
- class_count: 11
  name: Ecomscout Com Context
  property_count: 118
  slug: ecomscout-com-context
layout: provider
modified: '2026-11-06'
name: EcomScout
nav: Providers
network: true
overview: 'EcomScout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analytics API, Apps API, Audiences API, and 6 more. Tagged areas include Company, Shopify, Analytics, E-Commerce, and Data.


  The EcomScout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EcomScout''s developer surface includes authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: EcomScout Plans Pricing
  plan_count: 3
  slug: ecomscout-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: EcomScout API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: ecomscout-com-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.61
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EcomScout Authentication
  slug: ecomscout-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: EcomScout Domain Security
  slug: ecomscout-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EcomScout Vulnerability Disclosure
  slug: ecomscout-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ecomscout-com-audience-export-workflow
  slug: ecomscout-com-audience-export-workflow
  url: https://artifacts.apis.io/ecomscout-com/skills/ecomscout-com-audience-export-workflow.md
- name: ecomscout-com-create-and-view-signal-stats
  slug: ecomscout-com-create-and-view-signal-stats
  url: https://artifacts.apis.io/ecomscout-com/skills/ecomscout-com-create-and-view-signal-stats.md
- name: ecomscout-com-queue-and-poll-scrape
  slug: ecomscout-com-queue-and-poll-scrape
  url: https://artifacts.apis.io/ecomscout-com/skills/ecomscout-com-queue-and-poll-scrape.md
- name: ecomscout-com-verify-store-contacts
  slug: ecomscout-com-verify-store-contacts
  url: https://artifacts.apis.io/ecomscout-com/skills/ecomscout-com-verify-store-contacts.md
slug: ecomscout-com
tags:
- Company
- Shopify
- Analytics
- E-Commerce
- Data
website: https://ecomscout.com/
---
