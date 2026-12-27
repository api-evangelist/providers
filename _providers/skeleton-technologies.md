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
- group: auth
  href: https://artifacts.apis.io/skeleton-technologies/security/skeleton-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skeleton-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skeletontech.com/
- group: company
  title: ''
  type: About
  url: https://www.skeletontech.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.skeletontech.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.skeletontech.com/skeleton-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.skeletontech.com/skeleton-blog/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skeletontech.com/privacy-policy
- group: other
  title: ''
  type: Products
  url: https://www.skeletontech.com/all-products
- group: other
  title: ''
  type: Downloads
  url: https://www.skeletontech.com/downloads
- group: company
  title: ''
  type: Press
  url: https://www.skeletontech.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.skeletontech.com/careers
- group: company
  title: ''
  type: Investors
  url: https://www.skeletontech.com/investors
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/skeleton-technologies-stock
- group: agent
  href: https://artifacts.apis.io/skeleton-technologies/llms/skeleton-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skeleton-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/skeleton-technologies/privacy/skeleton-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skeleton-technologies-privacy-policy.yml
coverage:
  checked: '2026-08-28'
  detail: Skeleton Technologies sells physical power hardware — supercapacitor cells, modules and Graphene UPS/BBU systems — and its only software is embedded management firmware inside the units; www.skeletontech.com is a HubSpot marketing site with no developer section, and the api./developer./docs. subdomains do not resolve in DNS.
  evidence:
  - status: 404
    url: https://www.skeletontech.com/openapi.json
  - status: 404
    url: https://www.skeletontech.com/llms.txt
  - status: 404
    url: https://www.skeletontech.com/.well-known/agent-card.json
  - status: 0
    url: https://api.skeletontech.com/
  reason: not-a-software-company
  state: none
created: '2026-08-28'
description: Skeleton Technologies is an Estonian-German energy storage manufacturer, founded in Tartu, Estonia in 2009 by Oliver Ahlberg and Taavi Madiberk, that designs and builds high-power supercapacitor and SuperBattery systems on its patented Curved Graphene material. Its product line spans SkelCap ultracapacitor cells, supercapacitor modules, and the GrapheneUPS, GrapheneGPU and GrapheneBBU power systems aimed at AI data centers, grid stability, defense, automotive, heavy transportation and industrial customers. The company has raised close to EUR 400 million, counts Marubeni and Siemens among its backers, and manufactures at its ISO 9001 / ISO 14001 certified Leipzig Superfactory in Germany, a Varkaus facility in Finland and a Curved Graphene plant in Bitterfeld-Wolfen. Skeleton sells physical power hardware; it operates no public developer program, API, SDK or machine-readable contract.
image: https://www.skeletontech.com/hubfs/skeleton-technologies-1.jpg
layout: provider
modified: '2026-08-28'
name: Skeleton Technologies
nav: Providers
network: true
overview: 'Skeleton Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy Storage, Supercapacitors, Ultracapacitors, and Graphene.


  Skeleton Technologies'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skeleton-technologies/skeleton-technologies-2026-09-02T155709.png
security:
- kind: domain-security
  name: Skeleton Technologies Domain Security
  slug: skeleton-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skeleton-technologies
tags:
- Company
- Energy Storage
- Supercapacitors
- Ultracapacitors
- Graphene
- Manufacturing
- Data Center
- Grid Stability
- Hardware
- Estonia
- Germany
website: https://www.skeletontech.com/
---
