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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API information not publicly documented; no machine‑readable contract discovered.
  name: Stramsen Biotech API
  slug: stramsen-biotech-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stramsenbiotech/llms/stramsenbiotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stramsenbiotech-llms.txt
- group: agent
  href: https://artifacts.apis.io/stramsenbiotech/well-known/stramsenbiotech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stramsenbiotech-well-known.yml
- group: other
  href: https://artifacts.apis.io/stramsenbiotech/hosts/stramsenbiotech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stramsenbiotech-hosts.yml
- group: other
  href: https://artifacts.apis.io/stramsenbiotech/vendors/stramsenbiotech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stramsenbiotech-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.stramsenbiotech.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.stramsenbiotech.com/team
- group: auth
  href: https://artifacts.apis.io/stramsenbiotech/security/stramsenbiotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stramsenbiotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stramsenbiotech.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.stramsenbiotech.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Stramsen Biotech is a Houston‑based biotech company focused on developing plant‑based pharmaceuticals. Their vision is to become a global leader in plant‑derived medicines, advancing treatments for wound healing, prostate cancer, oncology, and cardiovascular diseases. The company operates a pipeline of multiple SBX‑named therapeutic assets, collaborates with partners such as Nvidia, and provides detailed information on FDA status, clinical trials, and investment opportunities through their website.
layout: provider
modified: '2026-12-22'
name: Stramsen Biotech
nav: Providers
network: true
overview: Stramsen Biotech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Plant-Based, Pharmaceuticals, and Houston.
random_paper: 11
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 7.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stramsen Biotech Domain Security
  slug: stramsenbiotech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: stramsenbiotech
tags:
- Company
- Biotechnology
- Plant-Based
- Pharmaceuticals
- Houston
website: https://www.stramsenbiotech.com
---
