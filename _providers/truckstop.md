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
    agent_skills: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Truckstop Agentic Access
  operation_count: 55
  slug: truckstop-agentic-access
  summary_line: 55 operations · 25 acting · 1 human-in-the-loop
api_count: 5
apis:
- description: API for carriers and brokers to search available loads on the Truckstop load board with filtering, sorting, and bulk detail retrieval.
  name: Truckstop Load Search API
  slug: truckstop-load-search-api
- description: API for managing carrier networks, including bulk add/update/remove by DOT number, preferred carrier lists, carrier groups, compliance status access, and carrier search within groups.
  name: Truckstop Carrier Network API
  slug: truckstop-carrier-network-api
- description: API for accessing predictive rate data including booked rate estimates and trendlines over 4-week and 36-month periods, posted rate estimates, and rate crowdsourcing submissions.
  name: Truckstop Rate Insights API
  slug: truckstop-rate-insights-api
- description: API for carrier risk analysis including single and multiple carrier risk reports by MC/DOT number, search by email or phone, RMIS certification status queries, and monitored carrier list management.
  name: Truckstop Risk Factor API
  slug: truckstop-risk-factor-api
- description: API for posting trucks with equipment options, searching posted trucks, viewing truck details individually and in bulk, deleting trucks, and accessing Hot Prospects hidden capacity search.
  name: Truckstop Truck Management API
  slug: truckstop-truck-management-api
- description: API for managing freight-related documents associated with loads and transactions on the Truckstop platform.
  name: Truckstop Document API
  slug: truckstop-document-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: API for retrieving booked load details by Load ID, tender details by Tender ID, CSV exports of booked loads, and tenders by account for freight payment processing.
  name: Truckstop Booked Rates API
  slug: truckstop-booked-rates-api
- baseURL: https://api-int.truckstop.com
  baseurl_source: declared
  description: The Book It Now API from Truckstop, for book it now.
  name: Truckstop Book It Now API
  slug: truckstop-book-it-now-api
- baseURL: https://api-int.truckstop.com/
  baseurl_source: declared
  description: The Calling the Authentication API API from Truckstop, for calling the authentication api.
  name: Truckstop Calling the Authentication API
  slug: truckstop-calling-the-authentication-api-api
- baseURL: http://api.truckstop.com/carrierhub/v1
  baseurl_source: declared
  description: Public operations exposed to Truckstop customers
  name: Truckstop Carrier Hub API
  slug: truckstop-carrier-hub-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: The Check a carrier's RMIS certification status API from Truckstop, for check a carrier's rmis certification status.
  name: Truckstop Check a carrier's RMIS certification status API
  slug: truckstop-check-a-carrier-s-rmis-certification-status-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: The Find carrier(s) related to email or phone API from Truckstop, for find carrier(s) related to email or phone.
  name: Truckstop Find carrier(s) related to email or phone API
  slug: truckstop-find-carrier-s-related-to-email-or-phone-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: The Find report by DOT or MC API from Truckstop, for find report by dot or mc.
  name: Truckstop Find report by DOT or MC API
  slug: truckstop-find-report-by-dot-or-mc-api
- baseURL: https://api-int.truckstop.com
  baseurl_source: declared
  description: The Manage your loads API from Truckstop, for manage your loads.
  name: Truckstop Manage your loads API
  slug: truckstop-manage-your-loads-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: The Posted Rates API from Truckstop, for posted rates.
  name: Truckstop Posted Rates API
  slug: truckstop-posted-rates-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: The Rate Crowd Sourcing API from Truckstop, for rate crowd sourcing.
  name: Truckstop Rate Crowd Sourcing API
  slug: truckstop-rate-crowd-sourcing-api
- baseURL: https://api.truckstop.com
  baseurl_source: declared
  description: The Run risk factors analyses in bulk API from Truckstop, for run risk factors analyses in bulk.
  name: Truckstop Run risk factors analyses in bulk API
  slug: truckstop-run-risk-factors-analyses-in-bulk-api
- baseURL: https://api-int.truckstop.com
  baseurl_source: declared
  description: The User Management API from Truckstop, for user management.
  name: Truckstop User Management API
  slug: truckstop-user-management-api
artifact_total: 48
common:
- group: agent
  href: https://artifacts.apis.io/truckstop/agentic-access/truckstop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truckstop-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/truckstop/rules/truckstop-rules.yml
  title: ''
  type: Spectral
  url: rules/truckstop-rules.yml
- group: design
  href: https://artifacts.apis.io/truckstop/json-ld/truckstop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truckstop-context.jsonld
- group: design
  href: https://artifacts.apis.io/truckstop/vocabulary/truckstop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truckstop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/truckstop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/truckstop/data-model/truckstop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truckstop-data-model.yml
- group: auth
  href: https://artifacts.apis.io/truckstop/authentication/truckstop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truckstop-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.truckstop.com/reference/deprecation.md
- group: design
  href: https://artifacts.apis.io/truckstop/lifecycle/truckstop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truckstop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truckstop/errors/truckstop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truckstop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truckstop/conformance/truckstop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truckstop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truckstop/llms/truckstop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truckstop-llms.txt
- group: agent
  href: https://artifacts.apis.io/truckstop/well-known/truckstop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truckstop-well-known.yml
- group: other
  href: https://artifacts.apis.io/truckstop/hosts/truckstop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truckstop-hosts.yml
- group: other
  href: https://artifacts.apis.io/truckstop/vendors/truckstop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truckstop-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://truckstop.com/about/newsroom/
- group: start
  title: ''
  type: Login
  url: https://truckstop.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://truckstop.com/whats-new/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.truckstop.com/reference
