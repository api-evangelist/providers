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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.absci.com/feed/
- group: auth
  href: https://artifacts.apis.io/absci/security/absci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absci-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.absci.com
- group: other
  title: ''
  type: Technology
  url: https://www.absci.com/technology/
- group: other
  title: ''
  type: Science
  url: https://www.absci.com/science/
- group: other
  title: ''
  type: Pipeline
  url: https://www.absci.com/pipeline/
- group: company
  title: ''
  type: Partnerships
  url: https://www.absci.com/partnerships/
- group: company
  title: ''
  type: About
  url: https://www.absci.com/about/
- group: company
  title: ''
  type: Investors
  url: https://investors.absci.com
- group: operate
  title: ''
  type: PressReleases
  url: https://investors.absci.com/news-releases
- group: other
  title: ''
  type: SECFilings
  url: https://investors.absci.com/financial-information/sec-filings
- group: company
  title: ''
  type: Careers
  url: https://www.absci.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.absci.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/absci
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Absci_AI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@absci_AI
created: '2026-05-24'
description: 'Absci is a Vancouver, Washington-based generative AI drug creation company (NASDAQ: ABSI) using AI and synthetic biology to design de novo antibodies in silico against specified epitopes. Its Integrated Drug Creation platform couples generative AI models — including the Origin-1 antibody foundation model — with a 77,000+ sq ft wet lab running proprietary SoluPro and ACE Assay technologies, screening millions of antibody sequence variants per cycle. The data flywheel between in silico design and high-throughput wet lab validation completes in as little as six weeks and can advance from target identification to development candidate in roughly 14 months. Absci''s internal pipeline includes ABS-101, an anti-TL1A antibody for inflammatory bowel disease now in Phase 1; ABS-201, a novel anti-PRLR antibody for androgenetic alopecia in the Phase 1/2a HEADLINE trial; and ABS-301, a first-in-class AI-discovered oncology antibody. Strategic partnerships span AstraZeneca, Merck, Almirall,
  Twist Bioscience, NVIDIA, Owkin, Caltech, and the Gates Foundation. Absci''s commercial model is therapeutic development (internal pipeline plus partnered programs and royalties); there is no public developer API, SDK, or open-source release of the Origin-1 model or its drug creation platform.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/absci.png
layout: provider
modified: '2026-10-06'
name: Absci
nav: Providers
network: true
overview: 'Absci is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drug Discovery, Biotechnology, Generative AI, Antibody Design, and De Novo Antibody Generation.


  Absci''s developer surface includes YouTube channel and 15 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.63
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/absci/absci-2026-06-20T163329.png
security:
- kind: domain-security
  name: Absci Domain Security
  slug: absci-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: absci
tags:
- Drug Discovery
- Biotechnology
- Generative AI
- Antibody Design
- De Novo Antibody Generation
- AI for Biology
- Synthetic Biology
- Foundation Models
- Origin-1
- Integrated Drug Creation
- Therapeutics
- NASDAQ
website: https://www.absci.com
---
