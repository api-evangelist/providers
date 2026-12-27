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
  url: https://www.gatebio.com
- group: company
  title: ''
  type: Blog
  url: https://www.gatebio.com/news
- group: auth
  href: https://artifacts.apis.io/gate-bioscience/security/gate-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gate-bioscience-domain-security.yml
created: '2026-07-17'
description: Gate Bioscience is a preclinical biotechnology company founded in 2021 and headquartered in Brisbane, California, creating a new class of small-molecule medicines called Molecular Gates. Molecular Gates selectively eliminate disease-causing extracellular proteins at their origin inside the cell by binding the secretory translocon, the channel through which proteins exit the cell, so targeted proteins are degraded rather than secreted. The company's proprietary Molecular Gate Discovery Platform pairs a privileged library of molecules with bespoke secretion-focused assays and deep secretory-pathway biology to pursue more than 1,000 diseases linked to extracellular proteins. Gate Bioscience is backed by Andreessen Horowitz (a16z) Bio + Health, GV, Versant Ventures, ARCH Venture Partners, Forbion and Eli Lilly, and has raised roughly $134M across Series A and an oversubscribed $65M Series B. As a therapeutics company it publishes no public developer API, portal, or documentation;
  this profile is an API Evangelist network company record maintained for the portfolio graph.
image: https://cdn.prod.website-files.com/651ef47f48428a3c2cd4108a/654c13fb532c4467e354569b_1005.svg
layout: provider
modified: '2026-07-19'
name: Gate Bioscience
nav: Providers
network: true
overview: 'Gate Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Life Sciences.


  Gate Bioscience''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gate-bioscience/gate-bioscience-2026-07-25T215456.png
security:
- kind: domain-security
  name: Gate Bioscience Domain Security
  slug: gate-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gate-bioscience
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Life Sciences
- Therapeutics
- Molecular Biology
website: https://www.gatebio.com
---
