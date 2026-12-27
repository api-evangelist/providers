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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/rosebud-biosciences/hosts/rosebud-biosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rosebud-biosciences-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rosebud-biosciences/security/rosebud-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rosebud-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rosebudbiosci.com/
coverage:
  checked: '2026-12-23'
  detail: Rosebud Biosciences is a preclinical organoid drug-discovery biotech whose only web presence is a single-page Framer site (rosebudbiosci.com) with a contact form and pharma-partnership pitch; no docs, API host, llms.txt, contract or developer program exists.
  evidence:
  - status: 200
    url: https://rosebudbiosci.com/
  - status: 404
    url: https://rosebudbiosci.com/docs
  - status: 404
    url: https://rosebudbiosci.com/llms.txt
  - status: 404
    url: https://rosebudbiosci.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Rosebud Biosciences Inc. is an early-stage, Y Combinator-backed startup developing therapies for rare genetic diseases in children. It models human development with micropatterned 2.5D organoids derived from patient-specific human induced pluripotent stem cells (hiPSCs) carrying the child's mutation, longitudinally images them with brightfield microscopy, and screens drugs at scale using robotics and machine learning across cardiac, hepatic, neural and kidney organoid models. It seeks pharma partners for its mutation-specific organoid platform and publishes no public developer API.
image: https://framerusercontent.com/assets/FbsJYqrR5bdqjb6BNwTOkQIr4.png
layout: provider
modified: '2026-12-23'
name: Rosebud Biosciences
nav: Providers
network: true
overview: Rosebud Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Organoids, and Rare Disease.
random_paper: 0
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rosebud Biosciences Domain Security
  slug: rosebud-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: rosebud-biosciences
tags:
- Company
- Biotechnology
- Drug Discovery
- Organoids
- Rare Disease
- Stem Cells
- Healthcare
website: https://rosebudbiosci.com/
---
