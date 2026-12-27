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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EVCS provides electric vehicle charging solutions API as described on the developer portal.
  name: EVCS API
  slug: evcs-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/evcs/plans/evcs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evcs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/evcs/well-known/evcs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evcs-well-known.yml
- group: other
  href: https://artifacts.apis.io/evcs/hosts/evcs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evcs-hosts.yml
- group: other
  href: https://artifacts.apis.io/evcs/vendors/evcs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evcs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evcs.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evcs.com/app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evcs.com/plans
- group: start
  title: ''
  type: Login
  url: https://evcs.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://support.evcs.com/hc/en-us/categories/33631487719060-Getting-Started#main-content
- group: docs
  title: ''
  type: Documentation
  url: https://dev.evcs.com/
- group: auth
  href: https://artifacts.apis.io/evcs/security/evcs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evcs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evcs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.evcs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.evcs.com/hc/en-us
- group: other
  title: ''
  type: Social
  url: https://www.linkedin.com/company/evchargingstations
coverage:
  checked: '2026-12-01'
  detail: Developer portal pages render via JavaScript and no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL files were found.
  evidence:
  - status: 404
    url: https://dev.evcs.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: EVCS provides electric vehicle charging solutions, offering a network of smart charging stations and a comprehensive API for managing stations, sessions, and billing. The platform enables developers to integrate charging services into applications, retrieve real-time station status, start and stop charging sessions, and access usage analytics. EVCS aims to accelerate EV adoption by delivering reliable, scalable, and secure charging infrastructure for businesses and consumers alike.
image: https://cdn.prod.website-files.com/628156a3c8615773cabd3d72/62971a6ecc409a2c9dd21d17_sharable.jpg
layout: provider
modified: '2026-12-01'
name: EVCS
nav: Providers
network: true
overview: 'EVCS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Smart Infrastructure, and Energy.


  EVCS''s developer surface includes pricing, getting-started guide, documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: EVCS Plans Pricing
  plan_count: 5
  slug: evcs-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 13.2
      score: 11.9
      weight: 0.15
    base: 22.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EVCS Domain Security
  slug: evcs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evcs
tags:
- Company
- EV Charging
- Smart Infrastructure
- Energy
website: https://www.evcs.com/
---
