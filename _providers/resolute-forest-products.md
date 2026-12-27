---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.resolutefp.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.domtar.com/ — a different registrable domain (resolutefp.com -> domtar.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/resolute-forest-products/security/resolute-forest-products-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolute-forest-products-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/resolute-forest-products
- group: company
  title: ''
  type: Website
  url: https://www.resolutefp.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.domtar.com
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/resolute-forest-products/refs/heads/main/vocabulary/resolute-forest-products-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/resolute-forest-products/refs/heads/main/json-ld/resolute-forest-products-context.jsonld
created: '2026-03-24'
description: Resolute Forest Products is a global leader in the forest products industry, producing market pulp, tissue, wood products, and newsprint. Formerly one of the largest pulp and paper companies in North America, the company operates manufacturing facilities across Canada and the United States. In 2023, Resolute was acquired by the Paper Excellence Group and now operates as a subsidiary of Domtar. The company supplies products to customers in more than 70 countries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resolute-forest-products.png
jsonld:
- class_count: 12
  name: Resolute Forest Products Context
  property_count: 8
  slug: resolute-forest-products-context
layout: provider
modified: '2026-05-02'
name: Resolute Forest Products
nav: Providers
network: true
overview: 'Resolute Forest Products is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Forest Products, Manufacturing, Pulp And Paper, Wood Products, and Canada.


  The Resolute Forest Products catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: Resolute Forest Products Inc. Press Releases | Cision
  url: https://www.newswire.ca/news/resolute-forest-products-inc/
- date: ''
  title: Resolute and Fibrek Complete Second Step Arrangement
  url: https://www.prnewswire.com/news-releases/resolute-and-fibrek-complete-second-step-arrangement-164565286.html
- date: ''
  title: 'One Year of Domtar: Celebrating Our Progress'
  url: https://www.domtar.com/integrated-domtar-highlights-year-one/
- date: ''
  title: Canada's Paper Excellence to buy Resolute Forest ...
  url: https://www.reuters.com/markets/us/canadas-paper-excellence-buy-resolute-forest-products-27-bln-deal-2022-07-06/
- date: ''
  title: Paper Excellence acquires Resolute Forest Products | Work
  url: https://www.torys.com/work/2022/07/296eef18-d4aa-4451-bd37-acae30a77034
random_paper: 36
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resolute-forest-products/resolute-forest-products-2026-06-20T192958.png
security:
- kind: domain-security
  name: Resolute Forest Products Domain Security
  slug: resolute-forest-products-domain-security
  summary_line: TLSv1.2 · DMARC
slug: resolute-forest-products
tags:
- Forest Products
- Manufacturing
- Pulp And Paper
- Wood Products
- Canada
website: https://www.resolutefp.com
---
