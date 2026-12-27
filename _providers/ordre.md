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
- description: API documentation hosted at the Ordre Group website, describing their fashion technology platform APIs.
  name: Ordre API
  slug: ordre-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ordre/hosts/ordre-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ordre-hosts.yml
- group: other
  href: https://artifacts.apis.io/ordre/vendors/ordre-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ordre-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.theordregroup.com/press
- group: auth
  href: https://artifacts.apis.io/ordre/security/ordre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ordre.com
coverage:
  detail: 'Documentation pages are plain HTML without machine‑readable OpenAPI or other specs, and attempts to fetch common spec URLs returned 404 or redirects. evidence: - url: https://www.theordregroup.com/ status: 200 checked: 2026-12-17'
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: The ORDRE Group, founded in 2014, provides fashion technology solutions including B2B virtual showrooms (ORDRE.com), 360° imaging (ORB360˚), and product authentication via AI and Web3 (Authentique). It serves luxury brands such as Louis Vuitton, Gucci, and Balenciaga, offering digital product passports and virtual showroom platforms that enable retailers to showcase collections online. The company employs around 50 staff across Europe, North America, and Asia‑Pacific, and is backed by technology investors and financial institutions. Its mission is to innovate the business of fashion through digital tools, sustainable practices, and secure product authentication.
image: http://static1.squarespace.com/static/612c320df84fa71b1b31136b/t/6135f8a710e00a0ac7b917d1/1630927015887/DARK-horizontal-THE-ORDRE-GROUP-Logo-v2.jpeg?format=1500w
layout: provider
modified: '2026-12-17'
name: Ordre
nav: Providers
network: true
overview: Ordre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fashion, Technology, B2B, Virtual Showroom, and Authentication.
random_paper: 20
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ordre Domain Security
  slug: ordre-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ordre
tags:
- Fashion
- Technology
- B2B
- Virtual Showroom
- Authentication
website: https://ordre.com
---
