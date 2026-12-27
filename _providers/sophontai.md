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
  href: https://artifacts.apis.io/sophontai/security/sophontai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sophontai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sophont.med/
- group: company
  title: ''
  type: Blog
  url: https://sophont.med/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SophontAI
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/sophont
- group: company
  title: ''
  type: Careers
  url: https://sophont.med/hiring/
- group: company
  title: ''
  type: Partner
  url: https://sophont.med/partner/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sophontai
created: '2026-07-17'
description: Sophont is a frontier medical AI lab (est. 2025) building open, universal, multimodal foundation models for medicine, working toward open medical superintelligence for clinicians. Its open-weight models are evaluated publicly and built with the research community (in collaboration with MedARC), spanning computational pathology (OpenMidnight and the nanopath challenge), functional MRI (CortexMAE), fMRI vision decoding (Brainmarks), and clinical-text benchmarks (Medmarks). Sophont aims to unify every modality of patient data (clinical notes, labs, imaging, pathology, physiological signals, genomics, medications, and demographics) into a single model of patient state to model disease trajectory, predict intervention response, and accelerate biomedical research. Backed by Kindred Ventures. Enrichment note (2026-07-21) — Sophont is a research lab that publishes open model weights, benchmarks, and papers; it does not currently expose a public developer API, OpenAPI, SDK, or docs portal.
image: https://sophont.med/assets/generated/hero-medical-ai-bg.webp
layout: provider
modified: '2026-07-21'
name: Sophont
nav: Providers
network: true
overview: 'Sophont is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Healthcare, and Medical Imaging.


  Sophont''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.34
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
    operational_transparency: 4.8
  previous_composite: 4.3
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
screenshot: https://apis.io/screenshots/sophontai/sophontai-2026-09-02T160231.png
security:
- kind: domain-security
  name: Sophont Domain Security
  slug: sophontai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sophontai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Healthcare
- Medical Imaging
- Foundation Models
- Open Source
- Research
website: https://sophont.med/
---
