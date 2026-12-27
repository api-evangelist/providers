---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Near real-time access to a dealership's sales and deal data - deal jackets, desking, F&I products, and sold-vehicle records - through the Automotive Partner Cloud. Concrete paths and schemas are publi
  name: Tekion Sales and Deals API
  slug: tekion-sales-deals-api
- description: Access to new and used vehicle inventory - stock, VIN-level detail, pricing, and availability - exposed to approved partners via APC standard open APIs and webhooks. Exact endpoints live behind the pa
  name: Tekion Inventory API
  slug: tekion-inventory-api
- description: Fixed-operations and service data - repair orders, service appointments, labor operations, and status updates - available to approved partners through APC APIs and webhooks for near real-time sync. En
  name: Tekion Service API
  slug: tekion-service-api
- description: Parts inventory, catalog lookup, pricing, and ordering data (including electronic parts catalog / EPC integration) exposed to approved partners via APC. Concrete endpoints are published in the gated p
  name: Tekion Parts API
  slug: tekion-parts-api
- description: Customer and CRM records - contact, ownership, and relationship data tied to sales and service activity - made available to approved partners through APC, subject to the dealer's data-sharing authoriz
  name: Tekion Customers API
  slug: tekion-customers-api
- description: Server-to-endpoint webhooks that keep partner systems in sync as dealership data changes across sales, service, inventory, and parts. Webhooks POST event payloads to a partner-registered HTTP endpoint
  name: Tekion Webhooks
  slug: tekion-webhooks-api
artifact_total: 11
common:
- group: build
  href: https://artifacts.apis.io/tekion/integrations/tekion-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tekion-integration-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tekion.com/
- group: agent
  href: https://artifacts.apis.io/tekion/llms/tekion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tekion-llms.txt
- group: auth
  href: https://artifacts.apis.io/tekion/well-known/tekion-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tekion-status-security.txt
- group: agent
  href: https://artifacts.apis.io/tekion/well-known/tekion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tekion-well-known.yml
- group: other
  href: https://artifacts.apis.io/tekion/hosts/tekion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tekion-hosts.yml
- group: other
  href: https://artifacts.apis.io/tekion/vendors/tekion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tekion-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tekion.com/trust-portal/security
- group: company
  title: ''
  type: Blog
  url: https://tekion.com/blog
- group: auth
  href: https://artifacts.apis.io/tekion/security/tekion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tekion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tekion/security/tekion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tekion-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tekion
- group: company
  title: ''
  type: Website
  url: https://tekion.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tekion.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tekion.com/trust-portal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tekion.com/refer/terms
- group: company
  title: ''
  type: Newsroom
  url: https://tekion.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://tekion.com/products/apc
- group: start
  title: ''
  type: Portal
  url: https://apc.tekioncloud.com
- group: start
  title: ''
  type: SignUp
  url: https://apc.tekioncloud.com/user/register
- group: commercial
  href: https://artifacts.apis.io/tekion/plans/tekion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tekion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tekion/rate-limits/tekion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tekion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tekion/finops/tekion-finops.yml
  title: ''
  type: FinOps
  url: finops/tekion-finops.yml
- group: commercial
  href: https://artifacts.apis.io/tekion/terms/tekion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tekion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tekion/privacy/tekion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tekion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tekion/compliance/tekion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tekion-compliance.yml
- group: other
  href: https://artifacts.apis.io/tekion/eligibility/tekion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tekion-eligibility.yml
coverage:
  checked: '2026-12-11'
  detail: APC API documentation is behind partner authentication, no public OpenAPI spec available.
  evidence:
  - status: 404
    url: https://api.tekioncloud.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-10'
description: 'Tekion is a cloud-native, AI-native automotive retail platform whose flagship Automotive Retail Cloud (ARC) is a modern dealer management system (DMS) spanning sales, service, parts, inventory, F&I, accounting, and CRM for franchise dealerships and OEMs. Tekion exposes its data and workflows to technology partners through the Automotive Partner Cloud (APC) - an open, OpenAPI-standard partner API program with REST APIs and webhooks that give approved partners near real-time access to a dealership''s sales, service, inventory, and parts data. APC is partner-gated: developers register at the APC portal, submit a use case, and are reviewed (typically within ~48 hours) before the API documentation dashboard, credentials, and endpoints are unlocked. Access is tiered (Standard, Enterprise/Elevated, Premium/Strategic) with different API scopes, rate limits, and read/write capabilities. Because the technical reference is behind partner authentication, the APIs below are honestly modeled
  by data domain rather than transcribed from a public spec.'
finops:
- has_sources: true
  method: generated
  name: Tekion Finops
  primary_unit: ''
  service_category: Automotive Software and Integration
  slug: tekion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tekion.png
layout: provider
modified: '2026-10-06'
name: Tekion
nav: Providers
network: true
overview: 'Tekion is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealership, DMS, Automotive Retail Cloud, and Partner API.


  Tekion''s developer surface includes engineering blog, documentation, developer portal, signup flow, and 23 more developer resources.'
plans:
- name: Tekion Plans Pricing
  plan_count: 3
  slug: tekion-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Tekion Rate Limits
  slug: tekion-rate-limits
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 28.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 80.4
    operational_transparency: 31.0
  previous_composite: 29.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tekion/tekion-2026-09-02T162726.png
security:
- kind: domain-security
  name: Tekion Domain Security
  slug: tekion-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Tekion Trust Center
  slug: tekion-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: tekion
tags:
- Automotive
- Dealership
- DMS
- Automotive Retail Cloud
- Partner API
- Sales
- Services
- Inventory
- Parts
- Webhook
- Gated
website: https://tekion.com
---
