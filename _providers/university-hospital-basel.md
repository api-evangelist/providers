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
- group: other
  href: https://artifacts.apis.io/university-hospital-basel/hosts/university-hospital-basel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/university-hospital-basel-hosts.yml
- group: auth
  href: https://artifacts.apis.io/university-hospital-basel/security/university-hospital-basel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-hospital-basel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unispital-basel.ch
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.unispital-basel.ch/mcp
  - status: 200
    url: https://www.unispital-basel.ch
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: University Hospital Basel (Universitätsspital Basel) is a leading academic medical center in Basel, Switzerland, providing patient care, research, and education across multiple specialized clinics and institutes. It operates as part of the University of Basel, offering a wide range of medical services, advanced treatments, and clinical trials, while collaborating with academic partners and industry to advance healthcare.
layout: provider
modified: '2026-12-25'
name: University Hospital Basel
nav: Providers
network: true
overview: University Hospital Basel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Hospitals, Switzerland, and Academic.
random_paper: 39
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  name: University Hospital Basel Domain Security
  slug: university-hospital-basel-domain-security
  summary_line: TLSv1.3 · HSTS
slug: university-hospital-basel
tags:
- Company
- Healthcare
- Hospitals
- Switzerland
- Academic
- Research
website: https://www.unispital-basel.ch
---
