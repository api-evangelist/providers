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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/circumvent/llms/circumvent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/circumvent-llms.txt
- group: agent
  href: https://artifacts.apis.io/circumvent/well-known/circumvent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/circumvent-well-known.yml
- group: other
  href: https://artifacts.apis.io/circumvent/hosts/circumvent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circumvent-hosts.yml
- group: other
  href: https://artifacts.apis.io/circumvent/vendors/circumvent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circumvent-vendors.yml
- group: auth
  href: https://artifacts.apis.io/circumvent/security/circumvent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circumvent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.circumventpharmaceuticals.com/
coverage:
  checked: '2026-12-14'
  detail: The provider's website offers only static HTML with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.circumventpharmaceuticals.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Circumvent Pharmaceuticals develops precision medicines targeting neurodegenerative diseases, focusing on rare conditions such as Batten Disease. Founded to accelerate disease-modifying treatments, the company combines advanced scientific research with clinical development to address unmet medical needs in neurology.
layout: provider
modified: '2026-12-14'
name: Circumvent Pharmaceuticals
nav: Providers
network: true
overview: Circumvent Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, Neurology, Rare Disease, and Precision Medicine.
random_paper: 8
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 8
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
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Circumvent Pharmaceuticals Domain Security
  slug: circumvent-domain-security
  summary_line: TLSv1.3 · HSTS
slug: circumvent
tags:
- Biotechnology
- Pharmaceuticals
- Neurology
- Rare Disease
- Precision Medicine
website: https://www.circumventpharmaceuticals.com/
---
