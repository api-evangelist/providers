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
  href: https://artifacts.apis.io/gilt-groupe/security/gilt-groupe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gilt-groupe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gilt.com
- group: build
  href: https://artifacts.apis.io/gilt-groupe/packages/gilt-groupe-packages.yml
  title: ''
  type: Packages
  url: packages/gilt-groupe-packages.yml
- group: company
  title: ''
  type: Website
  url: https://gilt.com
created: '2026-07-17'
description: Gilt Groupe is a New York-based online retailer that pioneered the "flash sale" model in the United States, offering limited-time, members-only sales of discounted designer fashion, luxury goods, home items, and travel. Founded in 2007, Gilt was acquired by Hudson's Bay Company in 2016 and subsequently sold to Rue La La in 2018, forming Rue Gilt Groupe; the gilt.com storefront remains operational. Gilt's engineering team was an influential early adopter of Scala and microservices and open-sourced roughly fifty JVM libraries (the "gfc" Gilt Foundation Classes, Handlebars-Scala, sbt plugins) to Maven Central under the com.gilt groupId. Gilt operated no public REST API at the time of this enrichment pass - its historical developer.gilt.com API and the github.com/gilt organization are both retired. Surfaced as a portfolio company of Matrix Partners and profiled in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gilt-groupe.png
layout: provider
modified: '2026-07-19'
name: Gilt Groupe
nav: Providers
network: true
overview: Gilt Groupe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Fashion.
random_paper: 15
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gilt-groupe/gilt-groupe-2026-10-11T190244.png
security:
- kind: domain-security
  name: Gilt Groupe Domain Security
  slug: gilt-groupe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gilt-groupe
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Fashion
- Flash Sale
- Scala
- Open Source
website: https://www.gilt.com
---
