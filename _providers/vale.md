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
  href: https://artifacts.apis.io/vale/hosts/vale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vale-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://vale.com/leadership
- group: auth
  href: https://artifacts.apis.io/vale/security/vale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vale.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vale.com/privacy-at-vale
coverage:
  checked: '2026-11-27'
  detail: The provider's website and API host return 404 for standard OpenAPI discovery paths, and no documentation host is identified.
  evidence:
  - status: 0
    url: https://api.vale.com/openapi.json
  - status: 404
    url: https://vale.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vale is a global mining, logistics and energy company focused on sustainable development. It connects high‑quality ore extraction to transportation via railways and ports, delivering to distribution centers while improving lives and shaping the future through innovative infrastructure and technology solutions.
image: https://vale.com/documents/44618/9988240/Logotipo_Vale.svg.png/f4c0e958-ae3d-2133-68ff-5defa86d0b27?version=1.0&t=1761247930630&imagePreview=1
layout: provider
modified: '2026-11-27'
name: Vale
nav: Providers
network: true
overview: Vale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Logistics, Energy, and Sustainability.
random_paper: 24
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vale Domain Security
  slug: vale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vale
tags:
- Company
- Mining
- Logistics
- Energy
- Sustainability
- Infrastructure
website: https://vale.com/
---
