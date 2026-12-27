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
  href: https://artifacts.apis.io/midiagnostics/hosts/midiagnostics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/midiagnostics-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://midiagnostics.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://midiagnostics.com/category/news/
- group: docs
  title: ''
  type: Documentation
  url: https://help.midiagnostics.com/
- group: auth
  href: https://artifacts.apis.io/midiagnostics/security/midiagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midiagnostics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midiagnostics.com
coverage:
  checked: '2026-12-16'
  detail: Midiagnostics provides diagnostic hardware and does not expose a public API.
  evidence:
  - status: 0
    url: https://api.midiagnostics.com
  reason: tenant-only
  state: none
created: '2026-12-16'
description: miDiagnostics develops molecular diagnostic tests and a nanoFluidic Processor platform for rapid, high‑precision testing of viral infections and other diseases. Based in Leuven, Belgium, the company focuses on fast, reliable results for healthcare professionals, offering products for viral meningitis, encephalitis, respiratory infections and more. It holds FDA 510(k) clearance for HSV‑1&2 tests and aims to improve outbreak management in settings like nursing homes.
image: https://midiagnostics.com/wp-content/uploads/2025/03/pexels-taryn-elliott-3889794-scaled-e1742206964966.jpg
layout: provider
modified: '2026-12-16'
name: Midiagnostics
nav: Providers
network: true
overview: 'Midiagnostics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Molecular Diagnostics, Healthcare, Point of Care, and Silicon Chip.


  Midiagnostics'' developer surface includes documentation and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.36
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Midiagnostics Domain Security
  slug: midiagnostics-domain-security
  summary_line: TLSv1.3
slug: midiagnostics
tags:
- Diagnostics
- Molecular Diagnostics
- Healthcare
- Point of Care
- Silicon Chip
- PCR
website: https://midiagnostics.com
---
