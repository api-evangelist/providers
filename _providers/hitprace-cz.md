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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hitprace-cz/llms/hitprace-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hitprace-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/hitprace-cz/well-known/hitprace-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hitprace-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/hitprace-cz/hosts/hitprace-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hitprace-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/hitprace-cz/vendors/hitprace-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hitprace-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hitprace-cz/security/hitprace-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hitprace-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hitprace.cz/
coverage:
  checked: '2026-11-11'
  detail: The provider's documentation page https://www.hitprace.cz/api returns HTML with no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.hitprace.cz/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: TRAFFIC DRIVER s.r.o. operates HitPrace.cz, a Czech job portal offering daily updated job and internship listings from various employers, agencies and companies. It provides searchable offers, favorite listings, candidate profiles, and a magazine section, targeting job seekers across the Czech Republic. The platform integrates with multiple job boards and offers tools for employers to post vacancies and manage applications.
image: https://www.hitprace.cz/img/hitprace_logo_ctverec_w282.png
layout: provider
modified: '2026-11-11'
name: TRAFFIC DRIVER s.r.o.
nav: Providers
network: true
overview: TRAFFIC DRIVER s.r.o. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Portal, Czech Republic, Employment, Careers, and Technology.
random_paper: 34
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 18.8
      score: 1.1
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.95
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
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hitprace-cz/hitprace-cz-2026-12-08T214802.png
security:
- kind: domain-security
  name: TRAFFIC DRIVER s.r.o. Domain Security
  slug: hitprace-cz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hitprace-cz
tags:
- Job Portal
- Czech Republic
- Employment
- Careers
- Technology
website: https://hitprace.cz/
---
