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
  href: https://artifacts.apis.io/pandas-com-co/hosts/pandas-com-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pandas-com-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/pandas-com-co/vendors/pandas-com-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pandas-com-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pandas-com-co/security/pandas-com-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandas-com-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pandas.com.co/
coverage:
  checked: '2026-12-23'
  detail: pandas.com.co returns a single 'Servicio no disponible' page saying Pandas has paused operations, every other path 404s, and no docs, developer or API host exists.
  evidence:
  - status: 200
    url: https://pandas.com.co/
  - status: 404
    url: https://pandas.com.co/docs
  - status: 404
    url: https://pandas.com.co/llms.txt
  reason: defunct
  state: none
created: '2026-12-23'
description: Pandas (Bogota, Colombia) was a B2B e-commerce startup founded in 2022 that let Latin American micro and small businesses buy inventory directly from Asian manufacturers, cutting out importers and intermediaries; it raised a pre-seed round led by Third Kind Venture Capital with Partech participating. As of 2026-12-23 its website pandas.com.co shows only a 'Servicio no disponible' notice stating that Pandas has paused operations, with a contact address for urgent matters. No developer program, API documentation or machine-readable contract was found.
layout: provider
modified: '2026-12-23'
name: Pandas
nav: Providers
network: true
overview: Pandas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, B2B, Wholesale, and Small Business.
random_paper: 10
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pandas Domain Security
  slug: pandas-com-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pandas-com-co
tags:
- Company
- E-Commerce
- B2B
- Wholesale
- Small Business
- Colombia
- Latin America
website: https://pandas.com.co/
---
