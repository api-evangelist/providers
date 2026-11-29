---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Parcels App Agentic Access
  operation_count: 4
  slug: parcelsapp-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://parcelsapp.com/api/v3
  baseurl_source: declared
  conformant_ops: 1
  description: Subscription usage and account limits
  name: Parcels App Account API
  slug: parcelsapp-account-api
- baseURL: https://parcelsapp.com/api/v3
  baseurl_source: declared
  conformant_ops: 0
  description: Create tracking requests and read results
  name: Parcels App Tracking API
  slug: parcelsapp-tracking-api
- baseURL: https://parcelsapp.com/api/v3
  baseurl_source: declared
  description: Callbacks sent to your `webhookUrl` when tracking progresses or completes. Pass `webhookUrl` in `POST /shipments/tracking`; Parcels sends JSON `POST` requests to that URL.
  name: Parcels App Webhooks API
  slug: parcelsapp-webhooks-api
artifact_total: 14
collections:
- collection_type: open
  name: Parcels Account API
  slug: open-parcelsapp-account-api
- collection_type: open
  name: Parcels Account Tracking API
  slug: open-parcelsapp-tracking-api
- collection_type: open
  name: Parcels Account Webhooks API
  slug: open-parcelsapp-webhooks-api
- collection_type: open
  name: Parcels App Tracking API
  slug: open-parcelsapp
common:
- group: other
  href: https://artifacts.apis.io/parcelsapp/capabilities/parcelsapp-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/parcelsapp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parcelsapp/agentic-access/parcelsapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcelsapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parcelsapp/security/parcelsapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcelsapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcelsapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://parcelsapp.com/api-docs/
- group: start
  title: ''
  type: Portal
  url: https://parcelsapp.com/dashboard/
- group: commercial
  title: ''
  type: Pricing
  url: https://parcelsapp.com/pricing-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcelsapp.com/terms-api
- group: company
  title: ''
  type: Blog
  url: https://parcelsapp.com/blog
- group: commercial
  href: https://artifacts.apis.io/parcelsapp/plans/parcelsapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcelsapp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parcelsapp/rate-limits/parcelsapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parcelsapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parcelsapp/finops/parcelsapp-finops.yml
  title: ''
  type: FinOps
  url: finops/parcelsapp-finops.yml
- group: commercial
  href: https://artifacts.apis.io/parcelsapp/terms/parcelsapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parcelsapp-terms-of-service.yml
created: '2026-07-11'
description: Parcels App (parcelsapp.com) is a universal parcel tracking service that tracks packages, air cargo (AWB), road freight (LTL/FTL), and sea freight across 1,540 postal operators, couriers, and logistics carriers worldwide - USPS, UPS, FedEx, DHL, Royal Mail, China Post, Cainiao, 4PX, and many more. The Parcels API v3 is an asynchronous shipment tracking API - create a tracking request, then poll by UUID or receive webhook callbacks until results are complete - with automatic carrier detection, localized tracking events, and cached results returned immediately.
finops:
- has_sources: true
  method: generated
  name: Parcels App Finops
  primary_unit: ''
  service_category: Integration
  slug: parcelsapp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parcelsapp.png
layout: provider
mcp_servers:
- description: Remote MCP server at parcelsapp.com over HTTP; 3 tools listed.
  name: Parcels App MCP Server
  slug: parcelsapp
modified: '2026-07-11'
name: Parcels App
nav: Providers
network: true
overview: 'Parcels App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Tracking API, and Webhooks API. Tagged areas include Parcel Tracking, Shipment Status, Package Tracking, Logistics, and Shipping.


  The Parcels App catalog on APIs.io includes 1 Spectral governance ruleset.


  Parcels App''s developer surface includes documentation, developer portal, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Parcels App Plans Pricing
  plan_count: 4
  slug: parcelsapp-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Parcels App Rate Limits
  slug: parcelsapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Parcels App API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: parcelsapp-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.56
      facet: regulatory
      mean: 20.4
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 28.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parcelsapp/parcelsapp-2026-08-07T191439.png
security:
- kind: domain-security
  name: Parcels App Domain Security
  slug: parcelsapp-domain-security
  summary_line: TLSv1.2 · DMARC
slug: parcelsapp
tags:
- Parcel Tracking
- Shipment Status
- Package Tracking
- Logistics
- Shipping
- Carrier
website: https://parcelsapp.com
---
