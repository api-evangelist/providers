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
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Phorest Agentic Access
  operation_count: 62
  slug: phorest-agentic-access
  summary_line: 62 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Appointment lifecycle - list, retrieve, update, cancel, confirm, check in.
  name: Phorest Appointments API
  slug: phorest-appointments-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Booking creation and lifecycle, plus real-time availability checks.
  name: Phorest Bookings API
  slug: phorest-bookings-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Branches (locations), rooms, machines, and tax rates.
  name: Phorest Branches API
  slug: phorest-branches-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Client (customer) records and client categories.
  name: Phorest Clients API
  slug: phorest-clients-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Course templates and a client's purchased course sessions.
  name: Phorest Courses API
  slug: phorest-courses-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Marketing leads and lead statistics.
  name: Phorest Leads API
  slug: phorest-leads-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Client loyalty point adjustments.
  name: Phorest Loyalty API
  slug: phorest-loyalty-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Retail products and inventory.
  name: Phorest Products API
  slug: phorest-products-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Point-of-sale purchases, stock adjustments, and till balances.
  name: Phorest Purchases API
  slug: phorest-purchases-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Asynchronous CSV export jobs for sale-level reporting.
  name: Phorest Reporting API
  slug: phorest-reporting-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Client reviews for syndication to external review platforms.
  name: Phorest Reviews API
  slug: phorest-reviews-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Services, service categories, packages, and special offers.
  name: Phorest Services API
  slug: phorest-services-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Staff records, rota/work-time tables, and staff breaks.
  name: Phorest Staff API
  slug: phorest-staff-api
- baseURL: https://api-gateway-eu.phorest.com/third-party-api-server/api/business
  baseurl_source: declared
  description: Gift voucher creation, lookup, and balance updates.
  name: Phorest Vouchers API
  slug: phorest-vouchers-api
artifact_total: 37
collections:
- collection_type: open
  name: Phorest Third-Party Appointments API
  slug: open-phorest-appointments-api
- collection_type: open
  name: Phorest Third-Party Appointments Bookings API
  slug: open-phorest-bookings-api
- collection_type: open
  name: Phorest Third-Party Appointments Branches API
  slug: open-phorest-branches-api
- collection_type: open
  name: Phorest Third-Party Appointments Clients API
  slug: open-phorest-clients-api
- collection_type: open
  name: Phorest Third-Party Appointments Courses API
  slug: open-phorest-courses-api
- collection_type: open
  name: Phorest Third-Party Appointments Leads API
  slug: open-phorest-leads-api
- collection_type: open
  name: Phorest Third-Party Appointments Loyalty API
  slug: open-phorest-loyalty-api
- collection_type: open
  name: Phorest Third-Party Appointments Products API
  slug: open-phorest-products-api
- collection_type: open
  name: Phorest Third-Party Appointments Purchases API
  slug: open-phorest-purchases-api
- collection_type: open
  name: Phorest Third-Party Appointments Reporting API
  slug: open-phorest-reporting-api
- collection_type: open
  name: Phorest Third-Party Appointments Services API
  slug: open-phorest-services-api
- collection_type: open
  name: Phorest Third-Party Appointments Staff API
  slug: open-phorest-staff-api
- collection_type: open
  name: Phorest Third-Party Appointments Vouchers API
  slug: open-phorest-vouchers-api
- collection_type: open
  name: Phorest Third-Party API
  slug: open-phorest
common:
- group: other
  href: https://artifacts.apis.io/phorest/capabilities/phorest-capability-edges.yml
  title: Phorest Business Capability Map
  type: CapabilityMap
  url: capabilities/phorest-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/phorest/agentic-access/phorest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phorest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/phorest/security/phorest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phorest-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phorest/security/phorest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phorest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phorest/security/phorest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phorest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/phorest/authentication/phorest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phorest-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phorest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phorest
- group: company
  title: ''
  type: Website
  url: https://www.phorest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.phorest.com/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/phorest/plans/phorest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phorest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/phorest/rate-limits/phorest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phorest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phorest/finops/phorest-finops.yml
  title: ''
  type: FinOps
  url: finops/phorest-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.phorest.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/phorest/compliance/phorest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/phorest-compliance.yml
created: '2026-07-03'
description: Phorest is salon and spa business management software (scheduling, point of sale, client marketing, online booking, and reporting) used by hair, beauty, and med-spa businesses across the UK, Ireland, mainland Europe, North America, and Australia. Partner-gated access is granted to the Phorest API (also called Phorest Connect by some partners) on request - a REST, basic-authenticated API scoped per business and branch that exposes clients, appointments/bookings, staff, services, products, purchases, vouchers, and reporting data so approved developers can build custom booking flows, e-commerce integrations, call-centre lookups, and reporting tools on top of a salon's Phorest data.
finops:
- has_sources: true
  method: generated
  name: Phorest Finops
  primary_unit: ''
  service_category: Vertical SaaS - Salon and Spa Business Management
  slug: phorest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phorest.png
layout: provider
modified: '2026-07-03'
name: Phorest
nav: Providers
network: true
overview: 'Phorest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Appointments API, Bookings API, Branches API, and 11 more. Tagged areas include Salon Software, Spa Software, Scheduling, Point-of-Sale, and Business Management.


  The Phorest catalog on APIs.io includes 1 Spectral governance ruleset.


  Phorest''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Phorest Plans Pricing
  plan_count: 7
  slug: phorest-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Phorest Rate Limits
  slug: phorest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Phorest API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 3
  slug: phorest-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 34.4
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/phorest/phorest-2026-09-02T151153.png
security:
- kind: authentication
  name: Phorest Authentication
  slug: phorest-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Phorest Domain Security
  slug: phorest-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Phorest Vulnerability Disclosure
  slug: phorest-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Phorest Trust Center
  slug: phorest-trust-center
  summary_line: PCI DSS, HIPAA, GDPR
slug: phorest
tags:
- Salon Software
- Spa Software
- Scheduling
- Point-of-Sale
- Business Management
- Vertical SaaS
website: https://www.phorest.com/
---
