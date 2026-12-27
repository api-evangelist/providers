---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Forto Agentic Access
  operation_count: 22
  slug: forto-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- description: The Forto Public API provides programmatic access to Forto's digital freight forwarding platform. It exposes booking management (create, update, finalize, discard, list), shipment operations (list, ge
  name: Forto Public API
  slug: forto-public-api
- baseURL: https://api.forto.com
  baseurl_source: declared
  description: The Bookings API from Forto — 4 operation(s) for bookings.
  name: Forto Bookings API
  slug: forto-bookings-api
- baseURL: https://api.forto.com
  baseurl_source: declared
  description: The Documents API from Forto — 2 operation(s) for documents.
  name: Forto Documents API
  slug: forto-documents-api
- baseURL: https://api.forto.com
  baseurl_source: declared
  description: The Shipments API from Forto — 2 operation(s) for shipments.
  name: Forto Shipments API
  slug: forto-shipments-api
- baseURL: https://api.forto.com
  baseurl_source: declared
  description: The Subscriptions API from Forto — 3 operation(s) for subscriptions.
  name: Forto Subscriptions API
  slug: forto-subscriptions-api
- baseURL: https://api.forto.com
  baseurl_source: declared
  description: The Tokens API from Forto — 2 operation(s) for tokens.
  name: Forto Tokens API
  slug: forto-tokens-api
- baseURL: https://api.forto.com
  baseurl_source: declared
  description: The TransportPlans API from Forto — 4 operation(s) for transportplans.
  name: Forto TransportPlans API
  slug: forto-transportplans-api
artifact_total: 38
collections:
- collection_type: open
  name: Forto Public Bookings API
  slug: open-forto-bookings-api
- collection_type: open
  name: Forto Public Bookings Documents API
  slug: open-forto-documents-api
- collection_type: open
  name: Forto Public Bookings Shipments API
  slug: open-forto-shipments-api
- collection_type: open
  name: Forto Public Bookings Subscriptions API
  slug: open-forto-subscriptions-api
- collection_type: open
  name: Forto Public Bookings Tokens API
  slug: open-forto-tokens-api
- collection_type: open
  name: Forto Public Bookings TransportPlans API
  slug: open-forto-transportplans-api
- collection_type: open
  name: Forto Public API
  slug: open-forto
common:
- group: commercial
  href: https://artifacts.apis.io/forto/plans/forto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forto/rate-limits/forto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forto/finops/forto-finops.yml
  title: ''
  type: FinOps
  url: finops/forto-finops.yml
- group: other
  href: https://artifacts.apis.io/forto/capabilities/forto-capability-edges.yml
  title: Forto Business Capability Map
  type: CapabilityMap
  url: capabilities/forto-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/forto/agentic-access/forto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/forto/security/forto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forto/security/forto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forto/authentication/forto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forto-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forto-logistics
- group: company
  title: ''
  type: Website
  url: https://forto.com/en/
- group: start
  title: ''
  type: Portal
  url: https://developers.forto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.forto.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.forto.com/recipes/creation-of-booking-request
- group: learn
  title: ''
  type: Tutorials
  url: https://developers.forto.com/recipes
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.forto.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://forto.com/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://forto.com/en/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://forto.com/en/career/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forto.com/en/data-protection/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forto.com/en/terms-and-conditions/
- group: other
  href: https://artifacts.apis.io/forto/privacy/forto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forto-privacy-policy.yml
created: '2026-05-23'
description: Forto is a digital freight forwarder and supply chain platform that combines technology with logistics expertise to provide sea, air, and rail freight services across 100+ countries. The platform offers a public REST API for booking management, shipment tracking, transport plans, document handling, and webhook subscriptions, enabling shippers, enterprises, and partners to integrate Forto freight operations directly into their ERP, TMS, and supply chain systems via standard HTTPS APIs, EDI, or fully customized integrations.
features:
- description: Public HTTPS REST API exposing booking, shipment, transport plan, document, and subscription endpoints
  name: REST API
- description: Predefined EDI-based integrations for core data exchange with shipper systems
  name: EDI Integrations
- description: Create, list, and delete subscriptions to receive notifications on shipment and booking changes
  name: Webhook Subscriptions
- description: Multi-version transport plan API with 30+ milestone events at shipment and container level
  name: Transport Plan Tracking
- description: Upload and download shipment documents, invoices, and reports via API
  name: Document Management
- description: Create, list, and delete API tokens for authenticating requests
  name: Token-based Authentication
- description: AI solutions for the logistics industry providing agentic AI capabilities for logistics operations
  name: FortoLabs Agentic AI
finops:
- has_sources: false
  method: generated
  name: Forto Finops
  primary_unit: ''
  service_category: API
  slug: forto-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forto.png
integrations:
- description: Integrate Forto shipment data into SAP ERP and supply chain modules
  name: SAP
- description: Connect Forto bookings and tracking events into Oracle ERP and SCM applications
  name: Oracle
- description: Exchange shipment and booking data with the Infor Nexus supply chain network
  name: Infor Nexus
- description: Predefined EDI integrations for standardized B2B freight data exchange
  name: EDI
layout: provider
modified: '2026-05-23'
name: Forto
nav: Providers
network: true
overview: 'Forto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bookings API, Documents API, Shipments API, and 4 more. Tagged areas include Freight, Logistics, Supply Chain, Shipping, and Freight Forwarding.


  The Forto catalog on APIs.io includes 1 Spectral governance ruleset.


  Forto''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 15 more developer resources.'
plans:
- name: Forto Plans Pricing
  plan_count: 1
  slug: forto-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Forto Rate Limits
  slug: forto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Forto API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: forto-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forto/forto-2026-06-20T181445.png
security:
- kind: authentication
  name: Forto Authentication
  slug: forto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Forto Domain Security
  slug: forto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Forto Vulnerability Disclosure
  slug: forto-vulnerability-disclosure
  summary_line: no policy recorded
slug: forto
tags:
- Freight
- Logistics
- Supply Chain
- Shipping
- Freight Forwarding
- EDI
- Ocean Freight
- Air Freight
- Rail Freight
- Sustainability
- Artificial Intelligence
- Platform
use_cases:
- description: Connect Forto shipments and bookings directly into SAP, Oracle, Infor Nexus, and other enterprise systems
  name: ERP / TMS Integration
- description: Surface live transport milestones into supply chain dashboards and control towers
  name: Real-Time Shipment Visibility
- description: Programmatically create, update, and finalize freight booking requests across sea, air, and rail
  name: Booking Automation
- description: Subscribe to webhooks to trigger downstream workflows when shipment status changes
  name: Event-Driven Workflows
- description: Pull emissions and Climate Visibility data into ESG and sustainability reporting
  name: Sustainability Reporting
website: https://forto.com/en/
---
