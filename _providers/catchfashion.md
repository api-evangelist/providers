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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Theme service for Career page API
  name: Theme Service API
  slug: theme-service-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/catchfashion/conformance/catchfashion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/catchfashion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/catchfashion/llms/catchfashion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catchfashion-llms.txt
- group: agent
  href: https://artifacts.apis.io/catchfashion/well-known/catchfashion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catchfashion-well-known.yml
- group: other
  href: https://artifacts.apis.io/catchfashion/hosts/catchfashion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catchfashion-hosts.yml
- group: other
  href: https://artifacts.apis.io/catchfashion/vendors/catchfashion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catchfashion-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catchfashion.nl/pages/privacybeleid
- group: company
  title: ''
  type: Newsroom
  url: https://catchfashion.nl/blogs/news
- group: auth
  href: https://artifacts.apis.io/catchfashion/security/catchfashion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchfashion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catchfashion.nl
- group: other
  href: https://artifacts.apis.io/catchfashion/privacy/catchfashion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/catchfashion-privacy-policy.yml
created: '2026-10-07'
description: Catchfashion is an online fashion retailer based in the Netherlands, offering women’s clothing from brands such as VERO MODA, VILA, Object, Pieces, and Noisy May. The store provides a wide range of sizes and includes a Curve line for plus-size fashion, serving customers with a curated selection of apparel and accessories.
image: http://catchfashion.nl/cdn/shop/files/CATCH_LOGO_S_1.svg?v=1769690932
layout: provider
modified: '2026-10-07'
name: Catchfashion
nav: Providers
network: true
overview: Catchfashion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Retail, E-Commerce, and Netherlands.
random_paper: 19
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 10.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 9.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/catchfashion/catchfashion-2026-11-03T123512.png
security:
- kind: domain-security
  name: Catchfashion Domain Security
  slug: catchfashion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: catchfashion
tags:
- Company
- Fashion
- Retail
- E-Commerce
- Netherlands
website: https://catchfashion.nl
---
