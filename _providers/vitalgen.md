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
  href: https://artifacts.apis.io/vitalgen/security/vitalgen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitalgen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.vitalgen.com/en/
- group: company
  title: ''
  type: Blog
  url: http://www.vitalgen.com/en/index.php?c=category&id=4
created: '2026-07-17'
description: Shanghai Vitalgen BioPharma Co., Ltd. (Vitalgen), founded in March 2020 and headquartered in Shanghai, China, translates cutting-edge gene delivery and gene editing techniques into clinically effective treatments for patients with unmet medical needs. Vitalgen operates a GMP-compliant commercial production platform built on its proprietary ViCas CRISPR/Cas editing tools, ViLNP lipid nanoparticles, and ViVec AAV capsids, developing gene therapies for hereditary diseases and neurodegenerative disorders across a pipeline that includes Bietti Crystalline Dystrophy (VGR-R01), AADC Deficiency, Parkinson's Disease, Gaucher Disease, and Glutaric Acidemia Type I. Several candidates have entered clinical trials and secured U.S. FDA Orphan Drug Designations and an EMA PRIME designation. Surfaced as a portfolio company of IDG Capital and added to the API Evangelist network. The company publishes a corporate marketing website only and exposes no public API, developer portal, or machine-readable
  surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vitalgen.png
layout: provider
modified: '2026-07-21'
name: Vitalgen
nav: Providers
network: true
overview: 'Vitalgen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Gene Therapy, Gene Editing, and Biopharmaceutical.


  Vitalgen''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.63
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitalgen/vitalgen-2026-09-02T170202.png
security:
- kind: domain-security
  name: Vitalgen Domain Security
  slug: vitalgen-domain-security
  summary_line: DMARC
slug: vitalgen
tags:
- Company
- Healthcare
- Gene Therapy
- Gene Editing
- Biopharmaceutical
- Biotechnology
- CRISPR
website: http://www.vitalgen.com/en/
---
