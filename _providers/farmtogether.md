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
  href: https://artifacts.apis.io/farmtogether/hosts/farmtogether-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmtogether-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmtogether/vendors/farmtogether-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmtogether-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farmtogether.com/help/terms
- group: operate
  title: ''
  type: Support
  url: https://farmtogether.com/help/non-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmtogether.com/help/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://farmtogether.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://farmtogether.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://farmtogether.com/learn/blog
- group: auth
  href: https://artifacts.apis.io/farmtogether/security/farmtogether-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmtogether-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmtogether.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the API host.
  evidence:
  - status: 404
    url: https://api.farmtogether.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FarmTogether is an investment platform that allows individuals to invest in U.S. farmland, offering a way to add an uncorrelated real asset to a portfolio. The service provides access to agricultural real estate, enabling fractional ownership, diversified exposure, and the potential for long‑term stable returns through farmland leasing and production.
image: https://cdn-cms.farmtogether.com/assets/images/c0038410-ab17-40ed-ab9b-cfa0ca09971e.png
layout: provider
modified: '2026-12-01'
name: FarmTogether
nav: Providers
network: true
overview: 'FarmTogether is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment, Real Estate, and Agriculture.


  FarmTogether''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: FarmTogether Domain Security
  slug: farmtogether-domain-security
  summary_line: DMARC
slug: farmtogether
tags:
- Company
- Fintech
- Investment
- Real Estate
- Agriculture
website: https://farmtogether.com/
---
