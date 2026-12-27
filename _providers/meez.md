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
  href: https://artifacts.apis.io/meez/hosts/meez-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meez-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meez.io/page/cgu
- group: start
  title: ''
  type: Login
  url: https://meez.io/web/login
- group: company
  title: ''
  type: Blog
  url: http://meez.io/blog
- group: auth
  href: https://artifacts.apis.io/meez/security/meez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meez-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meez.io
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.meez.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Meezio is a French digital solutions company offering custom software development, business process automation, and consulting services. It helps enterprises increase profitability, streamline operations, and improve decision‑making through tailored applications and digital tools. The firm emphasizes rapid deployment, integration with existing systems, and support for unique business needs, positioning itself as a partner for digital transformation.
layout: provider
modified: '2026-12-15'
name: Meezio
nav: Providers
network: true
overview: 'Meezio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include French, Software Development, Digital Transformation, and Consulting.


  Meezio''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 7.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meezio Domain Security
  slug: meez-domain-security
  summary_line: TLSv1.2
slug: meez
tags:
- French
- Software Development
- Digital Transformation
- Consulting
website: https://meez.io
---
