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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 5
  name: Commonplace Agentic Access
  operation_count: 156
  slug: trycommonplace-com-agentic-access
  summary_line: 156 operations · 85 acting · 5 human-in-the-loop
api_count: 2
apis:
- description: The Admin API from Commonplace, for admin.
  name: Commonplace Admin API
  slug: trycommonplace-com-admin-api
- baseURL: https://trycommonplace.com
  baseurl_source: declared
  description: The Agent API from Commonplace, for agent.
  name: Commonplace Agent API
  slug: trycommonplace-com-agent-api
- description: The Auth API from Commonplace, for auth.
  name: Commonplace Auth API
  slug: trycommonplace-com-auth-api
- description: The auth-sessions API from Commonplace, for auth-sessions.
  name: Commonplace Auth Sessions API
  slug: trycommonplace-com-auth-sessions-api
- description: The batch-completion API from Commonplace, for batch-completion.
  name: Commonplace Batch Completion API
  slug: trycommonplace-com-batch-completion-api
- description: The Cache API from Commonplace, for cache.
  name: Commonplace Cache API
  slug: trycommonplace-com-cache-api
- description: The canary API from Commonplace, for canary.
  name: Commonplace Canary API
  slug: trycommonplace-com-canary-api
- description: The Cookies API from Commonplace, for cookies.
  name: Commonplace Cookies API
  slug: trycommonplace-com-cookies-api
- baseURL: https://trycommonplace.com
  baseurl_source: declared
  description: The Delivery API from Commonplace, for delivery.
  name: Commonplace Delivery API
  slug: trycommonplace-com-delivery-api
- description: The Health API from Commonplace, for health.
  name: Commonplace Health API
  slug: trycommonplace-com-health-api
- description: The Health Check API from Commonplace, for health check.
  name: Commonplace Health Check API
  slug: trycommonplace-com-health-check-api
- description: The inbox API from Commonplace, for inbox.
  name: Commonplace Inbox API
  slug: trycommonplace-com-inbox-api
- description: The inventory-health API from Commonplace, for inventory-health.
  name: Commonplace Inventory Health API
  slug: trycommonplace-com-inventory-health-api
- description: The Jobs API from Commonplace, for jobs.
  name: Commonplace Jobs API
  slug: trycommonplace-com-jobs-api
- description: The Keys API from Commonplace, for keys.
  name: Commonplace Keys API
  slug: trycommonplace-com-keys-api
- description: The Listings API from Commonplace, for listings.
  name: Commonplace Listings API
  slug: trycommonplace-com-listings-api
- description: The Messages API from Commonplace, for messages.
  name: Commonplace Messages API
  slug: trycommonplace-com-messages-api
- description: The pool-item-details API from Commonplace, for pool-item-details.
  name: Commonplace Pool Item Details API
  slug: trycommonplace-com-pool-item-details-api
- description: The pool-scrape API from Commonplace, for pool-scrape.
  name: Commonplace Pool Scrape API
  slug: trycommonplace-com-pool-scrape-api
- description: The Proxy API from Commonplace, for proxy.
  name: Commonplace Proxy API
  slug: trycommonplace-com-proxy-api
- description: The proxy-assignment API from Commonplace, for proxy-assignment.
  name: Commonplace Proxy Assignment API
  slug: trycommonplace-com-proxy-assignment-api
- description: The Recordings API from Commonplace, for recordings.
  name: Commonplace Recordings API
  slug: trycommonplace-com-recordings-api
- description: The scrape-jobs API from Commonplace, for scrape-jobs.
  name: Commonplace Scrape Jobs API
  slug: trycommonplace-com-scrape-jobs-api
- description: The scrape-stream API from Commonplace, for scrape-stream.
  name: Commonplace Scrape Stream API
  slug: trycommonplace-com-scrape-stream-api
- description: The scraper API from Commonplace, for scraper.
  name: Commonplace Scraper API
  slug: trycommonplace-com-scraper-api
- description: The search-configs API from Commonplace, for search-configs.
  name: Commonplace Search Configs API
  slug: trycommonplace-com-search-configs-api
- description: The Session API from Commonplace, for session.
  name: Commonplace Session API
  slug: trycommonplace-com-session-api
- description: The Stats API from Commonplace, for stats.
  name: Commonplace Stats API
  slug: trycommonplace-com-stats-api
- description: The Traces API from Commonplace, for traces.
  name: Commonplace Traces API
  slug: trycommonplace-com-traces-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/trycommonplace-com/capabilities/trycommonplace-com-capability-edges.yml
  title: Commonplace Business Capability Map
  type: CapabilityMap
  url: capabilities/trycommonplace-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/trycommonplace-com/security/trycommonplace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycommonplace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trycommonplace.com/
created: '2026-11-27'
description: Commonplace is a marketplace for large second‑hand items such as fitness equipment, hot tubs, golf carts, appliances and furniture. Items are inspected before pickup and include white‑glove delivery within 100 miles, with a focus on quality, convenience and trusted transactions for buyers and sellers across the United States.
json_schemas:
- name: BatchCompleteListingsRequest
  property_count: 15
  slug: trycommonplace-com-batch-complete-listings-request
- name: DeliveryQuoteRequest
  property_count: 2
  slug: trycommonplace-com-delivery-quote-request
- name: DeliveryQuoteResponse
  property_count: 8
  slug: trycommonplace-com-delivery-quote-response
- name: DraftRequest
  property_count: 16
  slug: trycommonplace-com-draft-request
- name: JobStatusResponse
  property_count: 19
  slug: trycommonplace-com-job-status-response
- name: PoolScrapeRequest
  property_count: 20
  slug: trycommonplace-com-pool-scrape-request
- name: QuoteRequest
  property_count: 4
  slug: trycommonplace-com-quote-request
- name: ScrapeSingleListingRequest
  property_count: 12
  slug: trycommonplace-com-scrape-single-listing-request
- name: StartScrapeJobRequest
  property_count: 17
  slug: trycommonplace-com-start-scrape-job-request
- name: SubmitJobRequest
  property_count: 14
  slug: trycommonplace-com-submit-job-request
jsonld:
- class_count: 120
  name: Trycommonplace Com Context
  property_count: 313
  slug: trycommonplace-com-context
layout: provider
modified: '2026-11-27'
name: Commonplace
nav: Providers
network: true
overview: 'Commonplace publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Admin API, Agent API, Auth API, and 26 more. Tagged areas include Company, Marketplace, Secondhand, Large Items, and E-Commerce.


  The Commonplace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Commonplace API Rules
  rule_count: 46
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 15
  slug: trycommonplace-com-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 6.9
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Commonplace Domain Security
  slug: trycommonplace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: trycommonplace-com-session-management
  slug: trycommonplace-com-session-management
  url: https://artifacts.apis.io/trycommonplace-com/skills/trycommonplace-com-session-management.md
slug: trycommonplace-com
tags:
- Company
- Marketplace
- Secondhand
- Large Items
- E-Commerce
website: https://trycommonplace.com/
---
