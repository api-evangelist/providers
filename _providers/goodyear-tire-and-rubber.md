---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- acting_count: 2
  human_in_the_loop: 0
  name: Goodyear Tire & Rubber Agentic Access
  operation_count: 7
  slug: goodyear-tire-and-rubber-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 2
apis:
- description: The Goodyear Truck Tire Catalog API provides access to Goodyear's commercial truck tire catalog data.
  name: Goodyear Truck Tire Catalog API
  slug: catalog-api
- description: The Goodyear Work Order API enables management of service work orders for commercial truck tire services.
  name: Goodyear Work Order API
  slug: work-order-api
- description: The Goodyear Service Ticket API provides management of service tickets for commercial truck tire services.
  name: Goodyear Service Ticket API
  slug: service-ticket-api
- baseURL: https://gaas-portal.goodyear.com
  baseurl_source: contract
  description: The Catalog API from Goodyear Tire & Rubber — 1 operation(s) for catalog.
  name: Goodyear Tire & Rubber Catalog API
  slug: goodyear-tire-and-rubber-catalog-api
- baseURL: https://developer.goodyearsightline.com
  baseurl_source: declared
  description: The Friction API from Goodyear Tire & Rubber — 1 operation(s) for friction.
  name: Goodyear Tire & Rubber Friction API
  slug: goodyear-tire-and-rubber-friction-api
- baseURL: https://gaas-portal.goodyear.com
  baseurl_source: contract
  description: The Service Tickets API from Goodyear Tire & Rubber — 1 operation(s) for service tickets.
  name: Goodyear Tire & Rubber Service Tickets API
  slug: goodyear-tire-and-rubber-service-tickets-api
- baseURL: https://developer.goodyearsightline.com
  baseurl_source: declared
  description: The Tires API from Goodyear Tire & Rubber — 1 operation(s) for tires.
  name: Goodyear Tire & Rubber Tires API
  slug: goodyear-tire-and-rubber-tires-api
- baseURL: https://gaas-portal.goodyear.com
  baseurl_source: contract
  description: The Work Orders API from Goodyear Tire & Rubber — 1 operation(s) for work orders.
  name: Goodyear Tire & Rubber Work Orders API
  slug: goodyear-tire-and-rubber-work-orders-api
artifact_total: 22
collections:
- collection_type: open
  name: Goodyear API Management Portal (GaaS)
  slug: open-gaas-portal
- collection_type: open
  name: Goodyear API Management Portal (GaaS) Catalog API
  slug: open-goodyear-tire-and-rubber-catalog-api
- collection_type: open
  name: Goodyear API Management Portal (GaaS) Catalog Friction API
  slug: open-goodyear-tire-and-rubber-friction-api
- collection_type: open
  name: Goodyear API Management Portal (GaaS) Catalog Service Tickets API
  slug: open-goodyear-tire-and-rubber-service-tickets-api
- collection_type: open
  name: Goodyear API Management Portal (GaaS) Catalog Tires API
  slug: open-goodyear-tire-and-rubber-tires-api
- collection_type: open
  name: Goodyear API Management Portal (GaaS) Catalog Work Orders API
  slug: open-goodyear-tire-and-rubber-work-orders-api
- collection_type: open
  name: Goodyear SightLine API
  slug: open-sightline-api
common:
- group: commercial
  href: https://artifacts.apis.io/goodyear-tire-and-rubber/plans/goodyear-tire-and-rubber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodyear-tire-and-rubber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goodyear-tire-and-rubber/rate-limits/goodyear-tire-and-rubber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodyear-tire-and-rubber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goodyear-tire-and-rubber/finops/goodyear-tire-and-rubber-finops.yml
  title: ''
  type: FinOps
  url: finops/goodyear-tire-and-rubber-finops.yml
- group: agent
  href: https://artifacts.apis.io/goodyear-tire-and-rubber/agentic-access/goodyear-tire-and-rubber-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goodyear-tire-and-rubber-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goodyear-tire-and-rubber/security/goodyear-tire-and-rubber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodyear-tire-and-rubber-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goodyear
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goodyear
- group: company
  title: Goodyear Website
  type: Website
  url: https://www.goodyear.com
- group: start
  title: SightLine Developer Portal
  type: Portal
  url: https://developer.goodyearsightline.com/
- group: start
  title: Goodyear API Management Portal
  type: Portal
  url: https://gaas-portal.goodyear.com/
- group: company
  title: ''
  type: Blog
  url: https://news.goodyear.com/news?pagetemplate=rss
created: '2026-03-21'
description: The Goodyear Tire & Rubber Company is a global tire manufacturer that provides developer APIs for intelligent tire data, fleet management, and commercial truck tire services. Goodyear's SightLine technology and GaaS API platform enable programmatic access to tire telematics, catalogs, work orders, and service tickets.
finops:
- has_sources: true
  method: generated
  name: Goodyear Tire & Rubber Finops
  primary_unit: ''
  service_category: Connected Vehicles / Tire Telematics
  slug: goodyear-tire-and-rubber-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goodyear-tire-and-rubber.png
json_structures:
- name: Goodyear Tire & Rubber Structure
  property_count: 0
  slug: goodyear-tire-and-rubber-structure
layout: provider
modified: '2026-05-19'
name: Goodyear Tire & Rubber
nav: Providers
network: true
overview: 'Goodyear Tire & Rubber publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalog API, Friction API, Service Tickets API, and 5 more. Tagged areas include Connected Vehicles, Fleet Management, IoT, Telematics, and Tires.


  The Goodyear Tire & Rubber catalog on APIs.io includes 1 Spectral governance ruleset.


  Goodyear Tire & Rubber''s developer surface includes developer portal, engineering blog, and 9 more developer resources.'
plans:
- name: Goodyear Tire & Rubber Plans Pricing
  plan_count: 1
  slug: goodyear-tire-and-rubber-plans-pricing
press:
- date: ''
  title: Goodyear And SafeAI Announce Tire Intelligence For ...
  url: https://news.goodyear.com/goodyear_and_safeai_
- date: ''
  title: PlusAI and Goodyear Collaborate to Enhance the Safety ...
  url: https://www.prnewswire.com/news-releases/plusai-and-goodyear-collaborate-to-enhance-the-safety-and-efficiency-features-of-autonomous-trucks-302522676.html
- date: ''
  title: Goodyear And Plus Collaborate On Autonomous Trucks
  url: https://news.goodyear.com/goodyear-and-plus-collaborate-on-autonomous-trucks
- date: ''
  title: PlusAI and Goodyear Collaborate to Enhance the Safety and ...
  url: https://plus.ai/news-and-insights/plusai-and-goodyear-collaborate-to-enhance-the-safety-and-efficiency-features-of-autonomous-trucks
- date: ''
  title: Goodyear
  url: https://www.ces.tech/success-stories/goodyear/
random_paper: 18
rate_limits:
- limit_count: 1
  name: Goodyear Tire & Rubber Rate Limits
  slug: goodyear-tire-and-rubber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Goodyear Tire & Rubber API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: goodyear-tire-and-rubber-rules
score:
  band: emerging
  composite: 25.0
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
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 40.0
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
screenshot: https://apis.io/screenshots/goodyear-tire-and-rubber/goodyear-tire-and-rubber-2026-06-20T181956.png
security:
- kind: domain-security
  name: Goodyear Tire & Rubber Domain Security
  slug: goodyear-tire-and-rubber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodyear-tire-and-rubber
tags:
- Connected Vehicles
- Fleet Management
- IoT
- Telematics
- Tires
website: https://www.goodyear.com
---
