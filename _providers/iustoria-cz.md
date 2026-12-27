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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/iustoria-cz/llms/iustoria-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iustoria-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/iustoria-cz/well-known/iustoria-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iustoria-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/iustoria-cz/hosts/iustoria-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iustoria-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/iustoria-cz/vendors/iustoria-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iustoria-cz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iustoria.cz/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iustoria.cz/en/privacy/
- group: other
  title: ''
  type: Leadership
  url: https://www.iustoria.cz/en/team/
- group: company
  title: ''
  type: Blog
  url: https://www.iustoria.cz/blog/
- group: auth
  href: https://artifacts.apis.io/iustoria-cz/security/iustoria-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iustoria-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iustoria.cz/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only MCP endpoint returned 405.
  evidence:
  - status: 405
    url: https://www.iustoria.cz/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IUSTORIA is a Czech law firm based in Brno offering comprehensive legal services including dispute resolution, contract drafting, corporate compliance, real estate transactions, and specialized advisory for businesses and individuals. The firm emphasizes transparent communication, modern legal technology, and personalized support across civil, commercial, labor, and intellectual property law.
image: https://www.iustoria.cz/img/og/home.png
layout: provider
modified: '2026-11-12'
name: IUSTORIA
nav: Providers
network: true
overview: 'IUSTORIA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Law, Legal Services, Czech Republic, Brno, and Business Law.


  IUSTORIA''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iustoria-cz/iustoria-cz-2026-12-08T221438.png
security:
- kind: domain-security
  name: IUSTORIA Domain Security
  slug: iustoria-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: iustoria-cz
tags:
- Law
- Legal Services
- Czech Republic
- Brno
- Business Law
website: https://www.iustoria.cz/
---
