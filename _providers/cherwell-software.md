---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.cherwell.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.ivanti.com/company/history/cherwell — a different registrable domain (cherwell.com -> ivanti.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/cherwell-software/security/cherwell-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cherwell-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.cherwell.com/
- group: company
  title: ''
  type: About
  url: https://www.ivanti.com/company/history/cherwell
created: '2026-07-17'
description: 'Cherwell Software was an IT service management (ITSM) vendor founded in 2004 and headquartered in Colorado Springs, Colorado. Its flagship Cherwell Service Management (CSM) platform, first released in 2007, let IT departments automate routine tasks, manage incidents, problems, changes, and assets, and build codeless workflows, later expanding into enterprise service management for HR, Facilities, Information Security, and Project Management. Cherwell was acquired by Ivanti on March 25, 2021, and its products were folded into the Ivanti Neurons portfolio: Cherwell ITSM became Ivanti Neurons for ITSM, Cherwell ITAM became Ivanti Neurons for ITAM, and Cherwell CORE became Ivanti''s Enterprise Service Management offering. The cherwell.com domain now 301-redirects to Ivanti, and no standalone Cherwell-branded developer portal, API, or public specification remains. This profile is retained as an acquired-company record in the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cherwell-software.png
layout: provider
modified: '2026-07-18'
name: Cherwell Software
nav: Providers
network: true
overview: Cherwell Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ITSM, Enterprise Service Management, IT Asset Management, and ITAM.
random_paper: 14
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 4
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
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cherwell-software/cherwell-software-2026-07-25T205156.png
security:
- kind: domain-security
  name: Cherwell Software Domain Security
  slug: cherwell-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cherwell-software
tags:
- Company
- ITSM
- Enterprise Service Management
- IT Asset Management
- ITAM
- Acquired
- Ivanti
website: http://www.cherwell.com/
---
