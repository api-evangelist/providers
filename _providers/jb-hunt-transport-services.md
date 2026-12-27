---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: J.B. Hunt Transport Services Agentic Access
  operation_count: 8
  slug: jb-hunt-transport-services-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.jbhunt.com
  baseurl_source: declared
  description: Upload and retrieve shipment documents.
  name: J.B. Hunt Transport Services Documents API
  slug: jb-hunt-transport-services-documents-api
- baseURL: https://api.jbhunt.com
  baseurl_source: declared
  description: Create, search, and manage transportation orders.
  name: J.B. Hunt Transport Services Orders API
  slug: jb-hunt-transport-services-orders-api
- baseURL: https://api.jbhunt.com
  baseurl_source: declared
  description: Request shipping quotes and rates.
  name: J.B. Hunt Transport Services Quotes API
  slug: jb-hunt-transport-services-quotes-api
- baseURL: https://api.jbhunt.com
  baseurl_source: declared
  description: Manage pickup and delivery appointments.
  name: J.B. Hunt Transport Services Scheduling API
  slug: jb-hunt-transport-services-scheduling-api
- baseURL: https://api.jbhunt.com
  baseurl_source: declared
  description: Near real-time freight shipment tracking.
  name: J.B. Hunt Transport Services Tracking API
  slug: jb-hunt-transport-services-tracking-api
artifact_total: 17
collections:
- collection_type: open
  name: J.B. Hunt 360 Connect API
  slug: open-jb-hunt-360-connect-api
- collection_type: open
  name: J.B. Hunt 360 Connect Documents API
  slug: open-jb-hunt-transport-services-documents-api
- collection_type: open
  name: J.B. Hunt 360 Connect Documents Orders API
  slug: open-jb-hunt-transport-services-orders-api
- collection_type: open
  name: J.B. Hunt 360 Connect Documents Quotes API
  slug: open-jb-hunt-transport-services-quotes-api
- collection_type: open
  name: J.B. Hunt 360 Connect Documents Scheduling API
  slug: open-jb-hunt-transport-services-scheduling-api
- collection_type: open
  name: J.B. Hunt 360 Connect Documents Tracking API
  slug: open-jb-hunt-transport-services-tracking-api
common:
- group: commercial
  href: https://artifacts.apis.io/jb-hunt-transport-services/plans/jb-hunt-transport-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jb-hunt-transport-services-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jb-hunt-transport-services/rate-limits/jb-hunt-transport-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jb-hunt-transport-services-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jb-hunt-transport-services/finops/jb-hunt-transport-services-finops.yml
  title: ''
  type: FinOps
  url: finops/jb-hunt-transport-services-finops.yml
- group: other
  href: https://artifacts.apis.io/jb-hunt-transport-services/capabilities/jb-hunt-transport-services-capability-edges.yml
  title: J.B. Hunt Transport Services Business Capability Map
  type: CapabilityMap
  url: capabilities/jb-hunt-transport-services-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jb-hunt-transport-services/agentic-access/jb-hunt-transport-services-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jb-hunt-transport-services-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jb-hunt-transport-services/security/jb-hunt-transport-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jb-hunt-transport-services-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jb-hunt-transport-services-inc
- group: start
  title: ''
  type: Portal
  url: https://apiportal.jbhunt.com/docs/services
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.jbhunt.com/connect-360
- group: company
  title: ''
  type: Website
  url: https://www.jbhunt.com/
- group: other
  title: ''
  type: Connectivity
  url: https://www.jbhunt.com/technology/connectivity
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.jbhunt.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.jbhunt.com/our-company/newsroom
created: '2025-03-01'
description: J.B. Hunt Transport Services, Inc. is one of the largest transportation and logistics companies in North America, providing trucking, intermodal, and contract services. J.B. Hunt offers the J.B. Hunt 360 Connect API portal for shippers and partners to programmatically access quotes, order management, shipment tracking, document management, and scheduling for full-truckload (FTL) and less-than-truckload (LTL) operations.
finops:
- has_sources: true
  method: generated
  name: J.B. Hunt Transport Services Finops
  primary_unit: ''
  service_category: Logistics / Transportation
  slug: jb-hunt-transport-services-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jb-hunt-transport-services.png
layout: provider
modified: '2026-05-19'
name: J.B. Hunt Transport Services
nav: Providers
network: true
overview: 'J.B. Hunt Transport Services publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Documents API, Orders API, Quotes API, and 2 more. Tagged areas include Freight, Intermodal, Logistics, Shipping, and Supply Chain.


  The J.B. Hunt Transport Services catalog on APIs.io includes 1 Spectral governance ruleset.


  J.B. Hunt Transport Services'' developer surface includes developer portal, engineering blog, and 11 more developer resources.'
plans:
- name: J.B. Hunt Transport Services Plans Pricing
  plan_count: 1
  slug: jb-hunt-transport-services-plans-pricing
press:
- date: ''
  title: Google and JBHT Announce Strategic Alliance
  url: https://www.jbhunt.com/content/dam/jbhunt/jbh/pr/press-releases/Google%20and%20JBHT%20Announce%20Strategic%20Alliance.pdf
- date: ''
  title: J.B. Hunt Transport Services Inc. Case Study
  url: https://cloud.google.com/customers/jb-hunt
- date: ''
  title: Press Releases
  url: https://www.googlecloudpresscorner.com/press-releases?l=10&o=700
- date: ''
  title: Google and J.B. Hunt Announce Strategic Alliance to ...
  url: https://www.prnewswire.com/news-releases/google-and-jb-hunt-announce-strategic-alliance-to-accelerate-innovation-in-transportation-and-logistics-301230485.html
- date: ''
  title: J.B. Hunt Teams up with Google for Next-Generation ...
  url: https://www.truckinginfo.com/news/j-b-hunt-teams-up-with-google-for-next-generation-supply-chain-technology
random_paper: 19
rate_limits:
- limit_count: 1
  name: J.B. Hunt Transport Services Rate Limits
  slug: jb-hunt-transport-services-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: J.B. Hunt Transport Services API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: jb-hunt-transport-services-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 22.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jb-hunt-transport-services/jb-hunt-transport-services-2026-06-20T183810.png
security:
- kind: domain-security
  name: J.B. Hunt Transport Services Domain Security
  slug: jb-hunt-transport-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jb-hunt-transport-services
tags:
- Freight
- Intermodal
- Logistics
- Shipping
- Supply Chain
- Transportation
- Trucking
- Fortune 500
website: https://www.jbhunt.com/
---
