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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/insilico-medicine/security/insilico-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insilico-medicine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insilico.com
- group: other
  title: ''
  type: Platform
  url: https://pharma.ai
- group: other
  title: ''
  type: Pipeline
  url: https://insilico.com/pipeline
- group: other
  title: ''
  type: Products
  url: https://insilico.com/platform
- group: other
  title: ''
  type: Publications
  url: https://insilico.com/publications
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.insilico.com
- group: company
  title: ''
  type: Newsroom
  url: https://insilico.com/news
- group: company
  title: ''
  type: Blog
  url: https://insilico.com/blog
- group: company
  title: ''
  type: Careers
  url: https://insilico.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/insilicomedicine
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/insilico-medicine
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/InSilicoMeds
- group: operate
  title: ''
  type: Contact
  url: https://insilico.com/contact
created: '2026-05-23'
description: Insilico Medicine is a clinical-stage biotechnology company applying generative AI and robotic automation to drug discovery and development. Its Pharma.AI software suite includes PandaOmics (target discovery from multi-omics data), Chemistry42 (generative chemistry with retrosynthesis, property prediction, and ADMET), Generative Biologics, inClinico (clinical trial outcome prediction), Science42 DORA (research assistant), Nach01, and PreciousGPT-family models for life sciences. The company runs its own therapeutic pipeline spanning oncology, fibrosis, and inflammation, with programs targeting TNIK, USP1, QPCTL, PHD, MAT2A, TEAD, ENPP1, KAT6 and others through Phase II. Insilico monetizes through Pharma.AI software licensing, partnerships with major pharmaceutical companies, and progression of its in-house assets. Pharma.AI tools are commercial SaaS products accessed via web UI; the company publishes open-source research code on GitHub (GENTRL, fcd_torch, BiAAE, DD-VAE, DORA)
  but does not expose a public commercial API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/insilico-medicine.png
layout: provider
modified: '2026-05-23'
name: Insilico Medicine
nav: Providers
network: true
overview: 'Insilico Medicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drug Discovery, Biotechnology, Pharmaceuticals, Generative AI, and Generative Chemistry.


  Insilico Medicine''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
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
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insilico-medicine/insilico-medicine-2026-06-20T183403.png
security:
- kind: domain-security
  name: Insilico Medicine Domain Security
  slug: insilico-medicine-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insilico-medicine
tags:
- Drug Discovery
- Biotechnology
- Pharmaceuticals
- Generative AI
- Generative Chemistry
- Target Discovery
- Multiomics
- Aging
- Longevity
- Clinical Trials
- ADMET
- Retrosynthesis
- Pharma AI
- Chemistry42
- Panda Omics
website: https://insilico.com
---
