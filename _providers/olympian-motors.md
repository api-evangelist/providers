---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/olympian-motors/plans/olympian-motors-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olympian-motors-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/olympian-motors/llms/olympian-motors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olympian-motors-llms.txt
- group: other
  href: https://artifacts.apis.io/olympian-motors/hosts/olympian-motors-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/olympian-motors-hosts.yml
- group: other
  href: https://artifacts.apis.io/olympian-motors/vendors/olympian-motors-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/olympian-motors-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://olympus.auto/
- group: auth
  href: https://artifacts.apis.io/olympian-motors/security/olympian-motors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olympian-motors-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://olympus.auto/order
- group: company
  title: ''
  type: Newsroom
  url: https://olympus.auto/press
- group: operate
  title: ''
  type: Contact
  url: https://olympus.auto/contact
- group: company
  title: ''
  type: Careers
  url: https://olympus.auto/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://olympus.auto/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://olympus.auto/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/olympian-motors/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@olympusauto
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/olympianmotors
coverage:
  checked: '2026-12-23'
  detail: Olympus publishes no web API; its only developer surface, the Olympus OS mobile SDK and OS developer license, is offered on request to buyers of the $49,500 Platform v3.0 Developer kit via an emailed inquiry, with no public docs.
  evidence:
  - status: 200
    url: https://olympus.auto/olympus-os
  - status: 200
    url: https://olympus.auto/olympus-os/developer-program
  - status: 200
    url: https://olympus.auto/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Olympian Motors, Inc. builds electric vehicles and modular EV platforms under the Olympus brand (olympus.auto), including the Model O1 electric coupe and the Platform v3.0 drivable EV skateboard chassis for vehicle builders. Its Olympus OS vehicle architecture and Open Supplier Program offer builders a mobile SDK for reading vehicle data and CAN/Bluetooth integration support, available on request with the Developer kit; no public web API, API reference or machine-readable contract is published.
image: https://olympus.auto/images/olympus-home-refined-20261123/assets/vehicle.webp
layout: provider
modified: '2026-12-23'
name: Olympian Motors
nav: Providers
network: true
overview: 'Olympian Motors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Automotive, EV Platforms, and Hardware.


  Olympian Motors'' developer surface includes pricing, YouTube channel, and 13 more developer resources.'
plans:
- name: Olympian Motors Plans Pricing
  plan_count: 2
  slug: olympian-motors-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Olympian Motors Rate Limits
  slug: olympian-motors-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Olympian Motors Domain Security
  slug: olympian-motors-domain-security
  summary_line: TLSv1.3 · DMARC
slug: olympian-motors
tags:
- Company
- Electric Vehicles
- Automotive
- EV Platforms
- Hardware
- Mobility
website: https://olympus.auto/
---
