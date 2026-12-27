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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: TableCheck Agentic Access
  operation_count: 46
  slug: tablecheck-agentic-access
  summary_line: 46 operations · 20 acting
api_count: 6
apis:
- baseURL: https://api.tablecheck.com/api/availability/v1
  baseurl_source: declared
  description: The availability API from TableCheck — 1 operation(s) for availability.
  name: TableCheck Availability API
  slug: tablecheck-availability-api
- baseURL: https://api.tablecheck.com/api/booking/v1
  baseurl_source: contract
  description: The blockages API from TableCheck — 2 operation(s) for blockages.
  name: TableCheck Blockages API
  slug: tablecheck-blockages-api
- baseURL: https://api.tablecheck.com/api/availability/v1
  baseurl_source: declared
  description: The calendar API from TableCheck — 1 operation(s) for calendar.
  name: TableCheck Calendar API
  slug: tablecheck-calendar-api
- baseURL: https://api.tablecheck.com/api/crm/v1
  baseurl_source: contract
  description: The customers API from TableCheck — 3 operation(s) for customers.
  name: TableCheck Customers API
  slug: tablecheck-customers-api
- baseURL: https://api.tablecheck.com/api/crm/v1
  baseurl_source: contract
  description: The franchises API from TableCheck — 2 operation(s) for franchises.
  name: TableCheck Franchises API
  slug: tablecheck-franchises-api
- baseURL: https://api.tablecheck.com/api/crm/v1
  baseurl_source: contract
  description: The membership_programs API from TableCheck — 2 operation(s) for membership_programs.
  name: TableCheck Membership Programs API
  slug: tablecheck-membership-programs-api
- baseURL: https://api.tablecheck.com/api/crm/v1
  baseurl_source: contract
  description: The memberships API from TableCheck — 2 operation(s) for memberships.
  name: TableCheck Memberships API
  slug: tablecheck-memberships-api
- baseURL: https://api.tablecheck.com/api/pos/v1
  baseurl_source: contract
  description: The pos_journals API from TableCheck — 3 operation(s) for pos_journals.
  name: TableCheck Pos Journals API
  slug: tablecheck-pos-journals-api
- baseURL: https://api.tablecheck.com/api/booking/v1
  baseurl_source: contract
  description: The reservation_flags API from TableCheck — 2 operation(s) for reservation_flags.
  name: TableCheck Reservation Flags API
  slug: tablecheck-reservation-flags-api
- baseURL: https://api.tablecheck.com/api/booking/v1
  baseurl_source: contract
  description: The reservations API from TableCheck — 6 operation(s) for reservations.
  name: TableCheck Reservations API
  slug: tablecheck-reservations-api
- baseURL: https://api.tablecheck.com/api/availability/v1
  baseurl_source: declared
  description: The shops API from TableCheck — 3 operation(s) for shops.
  name: TableCheck Shops API
  slug: tablecheck-shops-api
- baseURL: https://api.tablecheck.com/api/pos/v1
  baseurl_source: contract
  description: The table_status API from TableCheck — 2 operation(s) for table_status.
  name: TableCheck Table Status API
  slug: tablecheck-table-status-api
- baseURL: https://api.tablecheck.com/api/pos/v1
  baseurl_source: contract
  description: The tables API from TableCheck — 1 operation(s) for tables.
  name: TableCheck Tables API
  slug: tablecheck-tables-api
- baseURL: https://api.tablecheck.com/api/availability/v1
  baseurl_source: declared
  description: The timetable API from TableCheck — 1 operation(s) for timetable.
  name: TableCheck Timetable API
  slug: tablecheck-timetable-api
artifact_total: 36
collections:
- collection_type: open
  name: TableCheck API - V1 availability API
  slug: open-tablecheck-availability-api
- collection_type: open
  name: TableCheck API - V1 availability blockages API
  slug: open-tablecheck-blockages-api
- collection_type: open
  name: TableCheck API - V1 availability calendar API
  slug: open-tablecheck-calendar-api
