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
    agent_card: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mobile app API for tracking work‑related expenses, assets, WFH days and trips for Australian PAYG employees.
  name: Tax Tracker API
  slug: tax-tracker-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/taxtracker-au/well-known/taxtracker-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taxtracker-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/taxtracker-au/hosts/taxtracker-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxtracker-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/taxtracker-au/vendors/taxtracker-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taxtracker-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxtracker.au/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://taxtracker.au/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxtracker.au/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://taxtracker.au/blog
- group: auth
  href: https://artifacts.apis.io/taxtracker-au/security/taxtracker-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxtracker-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxtracker.au/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI or other machine‑readable contract discovered despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://taxtracker.au/openapi.json
  - status: 404
    url: https://taxtracker.au/openapi.yaml
  - status: 401
    url: https://taxtracker.au/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Aus Tax Tracker is an Australian native app designed for PAYG employees to track work‑related expenses, assets, WFH days and trips. Using AI‑powered receipt scanning, it helps users maximise their tax refunds by capturing deductions accurately and securely. The service offers a mobile‑first experience with upcoming Android support and integrates with popular accounting tools.
layout: provider
modified: '2026-11-25'
name: Aus Tax Tracker
nav: Providers
network: true
overview: 'Aus Tax Tracker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, Australian, Mobile App, and Artificial Intelligence.


  Aus Tax Tracker''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aus Tax Tracker Domain Security
  slug: taxtracker-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taxtracker-au
tags:
- Finance
- Tax
- Australian
- Mobile App
- Artificial Intelligence
website: https://taxtracker.au/
---
