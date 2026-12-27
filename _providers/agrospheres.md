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
  href: https://artifacts.apis.io/agrospheres/security/agrospheres-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrospheres-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agrospheres.com/
- group: company
  title: ''
  type: About
  url: https://www.agrospheres.com/about
- group: company
  title: ''
  type: News
  url: https://www.agrospheres.com/news
- group: other
  title: ''
  type: Email
  url: mailto:contact@agrospheres.com
coverage:
  checked: '2026-08-06'
  detail: AgroSpheres sells biological crop-protection inputs manufactured by fermentation, and its entire web presence is a three-page Webflow marketing site (/, /about, /news) with no developer, API, docs, app or status subdomain resolving in DNS and no product that could carry an API.
  evidence:
  - status: 200
    url: https://www.agrospheres.com/
  - status: 404
    url: https://www.agrospheres.com/developers
  - status: 404
    url: https://www.agrospheres.com/api
  - status: 404
    url: https://www.agrospheres.com/openapi.json
  - status: 404
    url: https://www.agrospheres.com/.well-known/agent-card.json
  - status: 404
    url: https://www.agrospheres.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: AgroSpheres is an agricultural biotechnology company based in Charlottesville, Virginia, founded by University of Virginia researchers, that develops bio-based crop protection products built on its AgriCell bioparticle platform. The company uses a single-step fermentation process that produces and biodegradably encapsulates biological actives all at once, giving added stability and a tunable release profile for targeted, non-toxic pest and disease control intended to be safe for pollinators, people and soil. Its first commercial product, the broad-spectrum biofungicide FUN-THYME, is marketed through an exclusive partnership with Wilbur-Ellis and was approved in California in 2026. AgroSpheres manufactures at a biomanufacturing facility in Charlottesville. It is a physical agricultural-inputs business and publishes no developer program, public API, or machine-readable API artifacts.
image: https://cdn.prod.website-files.com/62333ec669078315d70a0478/62431435e48d5d211e7df3c4_webclip.png
layout: provider
modified: '2026-08-06'
name: AgroSpheres
nav: Providers
network: true
overview: 'AgroSpheres is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Biotechnology, and Crop Protection.


  AgroSpheres'' developer surface includes product news and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/agrospheres/agrospheres-2026-08-07T161046.png
security:
- kind: domain-security
  name: AgroSpheres Domain Security
  slug: agrospheres-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agrospheres
tags:
- Company
- Agriculture
- AgTech
- Biotechnology
- Crop Protection
- Biologicals
- Manufacturing
website: https://www.agrospheres.com/
---
