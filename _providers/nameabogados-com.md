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
api_count: 1
apis:
- description: Public API information not publicly documented.
  name: Name Abogados API
  slug: name-abogados-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nameabogados-com/llms/nameabogados-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nameabogados-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nameabogados-com/hosts/nameabogados-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nameabogados-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nameabogados-com/vendors/nameabogados-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nameabogados-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nameabogados.com/privacidad/
- group: auth
  href: https://artifacts.apis.io/nameabogados-com/security/nameabogados-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nameabogados-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nameabogados.com/
coverage:
  checked: '2026-11-19'
  detail: No public API documentation or machine-readable contract is available.
  evidence:
  - status: error
    url: https://api.nameabogados.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Name Abogados is a Colombian law firm specializing in public law, state contracting, administrative litigation, and regulatory matters. The firm offers strategic legal advice, contract structuring, dispute resolution, and compliance services for public entities, private contractors, and stakeholders interacting with the Colombian state. With over 15 years of experience, the team combines technical precision and deep institutional knowledge to support complex public procurement and administrative processes.
image: https://www.nameabogados.com/assets/social/name-abogados-og.jpg
layout: provider
modified: '2026-11-19'
name: Name Abogados
nav: Providers
network: true
overview: Name Abogados is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Law, Public Law, Contracting, Litigation, and Colombia.
random_paper: 13
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Name Abogados Domain Security
  slug: nameabogados-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nameabogados-com
tags:
- Law
- Public Law
- Contracting
- Litigation
- Colombia
website: https://nameabogados.com/
---
