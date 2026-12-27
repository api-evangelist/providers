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
  href: https://artifacts.apis.io/office-of-government-ethics/security/office-of-government-ethics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/office-of-government-ethics-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/office-of-government-ethics
- group: company
  title: ''
  type: Website
  url: https://www.oge.gov/
created: '2024-12-03'
description: The Office of Government Ethics (OGE) is an independent agency within the federal government that oversees the behavior and ethics of executive branch employees. The OGE provides guidance and advice on ethics laws and regulations to government officials, conducts ethics training programs, and reviews financial disclosure reports to ensure compliance with ethical standards. The office also works to prevent conflicts of interest and promote transparency and accountability in government operations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/office-of-government-ethics.png
layout: provider
modified: '2026-04-28'
name: Office of Government Ethics
nav: Providers
network: true
overview: Office of Government Ethics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Ethics, and Oversight.
random_paper: 21
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.6
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/office-of-government-ethics/office-of-government-ethics-2026-06-20T190635.png
security:
- kind: domain-security
  name: Office of Government Ethics Domain Security
  slug: office-of-government-ethics-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: office-of-government-ethics
tags:
- Federal Government
- Ethics
- Oversight
website: https://www.oge.gov/
---
