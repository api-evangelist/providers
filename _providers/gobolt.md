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
- description: GoBolt provides a logistics API for shipment tracking and carrier matching, as described in their developer resources.
  name: GoBolt API
  slug: gobolt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gobolt/llms/gobolt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gobolt-llms.txt
- group: agent
  href: https://artifacts.apis.io/gobolt/well-known/gobolt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gobolt-well-known.yml
- group: other
  href: https://artifacts.apis.io/gobolt/hosts/gobolt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gobolt-hosts.yml
- group: other
  href: https://artifacts.apis.io/gobolt/vendors/gobolt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gobolt-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.gobolt.com/
- group: auth
  href: https://artifacts.apis.io/gobolt/security/gobolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gobolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gobolt.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gobolt.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.gobolt.com/resources/blog/
- group: other
  title: ''
  type: GetStarted
  url: https://www.gobolt.com/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gobolt.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gobolt.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://www.gobolt.com/contact/
coverage:
  checked: '2026-12-02'
  detail: The provider's API documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing known endpoints.
  evidence:
  - status: 404
    url: https://api.gobolt.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GoBolt is a sustainable third‑party logistics (3PL) provider that connects shippers with a network of vetted carriers to deliver goods efficiently while reducing carbon emissions. The platform offers real‑time tracking, automated freight matching, and analytics tools to optimize supply‑chain operations for businesses of all sizes. By focusing on environmentally friendly transportation solutions, GoBolt helps companies meet sustainability goals and improve logistics performance.
image: https://www.gobolt.com/wp-content/uploads/2022/07/Logo-Icon_GoBolt-final.png
layout: provider
modified: '2026-12-02'
name: GoBolt
nav: Providers
network: true
overview: 'GoBolt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Fulfillment, Last Mile Delivery, Sustainable Supply Chain, and DTC Brands.


  GoBolt''s developer surface includes support, documentation, engineering blog, and 10 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 7.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gobolt/gobolt-2026-12-08T212636.png
security:
- kind: domain-security
  name: GoBolt Domain Security
  slug: gobolt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gobolt
tags:
- Logistics
- Fulfillment
- Last Mile Delivery
- Sustainable Supply Chain
- DTC Brands
- Warehousing
- Returns Processing
website: https://www.gobolt.com
---
