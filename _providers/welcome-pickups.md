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
- description: The Welcome PickUps platform offers a developer guide at the Guides page, but no public machine‑readable API contract was found.
  name: Welcome PickUps API
  slug: welcome-pickups-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/welcome-pickups/llms/welcome-pickups-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/welcome-pickups-llms.txt
- group: auth
  href: https://artifacts.apis.io/welcome-pickups/well-known/welcome-pickups-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/welcome-pickups-support-security.txt
- group: agent
  href: https://artifacts.apis.io/welcome-pickups/well-known/welcome-pickups-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/welcome-pickups-well-known.yml
- group: other
  href: https://artifacts.apis.io/welcome-pickups/hosts/welcome-pickups-hosts.yml
  title: ''
  type: Hosts
  url: hosts/welcome-pickups-hosts.yml
- group: other
  href: https://artifacts.apis.io/welcome-pickups/vendors/welcome-pickups-vendors.yml
  title: ''
  type: Vendors
  url: vendors/welcome-pickups-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.welcomepickups.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.welcomepickups.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.welcomepickups.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.welcomepickups.com/blog/
- group: auth
  href: https://artifacts.apis.io/welcome-pickups/security/welcome-pickups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welcome-pickups-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welcomepickups.com/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite documentation pages.
  evidence:
  - status: 200
    url: https://www.welcomepickups.com/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Welcome PickUps provides a travel booking platform that allows users to book transfers, tours, and experiences across a wide range of destinations worldwide. The service offers a user-friendly interface to select and reserve transportation options such as airport pickups, city tours, and intercity trips, supporting popular locations from Europe, Asia, the Americas, and the Middle East. The platform emphasizes convenience, personal service, and a broad network of partners to facilitate seamless travel planning for both leisure and business travelers.
image: https://www.welcomepickups.com/wp-content/uploads/2020/10/OG_image.jpg
layout: provider
modified: '2026-11-16'
name: Welcome PickUps
nav: Providers
network: true
overview: 'Welcome PickUps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Transfers, and Tours.


  Welcome PickUps'' developer surface includes support, documentation, engineering blog, and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Welcome PickUps Domain Security
  slug: welcome-pickups-domain-security
  summary_line: TLSv1.3 · DMARC
slug: welcome-pickups
tags:
- Travel
- Booking
- Transfers
- Tours
website: https://welcomepickups.com/
---
