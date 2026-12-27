---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 3
  name: Oway Agentic Access
  operation_count: 39
  slug: oway-agentic-access
  summary_line: 39 operations · 21 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.oway.io
  baseurl_source: declared
  description: API authentication endpoints for obtaining access tokens
  name: Oway Authentication API
  slug: oway-authentication-api
- baseURL: https://api.oway.io
  baseurl_source: declared
  description: 'Carrier integration endpoints for managing offers, shipments, bundles, documents, and coverage data. **Authentication & Authorization Required:** All endpoints require BOTH credentials: 1. **Bearer To'
  name: Oway Carrier API
  slug: oway-carrier-api-api
- baseURL: https://api.oway.io
  baseurl_source: declared
  description: Upload supporting documents (packing slip, customer BOL) for an appointment.
  name: Oway Shipper API
  slug: oway-shipper-api-api
artifact_total: 23
asyncapis:
- description: ''
  name: Oway Webhooks
  slug: oway-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oway.io/research/pricing-the-physical-economys-waste/
- group: agent
  href: https://artifacts.apis.io/oway/agentic-access/oway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oway-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oway/rate-limits/oway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oway/plans/oway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oway-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oway/rules/oway-rules.yml
  title: ''
  type: Spectral
  url: rules/oway-rules.yml
- group: design
  href: https://artifacts.apis.io/oway/json-ld/oway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oway-context.jsonld
- group: design
  href: https://artifacts.apis.io/oway/vocabulary/oway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oway-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oway/asyncapi/oway-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oway-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oway/data-model/oway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oway-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oway/changelog/oway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oway-changelog.yml
- group: design
  href: https://artifacts.apis.io/oway/conventions/oway-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oway-conventions.yml
- group: design
  href: https://artifacts.apis.io/oway/conventions/oway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oway-conventions.yml
- group: start
  href: https://artifacts.apis.io/oway/sandbox/oway-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oway-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/oway/scopes/oway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oway-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.oway.io/docs/webhook-versioning
- group: design
  href: https://artifacts.apis.io/oway/lifecycle/oway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oway/errors/oway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oway/conformance/oway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oway/llms/oway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oway-llms.txt
- group: auth
  href: https://artifacts.apis.io/oway/well-known/oway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oway-security.txt
- group: agent
  href: https://artifacts.apis.io/oway/well-known/oway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oway-well-known.yml
- group: other
  href: https://artifacts.apis.io/oway/hosts/oway-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oway-hosts.yml
- group: build
  href: https://artifacts.apis.io/oway/integrations/oway-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oway-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oway/vendors/oway-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oway-vendors.yml
- group: build
  href: https://artifacts.apis.io/oway/packages/oway-packages.yml
  title: ''
  type: SDKs
  url: packages/oway-packages.yml
- group: build
  href: https://artifacts.apis.io/oway/packages/oway-packages.yml
  title: ''
  type: Packages
  url: packages/oway-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oway.io/security/
- group: auth
  href: https://artifacts.apis.io/oway/authentication/oway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oway-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oway/security/oway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oway/security/oway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oway.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oway.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oway.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oway.io/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oway.io/changelog
- group: start
  title: ''
  type: Login
  url: https://portal.oway.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Oway-Inc
- group: operate
  title: ''
  type: Support
  url: https://help.oway.io/
- group: company
  title: ''
  type: Blog
  url: https://www.oway.io/research/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.oway.io/research/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oway.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oway.io/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://www.oway.io/contact/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Oway-Inc/oway-sdk
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.oway.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.oway.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.oway.io/security/
created: '2026-12-23'
description: Oway provides an industrial coordination platform that connects legacy systems, factories, fleets and robots through its open‑schema IOI protocol. The platform includes Oway OS for optimizing shipments, Juno industrial AI that reasons over live operational data, and tools for revenue, facility and shipping optimization. It is aimed at manufacturers, logistics providers, robotics operators and other companies that make and move physical goods.
image: https://www.oway.io/assets/social/oway-social.007b9efb30.jpg
json_schemas:
- name: AppointmentRequirementRequest
  property_count: 8
  slug: oway-appointment-requirement-request
- name: CarrierShipment
  property_count: 23
  slug: oway-carrier-shipment
- name: CreateShipmentRequest
  property_count: 17
  slug: oway-create-shipment-request
- name: Offer
  property_count: 23
  slug: oway-offer
- name: Shipment
  property_count: 17
  slug: oway-shipment
- name: Tracking
  property_count: 10
  slug: oway-tracking
jsonld:
- class_count: 73
  name: Oway Context
  property_count: 305
  slug: oway-context
layout: provider
modified: '2026-12-23'
name: Oway
nav: Providers
network: true
overview: 'Oway publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Carrier API, and Shipper API. Tagged areas include Industrial Automation, Supply Chain, Logistics, Robotics, and Platform.


  The Oway catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Oway''s developer surface includes pricing, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Oway Plans Pricing
  plan_count: 3
  slug: oway-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Oway Batch Quote Limits
  slug: oway-batch-quote-limits
- limit_count: 3
  name: Oway Rate Limits
  slug: oway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Oway API Rules
  rule_count: 67
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 17
  slug: oway-rules
scopes:
- name: Oway Scopes
  scope_count: 7
  slug: oway-scopes
  summary_line: 7 scopes
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.84
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.2
    developer_ergonomics: 62.2
    discoverability: 83.9
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Oway Authentication
  slug: oway-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Oway Domain Security
  slug: oway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oway Vulnerability Disclosure
  slug: oway-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: oway-accept-offer-and-confirm-shipment
  slug: oway-accept-offer-and-confirm-shipment
  url: https://artifacts.apis.io/oway/skills/oway-accept-offer-and-confirm-shipment.md
- name: oway-create-and-confirm-shipment
  slug: oway-create-and-confirm-shipment
  url: https://artifacts.apis.io/oway/skills/oway-create-and-confirm-shipment.md
- name: oway-quote-book-and-track
  slug: oway-quote-book-and-track
  url: https://artifacts.apis.io/oway/skills/oway-quote-book-and-track.md
slug: oway
tags:
- Industrial Automation
- Supply Chain
- Logistics
- Robotics
- Platform
- IOI
- Freight
- Shipping
- Webhook
website: https://www.oway.io
---
