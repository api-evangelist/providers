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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides eSIM activation and management for travelers.
  name: Hungry eSIM API
  slug: hungry-esim-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hungry-esim-com/well-known/hungry-esim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hungry-esim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hungry-esim-com/hosts/hungry-esim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hungry-esim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hungry-esim-com/vendors/hungry-esim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hungry-esim-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hungry-esim.com/terms
- group: operate
  title: ''
  type: Support
  url: https://hungry-esim.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hungry-esim.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://hungry-esim.com/blog
- group: auth
  href: https://artifacts.apis.io/hungry-esim-com/security/hungry-esim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hungry-esim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hungry-esim.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is published.
  evidence:
  - status: 200
    url: https://hungry-esim.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hungry eSIM provides instant eSIM activation for travelers, covering over 200 destinations worldwide. The service offers transparent pricing, 24/7 support, and guarantees no bill shock. Customers can manage their eSIMs through a user-friendly web portal, benefiting from seamless connectivity without the need for physical SIM cards. The platform emphasizes reliability, security, and a hassle‑free experience for global mobile users.
image: https://hungry-esim.com/opengraph-image.jpg
layout: provider
modified: '2026-11-11'
name: Hungry eSIM
nav: Providers
network: true
overview: 'Hungry eSIM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Telecommunications, Travel, and Connectivity.


  Hungry eSIM''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 20.4
      score: 14.0
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hungry-esim-com/hungry-esim-com-2026-12-08T215447.png
security:
- kind: domain-security
  name: Hungry eSIM Domain Security
  slug: hungry-esim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hungry-esim-com
tags:
- Company
- eSIM
- Telecommunications
- Travel
- Connectivity
website: https://hungry-esim.com/
---
