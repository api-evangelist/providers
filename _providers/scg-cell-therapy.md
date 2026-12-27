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
  href: https://artifacts.apis.io/scg-cell-therapy/security/scg-cell-therapy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scg-cell-therapy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scgcell.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://sg.linkedin.com/company/scgcell
- group: agent
  href: https://artifacts.apis.io/scg-cell-therapy/llms/scg-cell-therapy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scg-cell-therapy-llms.txt
coverage:
  checked: '2026-08-26'
  detail: SCG Cell Therapy is a clinical-stage TCR-T cell therapy developer whose only web property is an Alibaba Cloud site-builder marketing site; there is no developer portal, no api./developer./docs. subdomain resolves in DNS, and no GitHub organization exists under any spelling of the company name.
  evidence:
  - status: 200
    url: https://www.scgcell.com/
  - status: 404
    url: https://www.scgcell.com/openapi.json
  - status: 404
    url: https://www.scgcell.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/scgcell
  - status: 429
    url: https://www.scgcell.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: SCG Cell Therapy Pte. Ltd. is a clinical-stage biotechnology company headquartered in Singapore, with operations across Singapore, China and Germany, developing novel immunotherapies for infectious diseases and the cancers they cause. The company targets the most common cancer-causing infections — Helicobacter pylori, human papillomavirus (HPV), hepatitis B virus (HBV) and Epstein-Barr virus (EBV) — and is advancing a pipeline of TCR-engineered T cell therapies, antibodies and therapeutic vaccines built on its proprietary GianTCR platform. Lead programs include SCG101, a first-in-class autologous HBV-specific TCR-T therapy targeting hepatitis B surface antigen in HBV-related hepatocellular carcinoma, and SCG142, a next-generation HPV E7-specific TCR-T therapy for HPV-associated solid tumors that received FDA IND clearance. SCG covers the full value chain from drug discovery and manufacturing through clinical development and commercialization. It is a therapeutics developer,
  not a software vendor, and publishes no public API, developer portal or machine-readable contract.
layout: provider
modified: '2026-08-26'
name: SCG Cell Therapy
nav: Providers
network: true
overview: SCG Cell Therapy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Therapy, Immunotherapy, Oncology, and Infectious Diseases.
random_paper: 28
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scg-cell-therapy/scg-cell-therapy-2026-09-02T154524.png
security:
- kind: domain-security
  name: SCG Cell Therapy Domain Security
  slug: scg-cell-therapy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scg-cell-therapy
tags:
- Biotechnology
- Cell Therapy
- Immunotherapy
- Oncology
- Infectious Diseases
- Clinical Trials
- Life Sciences
- Healthcare
- Pharmaceuticals
- Singapore
website: https://www.scgcell.com/
---
