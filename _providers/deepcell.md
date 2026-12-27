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
  type: Blog
  url: https://www.deepcell.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.deepcell.com/blog?format=rss
- group: auth
  href: https://artifacts.apis.io/deepcell/security/deepcell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepcell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepcell.com
- group: company
  title: ''
  type: Blog
  url: https://deepcell.com/blog
created: '2026-07-17'
description: Deepcell is a Menlo Park, California life-sciences company building an AI-powered platform for label-free single-cell morphology analysis, a field it calls morpholomics. Its REM-I platform combines label-free imaging, deep learning, and gentle cell enrichment to treat single-cell morphology as a high-dimensional, quantitative biological readout without destructive sample preparation. Applications span oncology and tumor heterogeneity profiling, phenotypic drug discovery, cell and gene therapy quality control and manufacturing, regenerative medicine, transplant monitoring, neurobiology, and agriculture. Backed by a16z and DCVC, Deepcell was added to the API Evangelist network as a portfolio lead; it currently publishes a corporate site, blog, and publications but no public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepcell.png
layout: provider
modified: '2026-10-06'
name: DeepCell
nav: Providers
network: true
overview: 'DeepCell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Single Cell Analysis, Cell Imaging, and Morpholomics.


  DeepCell''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 30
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
screenshot: https://apis.io/screenshots/deepcell/deepcell-2026-07-25T211552.png
security:
- kind: domain-security
  name: DeepCell Domain Security
  slug: deepcell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepcell
tags:
- Company
- Life Sciences
- Single Cell Analysis
- Cell Imaging
- Morpholomics
- Deep Learning
- Biotechnology
- Drug Discovery
- Oncology
- Cell and Gene Therapy
website: https://deepcell.com
---
