---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP-based API (v3) for interacting with Shipper's location, pricing, and shipment features — search location by keyword and administrative area, retrieve domestic multi-courier pricing, create orders
  name: Shipper Logistics API
  slug: shipper-logistics-api
artifact_total: 4
asyncapis:
- description: ''
  name: Shipper Webhooks
  slug: shipper-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://shipper.id/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://logistics-docs.shipper.id/
- group: docs
  title: ''
  type: Documentation
  url: https://logistics-docs.shipper.id/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://logistics-docs.shipper.id/
- group: start
  title: ''
  type: GettingStarted
  url: https://logistics-docs.shipper.id/docs/overview
- group: auth
  href: https://artifacts.apis.io/shipper/authentication/shipper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipper-authentication.yml
- group: start
  href: https://artifacts.apis.io/shipper/sandbox/shipper-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shipper-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shipper/asyncapi/shipper-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipper-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shipper/conventions/shipper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipper-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipper/lifecycle/shipper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shipper-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/shipper/mcp/shipper-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shipper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shipper/llms/shipper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipper-llms.txt
- group: agent
  href: https://artifacts.apis.io/shipper/well-known/shipper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipper-well-known.yml
- group: auth
  href: https://artifacts.apis.io/shipper/security/shipper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipper-domain-security.yml
- group: design
  href: https://artifacts.apis.io/shipper/conformance/shipper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipper-conformance.yml
- group: start
  title: ''
  type: SignUp
  url: https://bos.sandbox.shipper.id
- group: operate
  title: ''
  type: Support
  url: http://faq.shipper.id/
- group: company
  title: ''
  type: Blog
  url: https://shipper.id/en/blog/
created: '2026-07-17'
description: Shipper is an Indonesian technology-driven logistics aggregator that connects merchants and e-commerce sellers to hundreds of third-party courier and last-mile delivery partners through a single platform. Its services span a logistics aggregator (multi-courier rate check, order creation, pickup and tracking), nationwide fulfillment and warehousing, contract logistics, international freight forwarding, and e-commerce enablement. Developers integrate via the HTTP-based Shipper Logistics API (v3), which exposes location search, domestic pricing, order creation (including COD), shipping label and receipt generation, pickup request, and shipment status tracking, with real-time delivery-status webhooks. Backed by Lightspeed Venture Partners, Partech, and Prosus Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipper.png
layout: provider
modified: '2026-07-21'
name: Shipper
nav: Providers
network: true
overview: 'Shipper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, Fulfillment, and Supply Chain.


  The Shipper catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Shipper''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, signup flow, support, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 25.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 25.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shipper/shipper-2026-09-02T155228.png
security:
- kind: authentication
  name: Shipper Authentication
  slug: shipper-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shipper Domain Security
  slug: shipper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipper
tags:
- Company
- Logistics
- Shipping
- Fulfillment
- Supply Chain
- E-Commerce
- Last Mile Delivery
- Couriers
- Indonesia
website: https://shipper.id/
---
