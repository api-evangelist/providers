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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/novocuff/llms/novocuff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novocuff-llms.txt
- group: agent
  href: https://artifacts.apis.io/novocuff/well-known/novocuff-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novocuff-well-known.yml
- group: other
  href: https://artifacts.apis.io/novocuff/hosts/novocuff-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novocuff-hosts.yml
- group: other
  href: https://artifacts.apis.io/novocuff/vendors/novocuff-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novocuff-vendors.yml
- group: auth
  href: https://artifacts.apis.io/novocuff/security/novocuff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novocuff-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novocuff.com/
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.novocuff.com/openapi.json
  - status: 429
    url: https://www.novocuff.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Novocuff, Inc. is a medical device company dedicated to improving outcomes for pregnancies affected by preterm prelabor rupture of membranes (PPROM) or cervical shortening. Founded in 2021 after personal experience with premature birth, the company develops the Novocuff Cervical Control System™ to support mothers and babies, providing a non-invasive solution to manage cervical length and reduce preterm birth risks. The team combines engineering and maternal health expertise to bring innovative technologies to the market, aiming to improve maternal and neonatal health worldwide.
layout: provider
modified: '2026-12-17'
name: Novocuff
nav: Providers
network: true
overview: Novocuff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Technology, Pregnancy, Medical Devices, Health, and Innovation.
random_paper: 30
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 7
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
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novocuff Domain Security
  slug: novocuff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novocuff
tags:
- Medical Technology
- Pregnancy
- Medical Devices
- Health
- Innovation
website: https://www.novocuff.com/
---
