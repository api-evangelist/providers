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
  href: https://artifacts.apis.io/alphabiopharma/security/alphabiopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphabiopharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alphabiopharma.com/en/
- group: company
  title: ''
  type: About
  url: https://www.alphabiopharma.com/en/company/1.html
- group: company
  title: ''
  type: Blog
  url: https://www.alphabiopharma.com/en/news/15.html
- group: company
  title: ''
  type: Press
  url: https://www.alphabiopharma.com/en/news/36.html
- group: other
  title: ''
  type: Pipeline
  url: https://www.alphabiopharma.com/en/productline/30.html
- group: operate
  title: ''
  type: Contact
  url: https://www.alphabiopharma.com/en/contact/23.html
- group: company
  title: ''
  type: Careers
  url: https://www.alphabiopharma.com/en/vocation/20.html
- group: company
  title: ''
  type: Investors
  url: https://www.alphabiopharma.com/en/investment/27.html
- group: other
  title: ''
  type: Publications
  url: https://www.alphabiopharma.com/en/innovation/38.html
- group: other
  title: ''
  type: Research
  url: https://www.alphabiopharma.com/en/development/31.html
- group: other
  title: ''
  type: Products
  url: https://www.alphabiopharma.com/en/medicine1/32.html
- group: other
  title: ''
  type: TherapeuticAreas
  url: https://www.alphabiopharma.com/en/ta/7.html
- group: other
  title: ''
  type: CorporateSocialResponsibility
  url: https://www.alphabiopharma.com/en/society/29.html
- group: agent
  href: https://artifacts.apis.io/alphabiopharma/well-known/alphabiopharma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphabiopharma-well-known.yml
- group: build
  href: https://artifacts.apis.io/alphabiopharma/packages/alphabiopharma-packages.yml
  title: ''
  type: Packages
  url: packages/alphabiopharma-packages.yml
- group: agent
  href: https://artifacts.apis.io/alphabiopharma/llms/alphabiopharma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphabiopharma-llms.txt
created: '2026-07-17'
description: Alpha Biopharma is a clinical-stage biopharmaceutical company founded in 2017 and headquartered in Shanghai, China, with an additional office in Beijing. The company focuses on the clinical development and commercialization of global innovative drugs across oncology and immunotherapy, spanning medical affairs, clinical operations, regulatory affairs and commercialization. Its lead product is Zorifertinib (formerly AZD-3759, marketed as Zorifer), a next-generation EGFR TKI designed for EGFR mutation positive advanced NSCLC patients with central nervous system metastases, which received NMPA approval in November 2024 as the first EGFR-TKI indicated for lung cancer with brain metastases. Alpha Biopharma also partners with Wugen Inc. on universal off-the-shelf memory NK and CAR-T cell therapies. The company raised a Series A led by Qiming Venture Partners. Alpha Biopharma publishes a corporate marketing website only and operates no public API, developer portal, or software platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alphabiopharma.png
layout: provider
modified: '2026-07-20'
name: Alpha Biopharma
nav: Providers
network: true
overview: 'Alpha Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Pharmaceuticals, Oncology, and Immunotherapy.


  Alpha Biopharma''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 8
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/alphabiopharma/alphabiopharma-2026-07-25T195801.png
security:
- kind: domain-security
  name: Alpha Biopharma Domain Security
  slug: alphabiopharma-domain-security
  summary_line: no transport/DNS hardening detected
slug: alphabiopharma
tags:
- Company
- Biopharmaceutical
- Pharmaceuticals
- Oncology
- Immunotherapy
- Clinical Development
- Life Sciences
- China
website: https://www.alphabiopharma.com/en/
---
