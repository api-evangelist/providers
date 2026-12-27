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
  url: https://aqtual.com/
- group: company
  title: ''
  type: Blog
  url: https://aqtual.com/blog/
- group: company
  title: ''
  type: Press
  url: https://aqtual.com/newsroom/
- group: other
  title: ''
  type: Publications
  url: https://aqtual.com/publications/
- group: other
  title: ''
  type: Team
  url: https://aqtual.com/team/
- group: operate
  title: ''
  type: Support
  url: mailto:media@aqtual.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aqtual
- group: other
  title: ''
  type: PitchBook
  url: https://pitchbook.com/profiles/company/470599-39
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/aqtual_stock/
- group: start
  title: ''
  type: ClinicalTrial
  url: https://clinicaltrials.gov/study/NCT05936970
- group: auth
  href: https://artifacts.apis.io/aqtual/security/aqtual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aqtual-domain-security.yml
- group: build
  href: https://artifacts.apis.io/aqtual/packages/aqtual-packages.yml
  title: ''
  type: Packages
  url: packages/aqtual-packages.yml
- group: design
  href: https://artifacts.apis.io/aqtual/conformance/aqtual-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aqtual-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aqtual/llms/aqtual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aqtual-llms.txt
created: '2026-08-02'
description: 'Aqtual, Inc. is a Hayward, California precision-medicine company founded in 2019 by Diana Abdueva (Founder and CEO) and co-founder Rich Rava, developing blood-based diagnostics on a proprietary "active chromatin" cell-free DNA (cfDNA) platform. Rather than reading cfDNA for mutations alone, Aqtual captures the previously unexplored cfDNA fragments bound to active chromatin, so a single routine blood draw reports on DNA, epigenetic regulation and protein-DNA binding together — surveying on the order of 200,000 gene promoters, 400,000 enhancers, 50,000 insulators, 20,000 silencers and a million transcription-factor binding sites. Its lead product is a therapy-response prediction test for rheumatoid arthritis, evaluated in the prospective PRIMA-102 observational trial (NCT05936970), with oncology programs in leiomyosarcoma immunotherapy response and early colorectal cancer detection, and stated expansion into immunology, cardiovascular, metabolic and neurological disease. The
  company raised a USD 16 million Series A in October 2023 and over USD 31 million in Series B funding announced July 2025 from Bold Capital, the Bold Longevity Growth Fund, Genoa Ventures, Manta Ray Ventures and Yu Galaxy. Aqtual is a clinical-diagnostics and life-sciences business, not a software vendor: as of August 2026 it publishes no developer portal, no API documentation and no machine-readable API contract of any kind, and every /.well-known/ and contract-discovery path on aqtual.com returns 404.'
image: https://aqtual.com/apple-touch-icon-152x152.png
layout: provider
modified: '2026-08-02'
name: Aqtual
nav: Providers
network: true
overview: 'Aqtual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Precision Medicine, Diagnostics, Liquid Biopsy, and Cell-Free DNA.


  Aqtual''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 6.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aqtual/aqtual-2026-08-07T161525.png
security:
- kind: domain-security
  name: Aqtual Domain Security
  slug: aqtual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aqtual
tags:
- Company
- Precision Medicine
- Diagnostics
- Liquid Biopsy
- Cell-Free DNA
- Epigenetics
- Genomics
- Biotechnology
- Oncology
- Rheumatology
- Healthcare
- United States
website: https://aqtual.com/
---
