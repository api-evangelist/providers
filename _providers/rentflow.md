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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/rentflow/hosts/rentflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rentflow-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rentflow/security/rentflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentflow.com
- group: company
  title: ''
  type: Blog
  url: https://www.rentflow.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentflow.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rentflow.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://app.rentflow.com/onboarding/sign-up?plan=split
- group: start
  title: ''
  type: Login
  url: https://app.therentflow.com/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rentflow.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: RentFlow's Framer marketing site (www.rentflow.com, sitemap of 8 pages) and its app.rentflow.com tenant/landlord web app link to no developer docs, API reference or SDK, and no OpenAPI, GraphQL, MCP or agent card answered on api.rentflow.com, api.therentflow.com or the site hosts.
  evidence:
  - status: 200
    url: https://www.rentflow.com/sitemap.xml
  - status: 200
    url: https://www.rentflow.com/for-commercial-tenants/for-properties
  - status: 404
    url: https://www.rentflow.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: RentFlow is a Y Combinator-backed rent-financing company for commercial real estate. It pays a commercial tenant's rent to the landlord upfront on the 1st of the month and lets the tenant repay in smaller weekly or custom installments (a 'rent now, pay later' split-rent plan), reports on-time payments to build business credit, and offers owners and operators guaranteed on-time rent at no cost to them. RentFlow publishes no public API, developer documentation or SDK; its product is a web app for tenants and landlords.
image: https://framerusercontent.com/images/Cb0Wvjc10qovG0XAaaRK5s5Fuw.png
layout: provider
modified: '2026-12-23'
name: RentFlow
nav: Providers
network: true
overview: 'RentFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Rent Payments, Flexible Payments, Commercial Real Estate, Financing, and Fintech.


  RentFlow''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RentFlow Domain Security
  slug: rentflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rentflow
tags:
- Rent Payments
- Flexible Payments
- Commercial Real Estate
- Financing
- Fintech
- Company
website: https://www.rentflow.com
---
