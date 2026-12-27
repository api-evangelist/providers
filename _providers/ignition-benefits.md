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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Ignition Benefits platform, providing endpoints for benefits management and employee data integration.
  name: Ignition Benefits API
  slug: ignition-benefits-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ignition-benefits/plans/ignition-benefits-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ignition-benefits-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ignition-benefits/well-known/ignition-benefits-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ignition-benefits-well-known.yml
- group: other
  href: https://artifacts.apis.io/ignition-benefits/hosts/ignition-benefits-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ignition-benefits-hosts.yml
- group: other
  href: https://artifacts.apis.io/ignition-benefits/vendors/ignition-benefits-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ignition-benefits-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ignitionbenefits.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ignitionbenefits.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.ignitionbenefits.com/guides/benefits-blind-spot
- group: company
  title: ''
  type: Blog
  url: https://www.ignitionbenefits.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ignitionbenefits.com/blog/startup-employee-benefits
- group: auth
  href: https://artifacts.apis.io/ignition-benefits/security/ignition-benefits-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ignition-benefits-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ignition-benefits/security/ignition-benefits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignition-benefits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ignitionbenefits.com/
coverage:
  checked: '2026-12-17'
  detail: Provider documentation is only available as HTML pages without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://www.ignitionbenefits.com/guides/benefits-blind-spot
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Ignition Benefits is an AI-native employee benefits brokerage that modern companies use to run and manage their employee benefits. The platform reads workforce data, compares carrier pricing, and helps employers bring plans to market backed by licensed experts, aiming to simplify benefits administration and improve employee satisfaction.
image: https://cdn.prod.website-files.com/69f22330e53a32bb7629af14/6a9af680d3c8423739250965_OG%20image%20headline%20based%20%E2%80%93%203B%20(1).png
layout: provider
modified: '2026-12-17'
name: Ignition Benefits
nav: Providers
network: true
overview: 'Ignition Benefits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Benefits, Artificial Intelligence, Employee Benefits, Brokerage, and Software-as-a-Service.


  Ignition Benefits'' developer surface includes documentation, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: Ignition Benefits Plans Pricing
  plan_count: 30
  slug: ignition-benefits-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 20.6
      score: 24.2
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ignition Benefits Domain Security
  slug: ignition-benefits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ignition Benefits Trust Center
  slug: ignition-benefits-trust-center
  summary_line: trust center published
slug: ignition-benefits
tags:
- Benefits
- Artificial Intelligence
- Employee Benefits
- Brokerage
- Software-as-a-Service
website: https://www.ignitionbenefits.com/
---
