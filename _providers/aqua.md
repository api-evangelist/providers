---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/aqua/conformance/aqua-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aqua-conformance.yml
- group: other
  href: https://artifacts.apis.io/aqua/hosts/aqua-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aqua-hosts.yml
- group: other
  href: https://artifacts.apis.io/aqua/vendors/aqua-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aqua-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aqua/security/aqua-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aqua-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.investwithaqua.com
- group: company
  title: ''
  type: Blog
  url: https://www.investwithaqua.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.investwithaqua.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.investwithaqua.com/privacy
- group: other
  title: ''
  type: DataProcessing
  url: https://www.investwithaqua.com/data-processing-addendum
- group: start
  title: ''
  type: Login
  url: https://app.investwithaqua.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.investwithaqua.com/login
coverage:
  checked: '2026-12-09'
  detail: Aqua's site (investwithaqua.com) documents no API, developer portal or contract; api.investwithaqua.com answers its root with an empty {} body and sandbox.investwithaqua.com is a login-gated customer app, so the only surfaces are the private backend of its web platform.
  evidence:
  - status: 200
    url: https://www.investwithaqua.com/
  - status: 200
    url: https://api.investwithaqua.com/
  - status: 200
    url: https://sandbox.investwithaqua.com/
  - status: 200
    url: https://www.investwithaqua.com/sitemap.xml
  - status: 403
    url: https://info.investwithaqua.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Aqua (Aqua Platform, Inc.) is a Y Combinator-backed turnkey asset management platform for alternative investments, describing itself as the TAMP/TAIP for alternatives. Wealth managers, RIAs, broker-dealers, multi-family offices and fund managers use it to run subscriptions, investor portals, reporting, document intelligence, SPV and feeder-fund access vehicles, registered interval and tender offer funds, and an alternatives product marketplace from one platform. Aqua publishes no public API documentation or developer program; its web application and wealth-manager sandbox sit behind customer login.
layout: provider
modified: '2026-12-09'
name: Aqua
nav: Providers
network: true
overview: 'Aqua is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alternative Investments, Wealth Management, Fintech, and Fund Administration.


  Aqua''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Aqua Plans Pricing
  plan_count: 0
  slug: aqua-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Aqua Rate Limits
  slug: aqua-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aqua Domain Security
  slug: aqua-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aqua
tags:
- Company
- Alternative Investments
- Wealth Management
- Fintech
- Fund Administration
- Investor Portal
- TAMP
website: https://www.investwithaqua.com
---