- group: auth
  href: https://artifacts.apis.io/truckstop/security/truckstop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truckstop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truckstop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.truckstop.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/truckstop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truckstop/
- group: company
  title: ''
  type: Blog
  url: https://truckstop.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://truckstop.com/product/load-board/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truckstop.com/
- group: other
  title: ''
  type: X
  url: https://x.com/trckstopdotcom
- group: commercial
  href: https://artifacts.apis.io/truckstop/finops/truckstop-finops.yml
  title: ''
  type: FinOps
  url: finops/truckstop-finops.yml
- group: other
  href: https://artifacts.apis.io/truckstop/coverage/truckstop-coverage.yml
  title: ''
  type: x-coverage
  url: coverage/truckstop-coverage.yml
- group: auth
  href: https://artifacts.apis.io/truckstop/security/truckstop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truckstop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truckstop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.truckstop.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/truckstop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truckstop/
- group: company
  title: ''
  type: Blog
  url: https://truckstop.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://truckstop.com/product/load-board/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truckstop.com/
- group: other
  title: ''
  type: X
  url: https://x.com/trckstopdotcom
- group: commercial
  href: https://artifacts.apis.io/truckstop/plans/truckstop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truckstop-plans-pricing.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truckstop.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truckstop.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://truckstop.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/truckstop/finops/truckstop-finops.yml
  title: ''
  type: FinOps
  url: finops/truckstop-finops.yml
coverage:
  checked: '2026-12-12'
  detail: API specification endpoints return bot challenges or 404, indicating access requires authentication.
  evidence:
  - status: 404
    url: https://api.truckstop.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-13'
description: Truckstop is a freight marketplace and load board platform offering a REST API for managing load postings, carrier searches, rate negotiation, and freight payment processing. The platform serves shippers, brokers, and carriers with tools for truck and lane searching, rate insights, carrier compliance monitoring, tender management, risk factor analysis, and document management. Founded in 1995 as the first load board on the internet, Truckstop provides API integrations requiring a signed Systems Integration Agreement (SIA) and supports both Resource Owner Password and Authorization Code OAuth 2.0 flows.
finops:
- has_sources: false
  method: generated
  name: Truckstop Finops
  primary_unit: ''
  service_category: ''
  slug: truckstop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truckstop.png
json_schemas:
- name: BookedLoad
  property_count: 20
  slug: truckstop-booked-load
- name: BulkCarrierGroupAddReturn
  property_count: 3
  slug: truckstop-bulk-carrier-group-add-return
- name: Carrier
  property_count: 10
  slug: truckstop-carrier
- name: CreateLoadBoostRequest
  property_count: 2
  slug: truckstop-create-load-boost-request
- name: External Carrier
  property_count: 4
  slug: truckstop-external-carrier
- name: LoadBoost
  property_count: 9
  slug: truckstop-load-boost
- name: LoadPostRequest
  property_count: 33
  slug: truckstop-load-post-request
- name: Load
  property_count: 37
  slug: truckstop-load
- name: Monitoring Carrier Changes
  property_count: 2
  slug: truckstop-monitoring-carrier-changes
- name: Monitoring Dot Changes
  property_count: 2
  slug: truckstop-monitoring-dot-changes
- name: Network Carrier Bulk Operation Result
  property_count: 4
  slug: truckstop-network-carrier-bulk-operation-result
- name: Network Carrier Bulk Operation
  property_count: 3
  slug: truckstop-network-carrier-bulk-operation
- name: Network Carrier
  property_count: 14
  slug: truckstop-network-carrier
- name: Pagination
  property_count: 5
  slug: truckstop-pagination
- name: PostedLoad
  property_count: 21
  slug: truckstop-posted-load
- name: RateEvent
  property_count: 24
  slug: truckstop-rate-event
- name: Refresh
  property_count: 5
  slug: truckstop-refresh
- name: SearchObject
  property_count: 3
  slug: truckstop-search-object
- name: Tender
  property_count: 12
  slug: truckstop-tender
- name: TermsAndConditions
  property_count: 9
  slug: truckstop-terms-and-conditions
- name: UpdateLoadBoostRequest
  property_count: 2
  slug: truckstop-update-load-boost-request
jsonld:
- class_count: 84
  name: Truckstop Context
  property_count: 399
  slug: truckstop-context
layout: provider
modified: '2026-06-13'
name: Truckstop
nav: Providers
network: true
overview: 'Truckstop publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Booked Rates API, Book It Now API, Calling the Authentication API, and 15 more. Tagged areas include Freight, Load Board, Trucking, Logistics, and Freight Marketplace.


  The Truckstop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Truckstop''s developer surface includes authentication, changelog, API reference, documentation, engineering blog, pricing, support, and 37 more developer resources.'
plans:
- name: Truckstop Plans Pricing
  plan_count: 3
  slug: truckstop-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Truckstop Rate Limits
  slug: truckstop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Truckstop API Rules
  rule_count: 46
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 13
  slug: truckstop-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 41.2
    discoverability: 80.4
    operational_transparency: 33.3
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truckstop/truckstop-2026-06-20T195750.png
security:
- kind: authentication
  name: Truckstop Authentication
  slug: truckstop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Truckstop Domain Security
  slug: truckstop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: truckstop-manage-carriers
  slug: truckstop-manage-carriers
  url: https://artifacts.apis.io/truckstop/skills/truckstop-manage-carriers.md
slug: truckstop
tags:
- Freight
- Load Board
- Trucking
- Logistics
- Freight Marketplace
- Carrier Search
- Rate Insights
- Transportation
- Shippers
- Freight Brokerage
website: https://truckstop.com/
---
