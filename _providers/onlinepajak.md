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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/onlinepajak/vendors/onlinepajak-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onlinepajak-vendors.yml
- group: agent
  href: https://artifacts.apis.io/onlinepajak/well-known/onlinepajak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlinepajak-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlinepajak/hosts/onlinepajak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onlinepajak-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.online-pajak.com/trust-center
- group: operate
  title: ''
  type: Support
  url: https://support.online-pajak.com/en/hc/
- group: company
  title: ''
  type: Newsroom
  url: https://www.online-pajak.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.online-pajak.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.online-pajak.com/
- group: auth
  href: https://artifacts.apis.io/onlinepajak/security/onlinepajak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlinepajak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.online-pajak.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing known API hosts.
  evidence:
  - status: 503
    url: https://api.online-pajak.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OnlinePajak provides a cloud‑based platform that simplifies tax compliance, invoicing, and financing for businesses in Indonesia. The service automates e‑Faktur creation, VAT reporting, invoice issuance, and offers financing options to improve cash flow. By integrating transaction processing with tax reporting, OnlinePajak helps companies reduce manual effort, stay compliant with local regulations, and scale their financial operations efficiently.
image: https://www.online-pajak.com/wp-content/uploads/2026/11/op-op-home-hero-2k-w880-8f0c9b.jpg
layout: provider
modified: '2026-12-17'
name: OnlinePajak
nav: Providers
network: true
overview: 'OnlinePajak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Tax, Invoicing, and Software-as-a-Service.


  OnlinePajak''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OnlinePajak Domain Security
  slug: onlinepajak-domain-security
  summary_line: TLSv1.3 · HSTS
slug: onlinepajak
tags:
- Company
- Finance
- Tax
- Invoicing
- Software-as-a-Service
website: https://www.online-pajak.com
---
