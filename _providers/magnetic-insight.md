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
  href: https://artifacts.apis.io/magnetic-insight/hosts/magnetic-insight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magnetic-insight-hosts.yml
- group: other
  href: https://artifacts.apis.io/magnetic-insight/vendors/magnetic-insight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magnetic-insight-vendors.yml
- group: auth
  href: https://artifacts.apis.io/magnetic-insight/security/magnetic-insight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnetic-insight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magneticinsight.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.magneticinsight.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Magnetic Insight is a pioneer and manufacturer of preclinical Magnetic Particle Imaging (MPI) systems for use with in vivo models, now transitioning into clinical applications. The company develops advanced imaging technologies to enable non‑radioactive tracer visualization over extended periods, supporting research and potential diagnostic use.
layout: provider
modified: '2026-12-15'
name: Magnetic Insight
nav: Providers
network: true
overview: Magnetic Insight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Magnetic Particle Imaging, Preclinical Imaging, Clinical Imaging, MPI Hardware, and Reagents.
random_paper: 3
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.65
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magnetic Insight Domain Security
  slug: magnetic-insight-domain-security
  summary_line: TLSv1.3
slug: magnetic-insight
tags:
- Magnetic Particle Imaging
- Preclinical Imaging
- Clinical Imaging
- MPI Hardware
- Reagents
- Software
website: https://www.magneticinsight.com/
---
