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
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/differentiated-therapeutics/llms/differentiated-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/differentiated-therapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/differentiated-therapeutics/hosts/differentiated-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/differentiated-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/differentiated-therapeutics/vendors/differentiated-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/differentiated-therapeutics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.dxtherapeutics.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dx-tx
- group: company
  title: ''
  type: Blog
  url: https://www.dxtherapeutics.com/blog
- group: auth
  href: https://artifacts.apis.io/differentiated-therapeutics/security/differentiated-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/differentiated-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dxtherapeutics.com
coverage:
  checked: '2026-10-23'
  detail: No OpenAPI or other machine‑readable contract found; attempts at /openapi.json on API and website hosts returned 000 and 403.
  evidence:
  - status: 0
    url: https://api.dxtherapeutics.com/openapi.json
  - status: 403
    url: https://www.dxtherapeutics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: Differentiated Therapeutics (dx/tx) is a protein degradation company focused on discovering and developing transformative therapies using targeted protein degradation. It operates an end‑to‑end discovery engine combining biophysics, chemoproteomics, molecular simulation, AI and automation to map and design novel protein degraders, aiming to eliminate genetically defined disease drivers.
image: https://static.wixstatic.com/media/83016c_732ad19aaa434fe1bd635140c4d41046%7Emv2.png/v1/fit/w_2500,h_1330,al_c/83016c_732ad19aaa434fe1bd635140c4d41046%7Emv2.png
layout: provider
modified: '2026-10-23'
name: Differentiated Therapeutics
nav: Providers
network: true
overview: 'Differentiated Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Therapeutics, Protein Degradation, Drug Discovery, Artificial Intelligence, and Biophysics.


  Differentiated Therapeutics'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/differentiated-therapeutics/differentiated-therapeutics-2026-11-03T130647.png
security:
- kind: domain-security
  name: Differentiated Therapeutics Domain Security
  slug: differentiated-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: differentiated-therapeutics
tags:
- Therapeutics
- Protein Degradation
- Drug Discovery
- Artificial Intelligence
- Biophysics
- chemoproteomics
- Molecular Simulation
website: https://www.dxtherapeutics.com
---
