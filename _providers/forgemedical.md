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
  href: https://artifacts.apis.io/forgemedical/hosts/forgemedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forgemedical-hosts.yml
- group: auth
  href: https://artifacts.apis.io/forgemedical/security/forgemedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forgemedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forgemedical.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s API host.
  evidence:
  - status: no-response
    url: https://api.forgemedical.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Forge Medical develops innovative hemostasis devices, including the VasoStat Hemostasis Device, aimed at improving surgical outcomes and reducing bleeding complications. The company focuses on medical technology solutions that enhance patient safety and streamline operative procedures. Their products integrate advanced materials and engineering to provide reliable, easy-to-use tools for clinicians in various surgical settings.
image: https://forgemedical.com/wp-content/uploads/2020/12/vasostat-logo.png
layout: provider
modified: '2026-12-01'
name: Forgemedical
nav: Providers
network: true
overview: Forgemedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical, Hemostasis, Devices, Surgery, and Healthcare.
random_paper: 10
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
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forgemedical/forgemedical-2026-12-08T210440.png
security:
- kind: domain-security
  name: Forgemedical Domain Security
  slug: forgemedical-domain-security
  summary_line: TLSv1.3 · HSTS
slug: forgemedical
tags:
- Medical
- Hemostasis
- Devices
- Surgery
- Healthcare
website: https://www.forgemedical.com
---
