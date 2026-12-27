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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lycatra Agentic Access
  operation_count: 10
  slug: lycatra-com-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://dev.lycatra.com/api/shop/v1
  baseurl_source: declared
  description: The Cart API from Lycatra — 1 operation(s) for cart.
  name: Lycatra Cart API
  slug: lycatra-com-cart-api
- baseURL: https://dev.lycatra.com/api/shop/v1
  baseurl_source: declared
  description: The Carts API from Lycatra — 1 operation(s) for carts.
  name: Lycatra Carts API
  slug: lycatra-com-carts-api
- baseURL: https://dev.lycatra.com/api/shop/v1
  baseurl_source: declared
  description: The Categories API from Lycatra — 2 operation(s) for categories.
  name: Lycatra Categories API
  slug: lycatra-com-categories-api
- baseURL: https://dev.lycatra.com/api/shop/v1
  baseurl_source: declared
  description: The Products API from Lycatra — 2 operation(s) for products.
  name: Lycatra Products API
  slug: lycatra-com-products-api
- baseURL: https://dev.lycatra.com/api/shop/v1
  baseurl_source: declared
  description: The Requests API from Lycatra — 2 operation(s) for requests.
  name: Lycatra Requests API
  slug: lycatra-com-requests-api
- baseURL: https://dev.lycatra.com/api/shop/v1
  baseurl_source: declared
  description: The Shops API from Lycatra — 2 operation(s) for shops.
  name: Lycatra Shops API
  slug: lycatra-com-shops-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/lycatra-com/capabilities/lycatra-com-capability-edges.yml
  title: Lycatra Business Capability Map
  type: CapabilityMap
  url: capabilities/lycatra-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lycatra-com/agentic-access/lycatra-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lycatra-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lycatra-com/rules/lycatra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lycatra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lycatra-com/json-ld/lycatra-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lycatra-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lycatra-com/vocabulary/lycatra-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lycatra-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lycatra-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lycatra-com/data-model/lycatra-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lycatra-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lycatra-com/errors/lycatra-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lycatra-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lycatra-com/conformance/lycatra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lycatra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lycatra-com/llms/lycatra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lycatra-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lycatra-com/well-known/lycatra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lycatra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lycatra-com/hosts/lycatra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lycatra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lycatra-com/vendors/lycatra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lycatra-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lycatra.com/terms
- group: operate
  title: ''
  type: Support
  url: https://lycatra.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lycatra.com/privacy
- group: start
  title: ''
  type: Login
  url: https://lycatra.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.lycatra.com/sell/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lycatra.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.lycatra.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/lycatra-com/security/lycatra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lycatra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lycatra.com/
created: '2026-11-17'
description: Lycatra is a Swiss‑based platform where film productions can rent and buy gear from local suppliers, manage paperwork, and automate busywork through agents, finance tools, and AI‑assisted workflows. It offers equipment categories such as cameras, lenses, lighting, and accessories, plus services like consulting and AI agents.
image: https://lycatra.com/og-image.png
jsonld:
- class_count: 1
  name: Lycatra Com Context
  property_count: 3
  slug: lycatra-com-context
layout: provider
modified: '2026-11-17'
name: Lycatra
nav: Providers
network: true
overview: 'Lycatra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cart API, Carts API, Categories API, and 3 more. Tagged areas include Company, Film, Rentals, Equipment, and Swiss.


  The Lycatra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lycatra''s developer surface includes support, getting-started guide, documentation, API reference, and 18 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Lycatra API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 2
  slug: lycatra-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lycatra-com/lycatra-com-2026-12-08T225611.png
security:
- kind: domain-security
  name: Lycatra Domain Security
  slug: lycatra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lycatra-com-search-and-view-product
  slug: lycatra-com-search-and-view-product
  url: https://artifacts.apis.io/lycatra-com/skills/lycatra-com-search-and-view-product.md
slug: lycatra-com
tags:
- Company
- Film
- Rentals
- Equipment
- Swiss
website: https://lycatra.com/
---
