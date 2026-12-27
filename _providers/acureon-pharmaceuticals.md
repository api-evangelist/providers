---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
coverage:
  checked: '2026-09-06'
  detail: Acureon closed in 2008 after two years as a venture-backed specialty pharma startup, and its former domain acureonpharma.com was re-registered by an unrelated party in November 2022 and now returns a WordPress "medical loans" affiliate site, so there is no company-controlled host left to probe.
  evidence:
  - status: 200
    url: https://www.acureonpharma.com/
  - status: 404
    url: https://www.acureonpharma.com/.well-known/security.txt
  - status: 404
    url: https://www.acureonpharma.com/openapi.json
  - status: 200
    url: https://biopharmguy.com/company.php/Acureon%20Pharmaceuticals
  - status: 200
    url: https://data.sec.gov/submissions/CIK0001365869.json
  reason: defunct
  state: none
created: '2026-09-06'
description: 'Acureon Pharmaceuticals, Inc. was a private United States biopharmaceutical company founded in 2006 in the western suburbs of Philadelphia (Berwyn / Wayne, Pennsylvania), focused on specialty therapeutics intended to improve patient outcomes in the hospital areas of infectious disease, transplant and intensive care, by acquiring and commercializing novel and late-stage development drugs. It was backed by Domain Associates, New Enterprise Associates and Alta Partners. The company is defunct: it closed in 2008, filed nothing with the SEC after a single 2006 Form D (CIK 0001365869), and its former domain acureonpharma.com was re-registered by an unrelated party in November 2022 and now serves an unrelated medical-loan content site. Acureon published no API, developer program, SDK or machine-readable specification while it operated, and there is no first-party surface left to profile.'
layout: provider
modified: '2026-09-15'
name: Acureon Pharmaceuticals
nav: Providers
network: true
overview: Acureon Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Healthcare.
random_paper: 24
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 1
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 0.0
  provenance: null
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
slug: acureon-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Healthcare
- Defunct
---
