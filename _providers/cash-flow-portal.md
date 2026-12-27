---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cash-flow-portal/plans/cash-flow-portal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cash-flow-portal-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cash-flow-portal/well-known/cash-flow-portal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cash-flow-portal-well-known.yml
- group: other
  href: https://artifacts.apis.io/cash-flow-portal/hosts/cash-flow-portal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cash-flow-portal-hosts.yml
- group: other
  href: https://artifacts.apis.io/cash-flow-portal/vendors/cash-flow-portal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cash-flow-portal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cashflowportal.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.cashflowportal.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cashflowportal.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cashflowportal.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.cashflowportal.com/accounts/login
- group: company
  title: ''
  type: Blog
  url: https://www.cashflowportal.com/blog
- group: auth
  href: https://artifacts.apis.io/cash-flow-portal/security/cash-flow-portal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cash-flow-portal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cashflowportal.com/
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.cashflowportal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cash Flow Portal provides real‑estate investment management and fund administration software that streamlines capital raising, accounting, and property management in a single unified platform. It enables investors and managers to accelerate fundraising, track portfolio performance, and automate back‑office operations, delivering transparency and efficiency for real‑estate funds and projects.
layout: provider
modified: '2026-12-13'
name: Cash Flow Portal
nav: Providers
network: true
overview: 'Cash Flow Portal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Investment, Fund Management, and Software-as-a-Service.


  Cash Flow Portal''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Cash Flow Portal Plans Pricing
  plan_count: 1
  slug: cash-flow-portal-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 15.1
      score: 19.9
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cash Flow Portal Domain Security
  slug: cash-flow-portal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cash-flow-portal
tags:
- Company
- Real Estate
- Investment
- Fund Management
- Software-as-a-Service
- Fintech
website: https://www.cashflowportal.com/
---
