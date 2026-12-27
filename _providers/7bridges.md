---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
- description: API for 7bridges platform (access requires login).
  name: 7bridges API
  slug: 7bridges-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/7bridges/hosts/7bridges-hosts.yml
  title: ''
  type: Hosts
  url: hosts/7bridges-hosts.yml
- group: other
  href: https://artifacts.apis.io/7bridges/vendors/7bridges-vendors.yml
  title: ''
  type: Vendors
  url: vendors/7bridges-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.the7bridges.com/press
- group: auth
  href: https://artifacts.apis.io/7bridges/security/7bridges-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7bridges-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.the7bridges.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://login.the7bridges.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.the7bridges.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.the7bridges.io/api/v2/redoc/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.the7bridges.com/on-boarding?hsLang=en
- group: operate
  title: ''
  type: Support
  url: https://help.the7bridges.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.the7bridges.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.the7bridges.com/terms-and-conditions?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.the7bridges.com/privacy-policy?hsLang=en
- group: other
  href: https://artifacts.apis.io/7bridges/privacy/7bridges-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/7bridges-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/7bridges/eligibility/7bridges-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/7bridges-eligibility.yml
coverage:
  checked: '2026-10-29'
  detail: API reference at https://api.the7bridges.io/api/v2/redoc/ redirects to a login page, requiring authentication to view the spec.
  evidence:
  - status: 302
    url: https://api.the7bridges.io/api/v2/redoc/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: 7bridges provides a SaaS platform that uses AI to give end‑to‑end visibility and resilience for supply chains. The platform combines data integration, optimisation, simulation and automation to help enterprises monitor carrier performance, predict disruptions, and make data‑driven logistics decisions. Recognised with the 2023 SaaS Awards, the company serves global shippers and logistics providers, offering a digital twin of the supply network and a knowledge base for onboarding and API integration.
image: https://www.the7bridges.com/hubfs/7bridges_logo_white_ifs_wide.svg
layout: provider
modified: '2026-10-29'
name: 7bridges
nav: Providers
network: true
overview: '7bridges is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Software-as-a-Service, Logistics, Artificial Intelligence, and Platform.


  7bridges'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 10 more developer resources.'
plans:
- name: 7bridges Plans Pricing
  plan_count: 0
  slug: 7bridges-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/7bridges/7bridges-2026-11-03T120126.png
security:
- kind: authentication
  name: 7bridges Authentication
  slug: 7bridges-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: 7bridges Domain Security
  slug: 7bridges-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: 7bridges
tags:
- Supply Chain
- Software-as-a-Service
- Logistics
- Artificial Intelligence
- Platform
website: https://www.the7bridges.com/
---
