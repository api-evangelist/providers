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
- description: API surface referenced in documentation but no machine-readable contract found.
  name: BelozFi API
  slug: belozfi-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/belozfi/hosts/belozfi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/belozfi-hosts.yml
- group: other
  href: https://artifacts.apis.io/belozfi/vendors/belozfi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/belozfi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.belozfi.com.mx/terminos-y-condiciones
- group: company
  title: ''
  type: Blog
  url: https://www.belozfi.com.mx/blog
- group: auth
  href: https://artifacts.apis.io/belozfi/security/belozfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/belozfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.belozfi.com.mx/
coverage:
  checked: '2026-12-10'
  detail: Home page returns a JavaScript shell with no readable documentation, preventing contract discovery.
  evidence:
  - status: 200
    url: https://www.belozfi.com.mx/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: BelozFi is a Mexican fintech company offering digital, renewable credit lines and personal loans through its online platform. Customers can apply instantly, receive credit with 0% interest promotions, and manage repayments via a mobile-friendly interface. The service emphasizes quick approval, no‑paper processes, and automatic renewal of credit lines, targeting individuals seeking flexible financing in Mexico.
image: https://www.belozfi.com.mx/images/referrals-thumbnail.png
layout: provider
modified: '2026-12-10'
name: BelozFi
nav: Providers
network: true
overview: 'BelozFi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  BelozFi''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BelozFi Domain Security
  slug: belozfi-domain-security
  summary_line: TLSv1.3
slug: belozfi
tags:
- Company
website: https://www.belozfi.com.mx/
---
