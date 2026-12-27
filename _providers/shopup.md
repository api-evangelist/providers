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
  - sandbox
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
    consent_identity: false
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
    openapi_examples: verified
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ShopUp Agentic Access
  operation_count: 7
  slug: shopup-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://openapi.redx.com.bd/v1.0.0-beta
  baseurl_source: declared
  description: Deliverable areas / zones
  name: ShopUp Areas API
  slug: shopup-areas-api
- baseURL: https://openapi.redx.com.bd/v1.0.0-beta
  baseurl_source: declared
  description: Create, track and inspect parcels
  name: ShopUp Parcels API
  slug: shopup-parcels-api
- baseURL: https://openapi.redx.com.bd/v1.0.0-beta
  baseurl_source: declared
  description: Merchant pickup store management
  name: ShopUp Pickup Stores API
  slug: shopup-pickup-stores-api
artifact_total: 11
collections:
- collection_type: open
  name: REDX Open Areas API
  slug: open-shopup-areas-api
- collection_type: open
  name: REDX Open Areas Parcels API
  slug: open-shopup-parcels-api
- collection_type: open
  name: REDX Open Areas Pickup Stores API
  slug: open-shopup-pickup-stores-api
common:
- group: other
  href: https://artifacts.apis.io/shopup/capabilities/shopup-capability-edges.yml
  title: ShopUp Business Capability Map
  type: CapabilityMap
  url: capabilities/shopup-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://shopup.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://redx.com.bd/developer-api/
- group: docs
  title: ''
  type: Documentation
  url: https://redx.com.bd/developer-api/
- group: docs
  title: ''
  type: APIReference
  url: https://redx.com.bd/developer-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://redx.com.bd/developer-api/
- group: company
  title: ''
  type: Blog
  url: https://shopup.org/blog
- group: operate
  title: ''
  type: Support
  url: https://redx.com.bd/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redx.com.bd/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/shopup/agentic-access/shopup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shopup/authentication/shopup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shopup/security/shopup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/shopup/mcp/shopup-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shopup-mcp.yml
- group: design
  href: https://artifacts.apis.io/shopup/errors/shopup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopup/conventions/shopup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopup-conventions.yml
- group: start
  href: https://artifacts.apis.io/shopup/sandbox/shopup-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shopup-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shopup/data-model/shopup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopup-data-model.yml
- group: other
  href: https://artifacts.apis.io/shopup/overlays/shopup-redx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shopup-redx-overlay.yaml
- group: design
  href: https://artifacts.apis.io/shopup/lifecycle/shopup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shopup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shopup/conformance/shopup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopup-conformance.yml
- group: build
  href: https://artifacts.apis.io/shopup/packages/shopup-packages.yml
  title: ''
  type: Packages
  url: packages/shopup-packages.yml
- group: agent
  href: https://artifacts.apis.io/shopup/llms/shopup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopup-llms.txt
- group: agent
  href: https://artifacts.apis.io/shopup/skills/shopup-create-parcel.md
  title: ''
  type: AgentSkill
  url: skills/shopup-create-parcel.md
created: '2026-07-17'
description: ShopUp is a Bangladesh technology company that digitizes the country's small-business supply chain, connecting mills and manufacturers to a network of hundreds of thousands of neighbourhood shops. It operates Mokam, a B2B commerce platform where small retailers source fast-moving consumer goods at fair prices, and REDX, a nationwide last-mile logistics and courier network reaching sub-districts across all 64 districts. REDX publishes a public merchant Open API that lets e-commerce sellers create and track parcels and manage pickup stores programmatically. ShopUp is backed by Prosus Ventures and in 2025 combined with Saudi Arabia's Sary to form the SILQ Group.
image: https://cdn.prod.website-files.com/6538a2c4ccf1fed5a7d6e311/661e20ec03673cb2f41ff4c2_ShopUp-open-graph.jpg
layout: provider
modified: '2026-07-21'
name: ShopUp
nav: Providers
network: true
overview: 'ShopUp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Areas API, Parcels API, and Pickup Stores API. Tagged areas include Company, Marketplace, Logistics, Couriers, and Last Mile Delivery.


  The ShopUp catalog on APIs.io includes 1 Spectral governance ruleset.


  ShopUp''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 16 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ShopUp API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: shopup-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.87
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bangladesh
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopup/shopup-2026-09-02T155307.png
security:
- kind: authentication
  name: ShopUp Authentication
  slug: shopup-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ShopUp Domain Security
  slug: shopup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Create and track a REDX parcel
  slug: shopup-create-parcel
  url: https://artifacts.apis.io/shopup/skills/shopup-create-parcel.md
slug: shopup
tags:
- Company
- Marketplace
- Logistics
- Couriers
- Last Mile Delivery
- B2B Commerce
- Bangladesh
- E-Commerce
- Fintech
website: https://shopup.org
---
