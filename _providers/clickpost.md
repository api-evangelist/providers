---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: ClickPost Agentic Access
  operation_count: 10
  slug: clickpost-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 7
apis:
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Shipment cancellation.
  name: ClickPost Cancellation API
  slug: clickpost-cancellation-api
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Shipping labels.
  name: ClickPost Label API
  slug: clickpost-label-api
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Order creation and lookup.
  name: ClickPost Order API
  slug: clickpost-order-api
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Pickup scheduling.
  name: ClickPost Pickup API
  slug: clickpost-pickup-api
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Carrier recommendation operations.
  name: ClickPost Recommendation API
  slug: clickpost-recommendation-api
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Pincode and zone serviceability.
  name: ClickPost Serviceability API
  slug: clickpost-serviceability-api
- baseURL: https://www.clickpost.in/api/v1
  baseurl_source: spec
  description: Shipment tracking.
  name: ClickPost Tracking API
  slug: clickpost-tracking-api
artifact_total: 24
collections:
- collection_type: open
  name: ClickPost Cancellation API
  slug: open-clickpost-cancellation-api
- collection_type: open
  name: ClickPost Cancellation Label API
  slug: open-clickpost-label-api
- collection_type: open
  name: ClickPost Cancellation Order API
  slug: open-clickpost-order-api
- collection_type: open
  name: ClickPost Cancellation Pickup API
  slug: open-clickpost-pickup-api
- collection_type: open
  name: ClickPost Cancellation Recommendation API
  slug: open-clickpost-recommendation-api
- collection_type: open
  name: ClickPost Cancellation Serviceability API
  slug: open-clickpost-serviceability-api
- collection_type: open
  name: ClickPost Cancellation Tracking API
  slug: open-clickpost-tracking-api
- collection_type: open
  name: ClickPost API
  slug: open-clickpost
common:
- group: commercial
  href: https://artifacts.apis.io/clickpost/plans/clickpost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clickpost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clickpost/rate-limits/clickpost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clickpost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clickpost/finops/clickpost-finops.yml
  title: ''
  type: FinOps
  url: finops/clickpost-finops.yml
- group: other
  href: https://artifacts.apis.io/clickpost/capabilities/clickpost-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/clickpost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clickpost/agentic-access/clickpost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clickpost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clickpost/security/clickpost-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clickpost-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clickpost/security/clickpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickpost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clickpost/authentication/clickpost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickpost-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Clickpost
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clickpost1
- group: company
  title: ''
  type: Website
  url: https://www.clickpost.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clickpost.ai/
- group: build
  title: ''
  type: Carrier Integrations
  url: https://www.clickpost.ai/carrier-integration
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clickpost.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clickpost.ai/terms-and-conditions
- group: design
  href: https://artifacts.apis.io/clickpost/json-ld/clickpost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clickpost-context.jsonld
- group: design
  href: https://artifacts.apis.io/clickpost/rules/clickpost-rules.yml
  title: ''
  type: Spectral
  url: rules/clickpost-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.clickpost.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.clickpost.ai/blog
- group: commercial
  href: https://artifacts.apis.io/clickpost/terms/clickpost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clickpost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clickpost/privacy/clickpost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clickpost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clickpost/eligibility/clickpost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clickpost-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clickpost/data-license/clickpost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clickpost-data-license.yml
created: '2025-03-01'
description: ClickPost is a logistics and supply chain platform that aggregates 500+ carrier integrations, multi-channel customer notifications, and 50+ storefront/OMS/WMS connectors behind a unified REST API. The platform covers carrier recommendation, order creation (single and multi-piece), serviceability, manifesting, pickups, real-time tracking with webhooks, proof of delivery, NDR (non-delivery report) management, returns, and expected delivery date forecasting for both Indian domestic and international shipments.
finops:
- has_sources: false
  method: generated
  name: ClickPost Finops
  primary_unit: request
  service_category: API
  slug: clickpost-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clickpost.png
jsonld:
- class_count: 0
  name: Clickpost Context
  property_count: 6
  slug: clickpost-context
layout: provider
modified: '2026-05-19'
name: ClickPost
nav: Providers
network: true
overview: 'ClickPost is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Cancellation API, Label API, Order API, and 4 more. Tagged areas include Carrier, Delivery, E-commerce Logistics, Logistics, and Returns.


  The ClickPost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClickPost''s developer surface includes authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: ClickPost Plans Pricing
  plan_count: 3
  slug: clickpost-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: ClickPost Rate Limits
  slug: clickpost-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: ClickPost API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: clickpost-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 20.4
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 36.2
    contract_governance: 11.4
    contract_quality: 60.4
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 21.4
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clickpost/clickpost-2026-06-20T174515.png
security:
- kind: authentication
  name: ClickPost Authentication
  slug: clickpost-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ClickPost Domain Security
  slug: clickpost-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ClickPost Vulnerability Disclosure
  slug: clickpost-vulnerability-disclosure
  summary_line: no policy recorded
slug: clickpost
tags:
- Carrier
- Delivery
- E-commerce Logistics
- Logistics
- Returns
- Shipping
- Supply Chain
- Tracking
website: https://www.clickpost.ai
---
