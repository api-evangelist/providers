---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Orbee provides automotive data APIs as described in the developer portal.
  name: Orbee API
  slug: orbee-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/orbee/plans/orbee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbee-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.orbee.com/trust
- group: auth
  href: https://artifacts.apis.io/orbee/authentication/orbee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbee-authentication.yml
- group: other
  href: https://artifacts.apis.io/orbee/hosts/orbee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbee-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbee/vendors/orbee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbee-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orbee.com/
- group: auth
  title: ''
  type: Security
  url: https://www.orbee.com/why-orbee/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.orbee.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.orbee.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.orbee.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.orbee.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.orbee.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.orbee.com/sdks/js/reference/command/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.orbee.com/sdks/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.orbee.com/
- group: auth
  href: https://artifacts.apis.io/orbee/security/orbee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orbee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/orbee/security/orbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbee.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or documentation sites.
  evidence:
  - status: 0
    url: https://api.orbee.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Orbee is the automotive data platform that unifies every customer signal so dealerships can activate smarter audiences, run better campaigns, and close more deals. It provides a unified API for vehicle data, customer interactions, and marketing insights, enabling automotive businesses to integrate data-driven solutions across sales, service, and advertising workflows.
image: https://www.orbee.com/favicon.svg
layout: provider
modified: '2026-12-17'
name: Orbee
nav: Providers
network: true
overview: 'Orbee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Data Platform, and Marketing.


  Orbee''s developer surface includes authentication, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Orbee Plans Pricing
  plan_count: 5
  slug: orbee-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 29.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 50.0
    operational_transparency: 38.1
  previous_composite: 29.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orbee Authentication
  slug: orbee-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Orbee Domain Security
  slug: orbee-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Orbee Trust Center
  slug: orbee-trust-center
  summary_line: SOC 2, GDPR
slug: orbee
tags:
- Company
- Automotive
- Data Platform
- Marketing
website: https://www.orbee.com
---
