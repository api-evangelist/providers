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
    agent_card: conformant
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getlawed-co-za/llms/getlawed-co-za-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlawed-co-za-llms.txt
- group: other
  href: https://artifacts.apis.io/getlawed-co-za/a2a/getlawed-co-za-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getlawed-co-za-a2a.yml
- group: other
  href: https://artifacts.apis.io/getlawed-co-za/hosts/getlawed-co-za-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlawed-co-za-hosts.yml
- group: auth
  href: https://artifacts.apis.io/getlawed-co-za/security/getlawed-co-za-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlawed-co-za-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlawed.co.za/
- group: other
  title: ''
  type: SignIn
  url: https://getlawed.co.za/login.html
coverage:
  checked: '2026-11-10'
  detail: No public API documentation or machine‑readable contract was found; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://getlawed.co.za/api
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: GetLawED provides practice management software for South African law firms, offering features such as matter tracking, court diary, trust accounting, fee management, and AI‑powered legal research that checks citations. Plans start at R299 per month, targeting firms seeking integrated, cloud‑based solutions.
image: https://assets.getkonnekted.com/brand_assets/original/GetLawED/GetLawED_logo_transparent.png
layout: provider
modified: '2026-11-09'
name: GetLawED
nav: Providers
network: true
overview: GetLawED is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Software-as-a-Service, Law Firm Software, South Africa, and Practice Management.
random_paper: 4
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getlawed-co-za/getlawed-co-za-2026-12-08T212112.png
security:
- kind: domain-security
  name: GetLawED Domain Security
  slug: getlawed-co-za-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getlawed-co-za
tags:
- Legal Tech
- Software-as-a-Service
- Law Firm Software
- South Africa
- Practice Management
website: https://getlawed.co.za/
---
