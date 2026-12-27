---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Tradlinx Agentic Access
  operation_count: 36
  slug: tradlinxinc-agentic-access
  summary_line: 36 operations · 20 acting
api_count: 2
apis:
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: The Embedded MapView API from Tradlinx, for embedded mapview.
  name: Tradlinx Embedded MapView API
  slug: tradlinxinc-embedded-mapview-api
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: ✅ Port Congestion API — Overview Port Congestion API provides real-time port congestion insights based on AIS vessel tracking data. By monitoring vessel activity in berth areas and anchorage areas, cu
  name: Tradlinx Port Congestion API
  slug: tradlinxinc-port-congestion-api-api
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: The References API from Tradlinx, for references.
  name: Tradlinx References API
  slug: tradlinxinc-references-api
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: ✅ Shipment Tracking APIs Shipment Tracking APIs provide shipment visibility based on standard logistics identifiers such as Master B/L and Container Number. Tradlinx collects and normalizes shipment t
  name: Tradlinx Shipment Tracking APIs API
  slug: tradlinxinc-shipment-tracking-apis-api
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: ✅ Supply Chain Issue Monitoring — Overview Supply Chain Issue Monitoring provides supply chain news related to ocean logistics. The API allows customers to retrieve news and events that may impact log
  name: Tradlinx Supply Chain Issue Monitoring API
  slug: tradlinxinc-supply-chain-issue-monitoring-api-api
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: ✅ Vessel Tracking — Overview Tradlinx supports shipment tracking by B/L, Container, and Vessel. This page covers Vessel Tracking only. Vessel Tracking provides real-time vessel movement data, includin
  name: Tradlinx Vessel Tracking API
  slug: tradlinxinc-vessel-tracking-api-api
- baseURL: https://api.tradlinx.com
  baseurl_source: declared
  description: The Webhook API from Tradlinx, for webhook.
  name: Tradlinx Webhook API
  slug: tradlinxinc-webhook-api
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/tradlinxinc/integrations/tradlinxinc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tradlinxinc-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/tradlinxinc/agentic-access/tradlinxinc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradlinxinc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tradlinxinc/plans/tradlinxinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradlinxinc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/rules/tradlinxinc-rules.yml
  title: ''
  type: Spectral
  url: rules/tradlinxinc-rules.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/vocabulary/tradlinxinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradlinxinc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tradlinxinc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/components/tradlinxinc-components.yml
  title: ''
  type: Components
  url: components/tradlinxinc-components.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/conventions/tradlinxinc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tradlinxinc-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tradlinxinc/lifecycle/tradlinxinc-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tradlinxinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/lifecycle/tradlinxinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradlinxinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/errors/tradlinxinc-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradlinxinc-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/errors/tradlinxinc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradlinxinc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradlinxinc/conformance/tradlinxinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradlinxinc-conformance.yml
- group: other
  href: https://artifacts.apis.io/tradlinxinc/overlays/tradlinxinc-tradlinx-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tradlinxinc-tradlinx-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tradlinxinc/hosts/tradlinxinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tradlinxinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradlinxinc/vendors/tradlinxinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tradlinxinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tradlinxinc/authentication/tradlinxinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradlinxinc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradlinxinc/security/tradlinxinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradlinxinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradlinx.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tradlinx.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tradlinx.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.tradlinx.com/products/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tradlinx.com/products/ocean-visibility/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tradlinx.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:help@tradlinx.com
- group: operate
  title: ''
  type: FAQ
  url: https://www.tradlinx.com/resources/tradlinx-faq
- group: company
  title: ''
  type: AboutUs
  url: https://www.tradlinx.com/about-us
- group: start
  title: ''
  type: SignUp
  url: https://app.tradlinx.com/accounts/join?signUpPath=OV_INTRO
- group: start
  title: ''
  type: Login
  url: https://app.tradlinx.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradlinx.com/terms/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradlinx.com/terms/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradlinxcorp/
- group: build
  title: ''
  type: Postman
  url: https://docs.tradlinx.com/
created: '2026-12-23'
description: Tradlinx (Tradlinx Inc., Seoul, Republic of Korea) is a supply chain and logistics data platform that connects shippers, logistics service providers and their systems with real-time ocean freight data. Its Ocean Visibility product tracks shipments by container, bill of lading, booking number and vessel across major shipping lines, with AI-predicted ETAs, demurrage and detention monitoring and port congestion intelligence. Developers integrate through the Shipment Tracking, Vessel Tracking, Demurrage & Detention and Port Congestion APIs, webhooks and an embeddable map view, documented in a Postman-published developer portal at docs.tradlinx.com.
image: https://static-tradlinx.com/www-en/images/metadata-tx.jpg
layout: provider
modified: '2026-12-24'
name: Tradlinx
nav: Providers
network: true
overview: 'Tradlinx publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Embedded MapView API, Port Congestion API, References API, and 4 more. Tagged areas include Company, Logistics, Supply Chain, Shipment Tracking, and Container Tracking.


  The Tradlinx catalog on APIs.io includes 1 Spectral governance ruleset.


  Tradlinx''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, FAQ, and 26 more developer resources.'
plans:
- name: Tradlinx Plans Pricing
  plan_count: 3
  slug: tradlinxinc-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Tradlinx Rate Limits
  slug: tradlinxinc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Tradlinx API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 2
  slug: tradlinxinc-rules
score:
  band: developing
  composite: 44.0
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
    base: 44.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.98
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 53.5
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tradlinx Authentication
  slug: tradlinxinc-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Tradlinx Domain Security
  slug: tradlinxinc-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: tradlinxinc-enroll-and-get-vessel-tracking
  slug: tradlinxinc-enroll-and-get-vessel-tracking
  url: https://artifacts.apis.io/tradlinxinc/skills/tradlinxinc-enroll-and-get-vessel-tracking.md
- name: tradlinxinc-manage-webhook-events
  slug: tradlinxinc-manage-webhook-events
  url: https://artifacts.apis.io/tradlinxinc/skills/tradlinxinc-manage-webhook-events.md
- name: tradlinxinc-resend-webhook-event
  slug: tradlinxinc-resend-webhook-event
  url: https://artifacts.apis.io/tradlinxinc/skills/tradlinxinc-resend-webhook-event.md
- name: tradlinxinc-track-bl-shipment
  slug: tradlinxinc-track-bl-shipment
  url: https://artifacts.apis.io/tradlinxinc/skills/tradlinxinc-track-bl-shipment.md
- name: tradlinxinc-track-container
  slug: tradlinxinc-track-container
  url: https://artifacts.apis.io/tradlinxinc/skills/tradlinxinc-track-container.md
- name: tradlinxinc-track-vessel
  slug: tradlinxinc-track-vessel
  url: https://artifacts.apis.io/tradlinxinc/skills/tradlinxinc-track-vessel.md
slug: tradlinxinc
tags:
- Company
- Logistics
- Supply Chain
- Shipment Tracking
- Container Tracking
- Vessel Tracking
- Ocean Freight
- Port Congestion
website: https://www.tradlinx.com
---
