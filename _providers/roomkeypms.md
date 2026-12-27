---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RoomKeyPMS Agentic Access
  operation_count: 8
  slug: roomkeypms-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.welcometorsi.net/RoomkeyApi/api
  baseurl_source: declared
  description: Point-of-sale guest lookup and folio charge posting.
  name: RoomKeyPMS POS API
  slug: roomkeypms-pos-api
- baseURL: https://www.welcometorsi.net/RoomkeyApi/api
  baseurl_source: declared
  description: Pull reservation and guest-profile data by hotel.
  name: RoomKeyPMS Reservation Data API
  slug: roomkeypms-reservation-data-api
- baseURL: https://www.welcometorsi.net/RoomkeyApi/api
  baseurl_source: declared
  description: Hotel statistics and transaction receipts.
  name: RoomKeyPMS Statistics API
  slug: roomkeypms-statistics-api
artifact_total: 14
collections:
- collection_type: open
  name: RoomKeyPMS POS API
  slug: open-roomkeypms-pos-api
- collection_type: open
  name: RoomKeyPMS POS Reservation Data API
  slug: open-roomkeypms-reservation-data-api
- collection_type: open
  name: RoomKeyPMS POS Statistics API
  slug: open-roomkeypms-statistics-api
common:
- group: company
  title: ''
  type: Blog
  url: https://roomkeypms.com/blog/
- group: other
  href: https://artifacts.apis.io/roomkeypms/capabilities/roomkeypms-capability-edges.yml
  title: RoomKeyPMS Business Capability Map
  type: CapabilityMap
  url: capabilities/roomkeypms-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roomkeypms/agentic-access/roomkeypms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roomkeypms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/roomkeypms/security/roomkeypms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roomkeypms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roomkeypms/security/roomkeypms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomkeypms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/roomkeypms/authentication/roomkeypms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roomkeypms-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/roomkeypms
- group: company
  title: ''
  type: Website
  url: https://roomkeypms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.roomkeypms.com/a/972656-api-documentation
- group: commercial
  href: https://artifacts.apis.io/roomkeypms/plans/roomkeypms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roomkeypms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roomkeypms/rate-limits/roomkeypms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roomkeypms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roomkeypms/finops/roomkeypms-finops.yml
  title: ''
  type: FinOps
  url: finops/roomkeypms-finops.yml
created: '2026-07-03'
description: RoomKeyPMS is a cloud property management system (PMS) for independent hotels and small chains across the US and Canada, with a team of hoteliers behind roughly 70,000 managed rooms. Alongside the core PMS it sells Pulse (AI marketing and guest messaging), Embedded Payments, Capital (growth financing), Mobile Guest, a built-in Distribution/CRS module, and an integrations marketplace. RoomKeyPMS publishes a real REST API (JSON or XML, selectable via request header) documented publicly at its support portal under three API types - Pulling Reservation Data, POS, and Statistics and Forecasts. The API is described as "a one-way interface that allows you to draw out key data from your hotel or chain environment" for use in marketing (e.g. exporting guest lists to MailChimp) and BI tools (e.g. Cvent). It is partner-gated - a hotel's IT team must email RoomKeyPMS support and the property must sign off before an API key and per-hotel credentials are issued - so no open self-serve signup
  or public sandbox exists. Endpoint paths and query parameters below are taken directly from RoomKeyPMS's own published support articles; the exact API base host is inferred from the same documentation (RoomKeyPMS hosts its interactive Help/reference pages alongside the live API) and should be confirmed once credentials are issued.
finops:
- has_sources: true
  method: generated
  name: RoomKeyPMS Finops
  primary_unit: ''
  service_category: Hospitality Property Management System
  slug: roomkeypms-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roomkeypms.png
layout: provider
modified: '2026-10-06'
name: RoomKeyPMS
nav: Providers
network: true
overview: 'RoomKeyPMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: POS API, Reservation Data API, and Statistics API. Tagged areas include Hospitality, Hotel Technology, Property Management System, PMS, and Reservations.


  The RoomKeyPMS catalog on APIs.io includes 1 Spectral governance ruleset.


  RoomKeyPMS''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: RoomKeyPMS Plans Pricing
  plan_count: 2
  slug: roomkeypms-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: RoomKeyPMS Rate Limits
  slug: roomkeypms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: RoomKeyPMS API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: roomkeypms-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/roomkeypms/roomkeypms-2026-09-02T154117.png
security:
- kind: authentication
  name: RoomKeyPMS Authentication
  slug: roomkeypms-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RoomKeyPMS Domain Security
  slug: roomkeypms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RoomKeyPMS Vulnerability Disclosure
  slug: roomkeypms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roomkeypms
tags:
- Hospitality
- Hotel Technology
- Property Management System
- PMS
- Reservations
- Point-of-Sale
- Gated API
website: https://roomkeypms.com/
---
