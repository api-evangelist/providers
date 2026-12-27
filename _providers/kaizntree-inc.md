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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://kaizntree.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaizntree.com/
- group: company
  title: ''
  type: Blog
  url: https://kaizntree.com/articles
- group: start
  title: ''
  type: Login
  url: https://os.kaizntree.com/
- group: company
  title: ''
  type: About
  url: https://kaizntree.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://kaizntree.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaizntree
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/kaizntree
- group: auth
  href: https://artifacts.apis.io/kaizntree-inc/security/kaizntree-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaizntree-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kaizntree-inc/llms/kaizntree-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaizntree-inc-llms.txt
created: '2026-07-17'
description: Kaizntree is a New York-based operations platform for growth-stage consumer packaged goods (CPG) brands, giving multi-channel manufacturers and sellers a single system to run purchasing, inventory, sales, fulfillment, production, and lot-level traceability. Its two products are Kaizntree OS, a cloud ERP that centralizes stock across raw materials, intermediate goods, packaging, finished and bundled products with COGS, margin, multi-location, batch/expiry and audit-ready records, and JP, an ERP-agnostic AI operations assistant that automates high-volume workflows such as purchase-order processing, reporting, data synchronization, and OTIF tracking. Kaizntree integrates with sales channels (including Shopify), accounting, WMS, and fulfillment platforms. Backed by 500 Global (seed, 2022), it operates on usage-based pricing. This profile was surfaced as a 500 Global portfolio company; Kaizntree publishes no public developer API, OpenAPI, or SDK surface at this time.
image: https://framerusercontent.com/assets/8f5XsJWl1a8dJFVsrV3vygTkfhs.png
layout: provider
modified: '2026-07-19'
name: Kaizntree
nav: Providers
network: true
overview: 'Kaizntree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Inventory, Consumer Packaged Goods, and Supply Chain.


  Kaizntree''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaizntree-inc/kaizntree-inc-2026-07-25T223435.png
security:
- kind: domain-security
  name: Kaizntree Domain Security
  slug: kaizntree-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaizntree-inc
tags:
- Company
- ERP
- Inventory
- Consumer Packaged Goods
- Supply Chain
- Manufacturing
- AI Agents
website: https://kaizntree.com
---
