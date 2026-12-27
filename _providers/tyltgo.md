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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tyltgo/hosts/tyltgo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tyltgo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tyltgo/vendors/tyltgo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tyltgo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tyltgo/security/tyltgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyltgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tyltgo.com/
coverage:
  checked: '2026-12-24'
  detail: Tyltgo's merchant app domain tyltgoapp.com is NXDOMAIN with no WHOIS registration, its tyltgo.zendesk.com help center renders Zendesk's 'this help center no longer exists' page, and www.tyltgo.com fails the TLS handshake, so the delivery platform's surfaces are gone and no developer API was ever published.
  evidence:
  - status: 0
    url: https://web.tyltgoapp.com/
  - status: 403
    url: https://tyltgo.zendesk.com/hc/en-us
  - status: 0
    url: https://www.tyltgo.com/
  - status: 200
    url: http://web.archive.org/web/20251128064558/https://www.tyltgo.com/
  reason: defunct
  state: none
created: '2026-12-24'
description: Tyltgo was a Canadian same-day and next-day parcel delivery company (Y Combinator-backed) serving eCommerce merchants across Ontario and British Columbia; merchants submitted orders to the Tyltgo platform through an integration or CSV upload, printed Tyltgo labels, and Tyltgo couriers handled pickup, sorting and last-mile delivery. As of December 2026 its merchant app domain (tyltgoapp.com) no longer resolves and is unregistered, its Zendesk help center is closed, and www.tyltgo.com fails the TLS handshake; no public developer API, documentation or machine-readable contract was ever found.
layout: provider
modified: '2026-12-24'
name: Tyltgo
nav: Providers
network: true
overview: Tyltgo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Logistics, Same-Day Delivery, and Last Mile Delivery.
random_paper: 35
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tyltgo Domain Security
  slug: tyltgo-domain-security
  summary_line: no transport/DNS hardening detected
slug: tyltgo
tags:
- Company
- Delivery
- Logistics
- Same-Day Delivery
- Last Mile Delivery
- E-Commerce
- Canada
website: https://www.tyltgo.com/
---
