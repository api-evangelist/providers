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
api_count: 1
apis:
- description: Invenda's open REST API for vending, payments, device management and advertising integration.
  name: Lyra Vending API
  slug: lyra-vending-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/invendagroup/hosts/invendagroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invendagroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/invendagroup/vendors/invendagroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invendagroup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invendagroup.com/legal-notice
- group: auth
  href: https://artifacts.apis.io/invendagroup/security/invendagroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invendagroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invendagroup.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.invendagroup.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.invendagroup.com/lyra-vending-api
- group: company
  title: ''
  type: Blog
  url: https://www.invendagroup.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invendagroup.com/privacy-policy
coverage:
  checked: '2026-12-04'
  detail: The Lyra Vending API reference page provides only HTML documentation and no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.invendagroup.com/lyra-vending-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Invenda Group is a Swiss‑born smart vending solutions company that pioneers place‑based commerce, delivering automated retail platforms, vending wallet apps, APIs and advertising modules. Backed by Point Break and Mutschler Ventures, the team of 70+ experts transforms physical retail spaces with data‑driven technology, enabling brands, operators and location owners to engage customers, collect insights and increase profitability across Europe and beyond.
image: https://cdn.prod.website-files.com/690ccc48e59ea15b6e8c4bba/693f3ebb6ec295ce57d3f354_invenda-2025_homepage.avif
layout: provider
modified: '2026-12-04'
name: Invenda Group
nav: Providers
network: true
overview: 'Invenda Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Vending, Automated Retail, DOOH Advertising, SaaS Platform, and Fleet Management.


  Invenda Group''s developer surface includes API reference, engineering blog, and 7 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invendagroup/invendagroup-2026-12-08T221037.png
security:
- kind: domain-security
  name: Invenda Group Domain Security
  slug: invendagroup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: invendagroup
tags:
- Smart Vending
- Automated Retail
- DOOH Advertising
- SaaS Platform
- Fleet Management
- Consumer Engagement
- Hardware Upgrade
website: https://www.invendagroup.com
---
