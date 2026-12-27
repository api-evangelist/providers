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
- description: Job listings API (no public spec discovered)
  name: Stellenonline API
  slug: stellenonline-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stellenonline-de/llms/stellenonline-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellenonline-de-llms.txt
- group: other
  href: https://artifacts.apis.io/stellenonline-de/hosts/stellenonline-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellenonline-de-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stellenonline.de/privacy
- group: start
  title: ''
  type: Login
  url: https://www.stellenonline.de/social_auth/login/xing/?next=%2F
- group: company
  title: ''
  type: Blog
  url: https://www.stellenonline.de/blog/post/quereinstieg-in-die-it
- group: auth
  href: https://artifacts.apis.io/stellenonline-de/security/stellenonline-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellenonline-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellenonline.de/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or machine‑readable contract was found despite probing common spec locations.
  evidence:
  - status: 404
    url: https://www.stellenonline.de/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Stellenonline.de is a major German job board connecting job seekers with a wide range of employers across various industries. The platform offers a comprehensive list of current job listings, enables free job alerts, and provides tools for employers to post vacancies. It aims to simplify the job search process by aggregating opportunities and delivering them quickly and directly to users.
image: https://www.stellenonline.de/static/ston/images/stellenonline-logo-472x472.c9ac2248e063.png
layout: provider
modified: '2026-11-26'
name: stellenonline.de
nav: Providers
network: true
overview: 'stellenonline.de is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Board, Employment, Germany, Recruiting, and Careers.


  stellenonline.de''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 18.8
      score: 4.8
      weight: 0.15
    base: 10.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: stellenonline.de Domain Security
  slug: stellenonline-de-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stellenonline-de
tags:
- Job Board
- Employment
- Germany
- Recruiting
- Careers
website: https://stellenonline.de/
---
