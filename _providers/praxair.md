---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.praxair.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.lindeus.com/ — a different registrable domain (praxair.com -> lindeus.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/praxair/security/praxair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praxair-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/praxairinc
- group: company
  title: ''
  type: Website
  url: https://www.praxair.com
- group: company
  title: ''
  type: Website
  url: https://www.lindeus.com/
created: '2026-03-21'
description: Praxair was an American multinational industrial gases company that merged with Linde AG in 2018 to form Linde plc. Praxair operations in the United States now operate as Linde. The company supplies atmospheric, process, and specialty gases, along with related equipment and services to a range of industries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/praxair.png
layout: provider
modified: '2026-04-28'
name: Praxair
nav: Providers
network: true
overview: Praxair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial Gases, Manufacturing, Energy, Chemicals, and Fortune 500.
press:
- date: ''
  title: Linde, Praxair announce mega merger
  url: https://www.hmenews.com/article/linde-praxair-announce-mega-merger
- date: ''
  title: Linde-Praxair merger could boost Air Products' fortunes, ...
  url: https://www.mcall.com/2016/12/21/linde-praxair-merger-could-boost-air-products-fortunes-analysts-say/
- date: ''
  title: Open Markets Institute Reacts to FTC Approval of $80 ...
  url: https://www.openmarketsinstitute.org/publications/open-markets-institute-reacts-ftc-approval-80-billion-linde-praxair-merger
- date: ''
  title: Understanding Consumer Trends How the Acquisition of ...
  url: https://www.cognitivemarketresearch.com/blog/understanding-consumer-trends-how-the-acquisition-of-air-products-and-chemicals-by-linde-helped-shape-global-operations
- date: ''
  title: Linde, Praxair agree $73 billion merger to create global ...
  url: https://www.reuters.com/article/business/linde-praxair-agree-73-billion-merger-to-create-global-gases-leader-idUSKBN18S60X/
random_paper: 39
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/praxair/praxair-2026-06-20T192041.png
security:
- kind: domain-security
  name: Praxair Domain Security
  slug: praxair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: praxair
tags:
- Industrial Gases
- Manufacturing
- Energy
- Chemicals
- Fortune 500
website: https://www.praxair.com
---
