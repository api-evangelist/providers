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
  href: https://artifacts.apis.io/auraaero/hosts/auraaero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auraaero-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aura.aero/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aura.aero/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://aura.aero/news/
- group: auth
  href: https://artifacts.apis.io/auraaero/security/auraaero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auraaero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aura.aero
- group: commercial
  href: https://artifacts.apis.io/auraaero/terms/auraaero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auraaero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auraaero/privacy/auraaero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auraaero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auraaero/eligibility/auraaero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auraaero-eligibility.yml
coverage:
  checked: 2026-09-26
  detail: No public developer program or API documentation is available on aura.aero.
  evidence:
  - status: 200
    url: https://aura.aero
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: 'Auraaero is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://aura.aero/wp-content/uploads/2022/12/Aura-Ranger-EVTOL-11-scaled.jpg
layout: provider
modified: '2026-09-26'
name: Auraaero
nav: Providers
network: true
overview: Auraaero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include eVTOL, Aircraft, Hybrid EVTOL, Ultra‑Long Range, and Batteries.
random_paper: 8
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auraaero/auraaero-2026-10-11T100841.png
security:
- kind: domain-security
  name: Auraaero Domain Security
  slug: auraaero-domain-security
  summary_line: TLSv1.3
slug: auraaero
tags:
- eVTOL
- Aircraft
- Hybrid EVTOL
- Ultra‑Long Range
- Batteries
- Powercell
- Aviation
website: https://aura.aero
---