- collection_type: open
  name: TableCheck API - V1 availability customers API
  slug: open-tablecheck-customers-api
- collection_type: open
  name: TableCheck API - V1 availability franchises API
  slug: open-tablecheck-franchises-api
- collection_type: open
  name: TableCheck API - V1 availability membership_programs API
  slug: open-tablecheck-membership-programs-api
- collection_type: open
  name: TableCheck API - V1 availability memberships API
  slug: open-tablecheck-memberships-api
- collection_type: open
  name: TableCheck API - V1 availability pos_journals API
  slug: open-tablecheck-pos-journals-api
- collection_type: open
  name: TableCheck API - V1 availability reservation_flags API
  slug: open-tablecheck-reservation-flags-api
- collection_type: open
  name: TableCheck API - V1 availability reservations API
  slug: open-tablecheck-reservations-api
- collection_type: open
  name: TableCheck API - V1 availability shops API
  slug: open-tablecheck-shops-api
- collection_type: open
  name: TableCheck API - V1 availability table_status API
  slug: open-tablecheck-table-status-api
- collection_type: open
  name: TableCheck API - V1 availability tables API
  slug: open-tablecheck-tables-api
- collection_type: open
  name: TableCheck API - V1 availability timetable API
  slug: open-tablecheck-timetable-api
- collection_type: open
  name: TableCheck API
  slug: open-tablecheck
common:
- group: other
  href: https://artifacts.apis.io/tablecheck/capabilities/tablecheck-capability-edges.yml
  title: TableCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/tablecheck-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tablecheck/agentic-access/tablecheck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tablecheck-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tablecheck/security/tablecheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tablecheck-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tablecheck/authentication/tablecheck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tablecheck-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tablecheck
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tablecheck
- group: company
  title: ''
  type: Website
  url: https://www.tablecheck.com
- group: docs
  title: ''
  type: Documentation
  url: https://tablecheck.atlassian.net/wiki/spaces/API
- group: commercial
  href: https://artifacts.apis.io/tablecheck/plans/tablecheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tablecheck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tablecheck/rate-limits/tablecheck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tablecheck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tablecheck/finops/tablecheck-finops.yml
  title: ''
  type: FinOps
  url: finops/tablecheck-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tablecheck.com/en/blog/
created: '2026-07-05'
description: TableCheck is a restaurant booking and guest-experience platform (founded 2011, headquartered in Tokyo, Japan) used by thousands of restaurants across 35+ countries to consolidate reservations, availability, guest CRM, memberships, and POS integration into one system. TableCheck exposes a production JSON/REST API, partitioned into components - Availability, Web Booking, Booking, CRM, POS, and Site Controller - under https://api.tablecheck.com/api. Access is partner-gated, and a per-environment secret_key is issued by the TableCheck API team on approval, while some components (notably the direct Booking API) are available only by special arrangement. Each component publishes an OpenAPI 3.0 description.
finops:
- has_sources: true
  method: generated
  name: TableCheck Finops
  primary_unit: ''
  service_category: Restaurant Reservation and Guest Management
  slug: tablecheck-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tablecheck.png
layout: provider
modified: '2026-07-05'
name: TableCheck
nav: Providers
network: true
overview: 'TableCheck publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Availability API, Blockages API, Calendar API, and 11 more. Tagged areas include Restaurant, Reservations, Booking, Hospitality, and Availability.


  The TableCheck catalog on APIs.io includes 1 Spectral governance ruleset.


  TableCheck''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: TableCheck Plans Pricing
  plan_count: 2
  slug: tablecheck-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: TableCheck Rate Limits
  slug: tablecheck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TableCheck API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: tablecheck-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 31.4
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tablecheck/tablecheck-2026-09-02T161720.png
security:
- kind: authentication
  name: TableCheck Authentication
  slug: tablecheck-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: TableCheck Domain Security
  slug: tablecheck-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tablecheck
tags:
- Restaurant
- Reservations
- Booking
- Hospitality
- Availability
- Guest CRM
- Point-of-Sale
- Japan
website: https://www.tablecheck.com
---
