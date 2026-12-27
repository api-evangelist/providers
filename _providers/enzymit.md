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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.enzymit.com/
- group: company
  title: ''
  type: Blog
  url: https://www.enzymit.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.enzymit.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Enzymit
- group: auth
  href: https://artifacts.apis.io/enzymit/security/enzymit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enzymit-domain-security.yml
created: '2026-07-17'
description: Enzymit is a synthetic biology company based in Rehovot, Israel that designs novel enzymes and enables cell-free biomanufacturing. Its proprietary platform combines computational protein design, deep learning, and high-throughput testing to develop enzymes for biochemicals, food and beverage, personal care, and health and nutrition markets, with applications spanning hyaluronic acid production, cultivated-meat ingredients, and biosensors. Backed by Khosla Ventures, Enzymit publishes open research tools such as SolvIT (protein solubility prediction) and the StabilizeIT platform, but does not currently expose a public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enzymit.png
layout: provider
modified: '2026-07-19'
name: Enzymit
nav: Providers
network: true
overview: 'Enzymit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, Enzyme Design, Biomanufacturing, and Protein Engineering.


  Enzymit''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.91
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.9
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
screenshot: https://apis.io/screenshots/enzymit/enzymit-2026-07-25T213458.png
security:
- kind: domain-security
  name: Enzymit Domain Security
  slug: enzymit-domain-security
  summary_line: TLSv1.3 · HSTS
slug: enzymit
tags:
- Company
- Synthetic Biology
- Enzyme Design
- Biomanufacturing
- Protein Engineering
- Deep Learning
- Biotechnology
website: https://www.enzymit.com/
---
