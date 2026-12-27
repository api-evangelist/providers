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
- description: Provides pricing information for dry cleaning and laundry services.
  name: Pricing API
  slug: pricing-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ihateironing/well-known/ihateironing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ihateironing-well-known.yml
- group: other
  href: https://artifacts.apis.io/ihateironing/hosts/ihateironing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ihateironing-hosts.yml
- group: other
  href: https://artifacts.apis.io/ihateironing/vendors/ihateironing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ihateironing-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ihateironing.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.ihateironing.com/accounts/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ihateironing
- group: auth
  href: https://artifacts.apis.io/ihateironing/security/ihateironing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ihateironing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ihateironing.com/
- group: company
  title: ''
  type: Blog
  url: https://ihateironing.com/blog
- group: company
  title: ''
  type: Blog
  url: https://www.ihateironing.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ihateironing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ihateironing.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.ihateironing.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.ihateironing.com/prices
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ihateironing.com/why-us
coverage:
  checked: '2026-12-04'
  detail: Pricing page is a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.ihateironing.com/prices
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: IHateIroning provides on‑demand dry‑cleaning and laundry delivery services across the UK and select US cities. Customers can schedule pickups and deliveries via the web or mobile app, choosing from a range of cleaning, ironing, alteration and specialty garment services. The company emphasizes convenience, fast turnaround, and a contact‑free experience, positioning itself as a modern solution for people who dislike waiting for laundry.
image: https://s3-eu-west-1.amazonaws.com/ihateironing-assets/images/logos/iron-circle-filled.png?1495888715
layout: provider
modified: '2026-12-03'
name: IHateIroning
nav: Providers
network: true
overview: 'IHateIroning is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, Dry Cleaning, Delivery, and On-Demand.


  IHateIroning''s developer surface includes engineering blog, support, documentation, getting-started guide, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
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
screenshot: https://apis.io/screenshots/ihateironing/ihateironing-2026-12-08T215948.png
security:
- kind: domain-security
  name: IHateIroning Domain Security
  slug: ihateironing-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ihateironing
tags:
- Company
- Laundry
- Dry Cleaning
- Delivery
- On-Demand
website: https://www.ihateironing.com/
---
