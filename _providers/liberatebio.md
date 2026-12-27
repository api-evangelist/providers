---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.liberatebio.com/
- group: company
  title: ''
  type: About
  url: https://www.liberatebio.com/about-us
- group: other
  title: ''
  type: Platform
  url: https://www.liberatebio.com/platform
- group: operate
  title: ''
  type: Contact
  url: https://www.liberatebio.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liberate-bio/
- group: auth
  href: https://artifacts.apis.io/liberatebio/security/liberatebio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liberatebio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/liberatebio/llms/liberatebio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liberatebio-llms.txt
created: '2026-07-17'
description: Liberate Bio is a genetic medicine company developing in vivo cell therapies that reach cell populations beyond the liver, the long-standing limit of lipid nanoparticle delivery. Its RAPTOR discovery platform is a scalable in vivo screening system that identifies LNP delivery vehicles which work with existing biology to carry genetic payloads into immune cells in blood, bone marrow, and the spleen. Liberate Bio applies that delivery capability to in vivo CAR-M (chimeric antigen receptor macrophage) programs, reprogramming monocytes and macrophages to eliminate disease-driving cells without ex vivo manipulation, with programs in hematologic oncology and in autoimmune disease via depletion of pathogenic B-cell populations. Founded by Nessan Bermingham, Theresa M. Reineke, and Michael Mitchell, and led by CEO Shawn Davis and CSO Walter Strapps, the company raised $31M from Khosla Ventures in October 2025. It is pre-clinical and publishes no public API or developer surface.
image: https://cdn.prod.website-files.com/67e3bde7b915febd27c1c697/67eac222ce05837cb0310a11_Liberate%20Bio%20Logo%20Horizonta%20(White)%20Ver-2.png
layout: provider
modified: '2026-07-19'
name: Liberate Bio
nav: Providers
network: true
overview: Liberate Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genetic Medicine, Cell Therapy, and Oncology.
random_paper: 34
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liberatebio/liberatebio-2026-07-25T225023.png
security:
- kind: domain-security
  name: Liberate Bio Domain Security
  slug: liberatebio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liberatebio
tags:
- Company
- Biotechnology
- Genetic Medicine
- Cell Therapy
- Oncology
- Autoimmune Disease
- Drug Discovery
- Life Sciences
website: https://www.liberatebio.com/
---
