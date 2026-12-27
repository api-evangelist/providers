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
- description: Virtual carrier platform enabling cross‑border parcel delivery with real‑time tracking and customs handling.
  name: Seven Senders API
  slug: seven-senders-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/seven-senders/vendors/seven-senders-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seven-senders-vendors.yml
- group: other
  href: https://artifacts.apis.io/seven-senders/hosts/seven-senders-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seven-senders-hosts.yml
- group: build
  href: https://artifacts.apis.io/seven-senders/packages/seven-senders-packages.yml
  title: ''
  type: SDKs
  url: packages/seven-senders-packages.yml
- group: build
  href: https://artifacts.apis.io/seven-senders/packages/seven-senders-packages.yml
  title: ''
  type: Packages
  url: packages/seven-senders-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sevensenders.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sevensenders.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.sevensenders.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sevensenders.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SevenSenders
- group: auth
  href: https://artifacts.apis.io/seven-senders/security/seven-senders-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seven-senders-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sevensenders.com/
coverage:
  checked: '2026-12-21'
  detail: Docs at https://docs.sevensenders.com require login before any spec is visible.
  evidence:
  - status: 200
    url: https://docs.sevensenders.com/password?redirect=%2F
  reason: auth-required
  state: gated
created: '2026-12-21'
description: Seven Senders provides a virtual carrier platform enabling seamless cross‑border parcel delivery. The service connects international shippers with local carriers, offering real‑time tracking, customs handling, and competitive rates. It aims to simplify global e‑commerce logistics for businesses of all sizes, delivering parcels internationally while shipping locally.
image: https://sevensenders.com/wp-content/uploads/2026/06/OG.jpg
layout: provider
modified: '2026-12-21'
name: Seven Senders
nav: Providers
network: true
overview: 'Seven Senders is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Shipping, E-Commerce, Parcel Delivery, and International.


  Seven Senders'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seven Senders Domain Security
  slug: seven-senders-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seven-senders
tags:
- Logistics
- Shipping
- E-Commerce
- Parcel Delivery
- International
website: https://sevensenders.com/
---
