---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Old Dominion Freight Line Agentic Access
  operation_count: 4
  slug: old-dominion-freight-line-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Submits electronic bills of lading to the Old Dominion Freight Line billing system, generating shipping labels and BOL documents. Used by shippers to programmatically create freight documentation.
  name: ODFL Bill of Lading API
  slug: bill-of-lading-api
- description: Processes electronic pickup requests for one or more shipments. Returns pickup numbers and PPIDs that shippers use to confirm and track pickup requests with Old Dominion Freight Line.
  name: ODFL Pickup API
  slug: pickup-api
- description: Provides shipment status information for ODFL freight movements. Used to integrate real-time and historical freight tracking data into shipper and partner systems.
  name: ODFL Tracking API
  slug: tracking-api
- baseURL: https://www.odfl.com/wsDocument/v1
  baseurl_source: spec
  description: Retrieve PDF shipping documents associated with ODFL PRO numbers.
  name: Old Dominion Freight Line Documents API
  slug: old-dominion-freight-line-documents-api
artifact_total: 16
collections:
- collection_type: open
  name: ODFL Bill of Lading API
  slug: open-old-dominion-freight-line-bill-of-lading-api
- collection_type: open
  name: ODFL Document API
  slug: open-old-dominion-freight-line-document-api
- collection_type: open
  name: ODFL Bill of Lading Documents API
  slug: open-old-dominion-freight-line-documents-api
- collection_type: open
  name: ODFL Bill of Lading Pickup API
  slug: open-old-dominion-freight-line-pickup-api
- collection_type: open
  name: ODFL Bill of Lading Tracking API
  slug: open-old-dominion-freight-line-tracking-api
common:
- group: commercial
  href: https://artifacts.apis.io/old-dominion-freight-line/plans/old-dominion-freight-line-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/old-dominion-freight-line-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/old-dominion-freight-line/rate-limits/old-dominion-freight-line-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/old-dominion-freight-line-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/old-dominion-freight-line/finops/old-dominion-freight-line-finops.yml
  title: ''
  type: FinOps
  url: finops/old-dominion-freight-line-finops.yml
- group: other
  href: https://artifacts.apis.io/old-dominion-freight-line/capabilities/old-dominion-freight-line-capability-edges.yml
  title: Old Dominion Freight Line Business Capability Map
  type: CapabilityMap
  url: capabilities/old-dominion-freight-line-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/old-dominion-freight-line/agentic-access/old-dominion-freight-line-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/old-dominion-freight-line-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/old-dominion-freight-line/security/old-dominion-freight-line-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/old-dominion-freight-line-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/old-dominion-freight-line/authentication/old-dominion-freight-line-authentication.yml
  title: ''
  type: Authentication
  url: authentication/old-dominion-freight-line-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/old-dominion-freight-line
- group: company
  title: ''
  type: Website
  url: https://www.odfl.com
- group: other
  title: ''
  type: Developer
  url: https://www.odfl.com/us/en/resources/shipping-api-integrations.html
- group: operate
  title: ''
  type: Support
  url: mailto:api@odfl.com
- group: build
  title: ''
  type: Tools
  url: https://www.odfl.com/us/en/resources.html
created: '2026-03-24'
description: Old Dominion Freight Line is a leading less-than-truckload (LTL) motor carrier providing regional, inter-regional, and national freight services in the United States. ODFL offers a suite of REST web services for shippers and partners to integrate freight booking, pickup, tracking, document retrieval, and electronic bill of lading capabilities directly into their systems.
finops:
- has_sources: true
  method: generated
  name: Old Dominion Freight Line Finops
  primary_unit: request
  service_category: LTL Freight / Logistics
  slug: old-dominion-freight-line-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/old-dominion-freight-line.png
layout: provider
modified: '2026-05-19'
name: Old Dominion Freight Line
nav: Providers
network: true
overview: 'Old Dominion Freight Line publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ODFL Bill of Lading API, ODFL Pickup API, ODFL Tracking API, and 1 more. Tagged areas include Freight, LTL, Logistics, Shipping, and Transportation.


  The Old Dominion Freight Line catalog on APIs.io includes 1 Spectral governance ruleset.


  Old Dominion Freight Line''s developer surface includes authentication, support, tooling, and 9 more developer resources.'
plans:
- name: Old Dominion Freight Line Plans Pricing
  plan_count: 1
  slug: old-dominion-freight-line-plans-pricing
press:
- date: ''
  title: ODFL Old Dominion Freight Line, Inc. Stock Price & Overview
  url: https://seekingalpha.com/symbol/ODFL
- date: ''
  title: How Data Analytics is Shaping the Future of Freight Shipping
  url: https://www.odfl.com/us/en/resources/OD-Outlook/future-data-trends.html
- date: ''
  title: 10-K - Old Dominion Freight Line - ODFL
  url: https://ir.odfl.com/sec-filings/all-sec-filings/content/0000950170-25-026661/odfl-20241231.htm
- date: ''
  title: Supply Chain Intelligence Brief
  url: https://sourcealliance.net/supply-chain-intelligence-brief-115/
- date: ''
  title: Old Dominion Freight Line Meets Growing Demand in Six ...
  url: https://www.dcvelocity.com/articles/51838-old-dominion-freight-line-meets-growing-demand-in-six-markets-with-new-expanded-service-centers
random_paper: 4
rate_limits:
- limit_count: 1
  name: Old Dominion Freight Line Rate Limits
  slug: old-dominion-freight-line-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Old Dominion Freight Line API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: old-dominion-freight-line-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/old-dominion-freight-line/old-dominion-freight-line-2026-06-20T190653.png
security:
- kind: authentication
  name: Old Dominion Freight Line Authentication
  slug: old-dominion-freight-line-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Old Dominion Freight Line Domain Security
  slug: old-dominion-freight-line-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: old-dominion-freight-line
tags:
- Freight
- LTL
- Logistics
- Shipping
- Transportation
- Fortune 1000
website: https://www.odfl.com
---
