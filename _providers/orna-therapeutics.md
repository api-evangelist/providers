---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.ornatx.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.lilly.com/science/subsidiaries — a different registrable domain (ornatx.com -> lilly.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Blog
  url: https://www.lilly.com/news
- group: auth
  href: https://artifacts.apis.io/orna-therapeutics/security/orna-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orna-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ornatx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OrnaComputationTeam
- group: other
  title: ''
  type: ParentCompany
  url: https://www.lilly.com/science/subsidiaries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ornatx
coverage:
  checked: '2026-08-26'
  detail: Orna Therapeutics is a clinical-stage RNA therapeutics developer with no software product, and since Eli Lilly's acquisition (definitive agreement announced 2026-02-09) its entire domain ornatx.com answers HTTP 301 to https://lilly.com/science/subsidiaries — every /.well-known/* path included — so the only surface it still operates is a GitHub org of 44 forked third-party RNA structure-prediction tools and one internal CodeCommit sync action, none of which is an API.
  evidence:
  - status: 301
    url: https://www.ornatx.com/
  - status: 301
    url: https://www.ornatx.com/.well-known/api-catalog
  - status: 404
    url: https://www.ornatx.com/openapi.json
  - status: 404
    url: https://www.ornatx.com/llms.txt
  - status: 200
    url: https://github.com/OrnaComputationTeam
  reason: defunct
  state: none
created: '2026-08-26'
description: 'Orna Therapeutics is a Cambridge, Massachusetts biotechnology company, founded in 2019 on research from MIT and built by MPM Capital, that engineers circular RNA (oRNA) paired with lipid nanoparticle delivery so a patient''s own body generates cell therapies — its lead program ORN-252 is a CD19-targeting in vivo CAR-T designed for B-cell-driven autoimmune disease. Orna acquired ReNAgade Therapeutics in 2024, combining its circular RNA platform with ReNAgade''s LNP delivery and RNA editing capabilities, and Eli Lilly announced a definitive agreement to acquire Orna on 2026-02-09 for up to $2.4B. Orna is a therapeutics developer, not a software vendor: it publishes no API, developer portal, SDK or machine-readable contract, and as of this profile its own domain ornatx.com redirects in whole to Eli Lilly''s subsidiaries page.'
layout: provider
modified: '2026-10-06'
name: Orna Therapeutics
nav: Providers
network: true
overview: 'Orna Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, RNA, and Life Sciences.


  Orna Therapeutics'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orna-therapeutics/orna-therapeutics-2026-09-02T150857.png
security:
- kind: domain-security
  name: Orna Therapeutics Domain Security
  slug: orna-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orna-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- RNA
- Life Sciences
- Pharmaceuticals
- Cell Therapy
- Research
website: https://www.ornatx.com/
---
