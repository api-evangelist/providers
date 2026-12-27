---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    operation_distinctiveness: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: iContainers Agentic Access
  operation_count: 15
  slug: icontainers-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://brutus.icontainers.com
  baseurl_source: declared
  description: Bookings
  name: iContainers Bookings API
  slug: icontainers-bookings-api
- baseURL: https://brutus.icontainers.com
  baseurl_source: declared
  description: Documents
  name: iContainers Documents API
  slug: icontainers-documents-api
- baseURL: https://brutus.icontainers.com
  baseurl_source: declared
  description: Places
  name: iContainers Places API
  slug: icontainers-places-api
- baseURL: https://brutus.icontainers.com
  baseurl_source: declared
  description: Quotes
  name: iContainers Quotes API
  slug: icontainers-quotes-api
- baseURL: https://brutus.icontainers.com
  baseurl_source: declared
  description: Rates
  name: iContainers Rates API
  slug: icontainers-rates-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/icontainers/capabilities/icontainers-capability-edges.yml
  title: iContainers Business Capability Map
  type: CapabilityMap
  url: capabilities/icontainers-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/icontainers/agentic-access/icontainers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/icontainers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/icontainers/security/icontainers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icontainers-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/icontainers/authentication/icontainers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/icontainers-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.icontainers.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.icontainers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.icontainers.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.icontainers.com/
- group: operate
  title: ''
  type: Support
  url: https://www.icontainers.com/help/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.icontainers.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.icontainers.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.icontainers.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.icontainers.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.icontainers.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icontainers.com/us/privacy-policy/
- group: design
  href: https://artifacts.apis.io/icontainers/conventions/icontainers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/icontainers-conventions.yml
- group: design
  href: https://artifacts.apis.io/icontainers/errors/icontainers-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/icontainers-problem-types.yml
- group: design
  href: https://artifacts.apis.io/icontainers/data-model/icontainers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/icontainers-data-model.yml
- group: design
  href: https://artifacts.apis.io/icontainers/lifecycle/icontainers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/icontainers-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/icontainers/conformance/icontainers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icontainers-conformance.yml
- group: operate
  href: https://artifacts.apis.io/icontainers/rate-limits/icontainers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icontainers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/icontainers/plans/icontainers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icontainers-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/icontainers/packages/icontainers-packages.yml
  title: ''
  type: Packages
  url: packages/icontainers-packages.yml
- group: start
  href: https://artifacts.apis.io/icontainers/sandbox/icontainers-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/icontainers-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/icontainers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/icontainers/llms/icontainers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icontainers-llms.txt
- group: other
  href: https://artifacts.apis.io/icontainers/overlays/icontainers-brutus-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/icontainers-brutus-overlay.yaml
- group: other
  href: https://artifacts.apis.io/icontainers/privacy/icontainers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icontainers-privacy-policy.yml
created: '2026-08-17'
description: iContainers is a digital freight forwarder founded in 2007 in Barcelona and now part of Agility Logistics, following its 2019/2022 merger with Shipa Freight. The platform lets SMEs, importers/exporters, moving companies, freight agents and individuals search, compare, book, insure, document and track international ocean freight (FCL and LCL), air freight, air express and customs clearance across 250,000+ trade routes to 300+ destinations. Developer access is published as the "Brutus API" — an OpenAPI 3.0.0 contract rendered on developer.icontainers.com covering FCL/LCL/air/LTL quoting, rate price calculation, place/port search, booking a rate, booking track-and-trace, and booking document upload/download — secured with JWT bearer tokens. iContainers also sells a white-label freight forwarding portal, and its operational layer is supplied by the third-party platform VelocityOS.ai.
finops:
- has_sources: true
  method: derived
  name: iContainers Finops
  primary_unit: ''
  service_category: ''
  slug: icontainers-finops
  template: true
image: https://icontainers-public.s3.us-east-1.amazonaws.com/images/iContainers+Logo.svg
layout: provider
modified: '2026-08-17'
name: iContainers
nav: Providers
network: true
overview: 'iContainers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bookings API, Documents API, Places API, and 2 more. Tagged areas include Company, Marketplace, Logistics, Freight, and Shipping.


  The iContainers catalog on APIs.io includes 1 Spectral governance ruleset.


  iContainers'' developer surface includes authentication, documentation, API reference, support, engineering blog, signup flow, sandbox, and 21 more developer resources.'
plans:
- name: iContainers Plans Pricing
  plan_count: 0
  slug: icontainers-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: iContainers Rate Limits
  slug: icontainers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: iContainers API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 1
  slug: icontainers-rules
score:
  band: developing
  composite: 42.0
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
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.04
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/icontainers/icontainers-2026-09-02T145831.png
security:
- kind: authentication
  name: iContainers Authentication
  slug: icontainers-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: iContainers Domain Security
  slug: icontainers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Book a rate and track the shipment
  slug: icontainers-book-and-track-shipment
  url: https://artifacts.apis.io/icontainers/skills/icontainers-book-and-track-shipment.md
- name: Exchange booking documents
  slug: icontainers-exchange-booking-documents
  url: https://artifacts.apis.io/icontainers/skills/icontainers-exchange-booking-documents.md
- name: Quote air and LTL freight with iContainers
  slug: icontainers-quote-air-freight
  url: https://artifacts.apis.io/icontainers/skills/icontainers-quote-air-freight.md
- name: Quote ocean freight with iContainers
  slug: icontainers-quote-ocean-freight
  url: https://artifacts.apis.io/icontainers/skills/icontainers-quote-ocean-freight.md
slug: icontainers
tags:
- Company
- Marketplace
- Logistics
- Freight
- Shipping
- Ocean Freight
- Air Freight
- Supply Chain
- Customs
- Freight Quoting
- Container Shipping
- Track and Trace
website: https://www.icontainers.com/
---
