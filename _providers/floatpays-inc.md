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
- description: Employee benefits platform offering automated savings, earned wage access, pension‑backed home loans, rewards and financial wellness tools.
  name: Floatpays API
  slug: floatpays-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/floatpays-inc/hosts/floatpays-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/floatpays-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/floatpays-inc/vendors/floatpays-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/floatpays-inc-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.floatpays.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.floatpays.com/blog
- group: auth
  href: https://artifacts.apis.io/floatpays-inc/security/floatpays-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floatpays-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.floatpays.com
coverage:
  checked: '2026-12-16'
  detail: No public API specifications or developer portal were found on Floatpays website.
  evidence:
  - status: 404
    url: https://api.floatpays.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Floatpays Inc provides a comprehensive employee benefits platform that combines automated savings, earned wage access, pension‑backed home loans, rewards, and financial wellness tools into a single integrated solution. Designed for employers in South Africa and beyond, the service aims to empower employees to manage their finances, improve financial literacy, and access essential benefits at zero cost to the employer. Floatpays partners with leading financial institutions and offers a secure, regulatory‑compliant platform that supports seamless communication, robust reporting, and customizable employee engagement features.
image: https://cdn.prod.website-files.com/66e00892fb9cc89676ca4afb/67076329835e0a3042dc78b5_OPEN-GRAPH-1%201%202.png
layout: provider
modified: '2026-12-16'
name: Floatpays Inc
nav: Providers
network: true
overview: 'Floatpays Inc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Financial Wellness, Software-as-a-Service, and South Africa.


  Floatpays Inc''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 18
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
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.37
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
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
  name: Floatpays Inc Domain Security
  slug: floatpays-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: floatpays-inc
tags:
- Company
- Employee Benefits
- Financial Wellness
- Software-as-a-Service
- South Africa
website: https://www.floatpays.com
---
