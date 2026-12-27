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
    event_surface_described: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: EasyPost Agentic Access
  operation_count: 15
  slug: easypost-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- description: 'Core REST API. Resources: Shipments (immutable; ship + buy rate), Rates, Addresses, Parcels, CustomsInfo, Forms, Labels (PNG/PDF/ZPL/EPL2), Pickups, ScanForms, Refunds, Batches, EndShippers, CarrierAc'
  name: EasyPost Shipping API
  slug: shipping
- description: 'Standalone Tracking API: create Trackers from a tracking code + carrier, receive webhooks on status changes, query historical scan events. Standard Tracking and Advanced Tracking tiers are available w'
  name: EasyPost Tracking API
  slug: tracking
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: Asynchronous Event delivery surface. EasyPost POSTs Event objects to subscriber URLs whenever asynchronous objects (batches, trackers, scan forms, refunds, reports, payments, claims, insurance, shipme
  name: EasyPost Webhooks API
  slug: webhooks
- description: 'Insurance API: insure shipments at 1% of declared value with a $1 minimum. Claims API: file and manage damage/loss/theft claims via REST.'
  name: EasyPost Insurance & Claims API
  slug: insurance-claims
- description: Generate Shipment, Tracker, Refund, Payment Log, and other reports asynchronously; download CSVs from the URL returned in the report object.
  name: EasyPost Reports API
  slug: reports
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: The Addresses API from EasyPost — 2 operation(s) for addresses.
  name: EasyPost Addresses API
  phrasing_intents:
  - id: createAddress
    intent: Save a new shipping address
    question: How do I add a new ship-to or return address?
  - id: listAddresses
    intent: List my saved shipping addresses
    question: Where can I see all the addresses I've saved for shipping?
  - id: getAddress
    intent: Look up one saved address
    question: How do I pull up the details of a single saved address?
  phrasing_ops: 3
  slug: easypost-addresses-api
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: The Parcels API from EasyPost — 1 operation(s) for parcels.
  name: EasyPost Parcels API
  phrasing_intents:
  - id: createParcel
    intent: Record a package's size and weight
    question: How do I enter a box's dimensions and weight before shipping?
  phrasing_ops: 1
  slug: easypost-parcels-api
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: The Refunds API from EasyPost — 1 operation(s) for refunds.
  name: EasyPost Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Request refunds for unused labels by tracking number
    question: Can I get money back for postage labels I never used?
  phrasing_ops: 1
  slug: easypost-refunds-api
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: The Reports API from EasyPost — 1 operation(s) for reports.
  name: EasyPost Reports API
  phrasing_intents:
  - id: createReport
    intent: Generate a shipping report for a date range
    question: How do I get a report of last month's shipments?
  phrasing_ops: 1
  slug: easypost-reports-api
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: The Shipments API from EasyPost — 5 operation(s) for shipments.
  name: EasyPost Shipments API
  phrasing_intents:
  - id: createShipment
    intent: Start a shipment and get carrier rates
    question: How do I compare shipping rates for a package?
  - id: listShipments
    intent: List my recent shipments
    question: Where can I see all the shipments I've created?
  - id: getShipment
    intent: Look up one shipment
    question: How do I check the details of a shipment I already created?
  - id: buyShipment
    intent: Buy postage for a shipment
    question: How do I purchase a shipping label at a rate I picked?
  - id: convertShipmentLabel
    intent: Get a shipping label in another file format
    question: Can I get my shipping label as a PDF or ZPL instead of a PNG?
  - id: refundShipment
    intent: Refund a shipment's unused label
    question: How do I get my postage back for a shipment I won't send?
  phrasing_ops: 6
  slug: easypost-shipments-api
- baseURL: https://api.easypost.com/v2
  baseurl_source: declared
  description: The Trackers API from EasyPost — 2 operation(s) for trackers.
  name: EasyPost Trackers API
  phrasing_intents:
  - id: createTracker
    intent: Start tracking a package
    question: How do I track a package with its tracking number?
  - id: listTrackers
    intent: List my package trackers
    question: Where can I see every package I'm tracking?
  - id: getTracker
    intent: Check one tracked package's status
    question: Where is a specific package I'm already tracking?
  phrasing_ops: 3
  slug: easypost-trackers-api
artifact_total: 27
asyncapis:
- description: AsyncAPI specification for EasyPost's webhook surface. EasyPost dispatches Event objects to subscriber URLs whenever asynchronous objects (batches, trackers, scan forms, refunds, reports, payments, cl
  name: EasyPost Webhooks API
  slug: easypost-webhooks-asyncapi
collections:
- collection_type: open
  name: EasyPost Shipping Addresses API
  slug: open-easypost-addresses-api
- collection_type: open
  name: EasyPost Shipping Addresses Parcels API
  slug: open-easypost-parcels-api
- collection_type: open
  name: EasyPost Shipping Addresses Refunds API
  slug: open-easypost-refunds-api
- collection_type: open
  name: EasyPost Shipping Addresses Reports API
  slug: open-easypost-reports-api
- collection_type: open
  name: EasyPost Shipping Addresses Shipments API
  slug: open-easypost-shipments-api
- collection_type: open
  name: EasyPost Shipping Addresses Trackers API
  slug: open-easypost-trackers-api
- collection_type: open
  name: EasyPost Shipping API
  slug: open-easypost
common:
- group: other
  href: https://artifacts.apis.io/easypost/capabilities/easypost-capability-edges.yml
  title: EasyPost Business Capability Map
  type: CapabilityMap
  url: capabilities/easypost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/easypost/agentic-access/easypost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easypost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/easypost/security/easypost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/easypost-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/easypost/security/easypost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easypost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/easypost/authentication/easypost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easypost-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/easypost
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/easypost
- group: company
  title: ''
  type: Website
  url: https://www.easypost.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.easypost.com/
- group: commercial
  href: https://artifacts.apis.io/easypost/plans/easypost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easypost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/easypost/rate-limits/easypost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easypost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/easypost/finops/easypost-finops.yml
  title: ''
  type: FinOps
  url: finops/easypost-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.easypost.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.easypost.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.easypost.com/feed/
- group: other
  href: https://artifacts.apis.io/easypost/compliance/easypost-compliance.yml
  title: ''
  type: Attestations
  url: compliance/easypost-compliance.yml
created: '2026-05-08'
description: EasyPost is a multi-carrier shipping API platform for the United States and international markets. It exposes a REST API spanning shipments, rating, labels, tracking, addresses, parcels, insurance, claims, pickups, scan forms, refunds, batches, end-shippers, reports, customs info, carrier accounts, and webhooks. EasyPost integrates 100+ carriers including USPS, UPS, FedEx, DHL, Canada Post, and Royal Mail.
finops:
- has_sources: true
  method: generated
  name: EasyPost Finops
  primary_unit: ''
  service_category: Shipping API
  slug: easypost-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/easypost.png
layout: provider
modified: '2026-05-30'
name: EasyPost
nav: Providers
network: true
overview: 'EasyPost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Webhooks API, Addresses API, Parcels API, and 8 more. Tagged areas include Shipping, Logistics, Multi-Carrier, Tracking, and Labels.


  The EasyPost catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EasyPost''s developer surface includes authentication, engineering blog, and 14 more developer resources.'
plans:
- name: EasyPost Plans Pricing
  plan_count: 5
  slug: easypost-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: EasyPost Rate Limits
  slug: easypost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: EasyPost — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: easypost-asyncapi-spectral-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 16.6
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.8
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/easypost/easypost-2026-07-25T212719.png
security:
- kind: authentication
  name: EasyPost Authentication
  slug: easypost-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EasyPost Domain Security
  slug: easypost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EasyPost Trust Center
  slug: easypost-trust-center
  summary_line: SOC 2
slug: easypost
tags:
- Shipping
- Logistics
- Multi-Carrier
- Tracking
- Labels
- Insurance
website: https://www.easypost.com/
---
