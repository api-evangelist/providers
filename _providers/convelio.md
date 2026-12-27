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
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Convelio Agentic Access
  operation_count: 9
  slug: convelio-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.convelio.com/v2
  baseurl_source: declared
  description: Shipping API allow you to request a shipping estimate from our system
  name: Convelio Shipping API
  slug: convelio-shipping-api
- baseURL: https://api.convelio.com/v2
  baseurl_source: declared
  description: The Webhook API allows an API partner to create and manage webhooks.
  name: Convelio Webhook API
  slug: convelio-webhook-api
artifact_total: 11
asyncapis:
- description: ''
  name: Convelio Webhooks
  slug: convelio-webhooks
collections:
- collection_type: open
  name: Convelio Public Shipping API
  slug: open-convelio-shipping-api
- collection_type: open
  name: Convelio Public Webhook API
  slug: open-convelio-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/convelio/capabilities/convelio-capability-edges.yml
  title: Convelio Business Capability Map
  type: CapabilityMap
  url: capabilities/convelio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/convelio/mcp/convelio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/convelio-mcp.yml
- group: other
  href: https://artifacts.apis.io/convelio/overlays/convelio-shipping-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/convelio-shipping-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/convelio/agentic-access/convelio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convelio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/convelio/security/convelio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convelio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/convelio/authentication/convelio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convelio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.convelio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.convelio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.convelio.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.convelio.com/#tag/shipping
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.convelio.com/#section/API-key
- group: operate
  title: ''
  type: Support
  url: https://help.convelio.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.convelio.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/convelio
- group: start
  title: ''
  type: SignUp
  url: https://web.convelio.com/auth/signup-email
- group: start
  title: ''
  type: Login
  url: https://web.convelio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convelio.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convelio.com/en/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.convelio.com/status
- group: design
  href: https://artifacts.apis.io/convelio/conventions/convelio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convelio-conventions.yml
- group: design
  href: https://artifacts.apis.io/convelio/lifecycle/convelio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convelio-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/convelio/sandbox/convelio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/convelio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/convelio/conformance/convelio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convelio-conformance.yml
- group: build
  href: https://artifacts.apis.io/convelio/packages/convelio-packages.yml
  title: ''
  type: Packages
  url: packages/convelio-packages.yml
- group: design
  href: https://artifacts.apis.io/convelio/components/convelio-components.yml
  title: ''
  type: Components
  url: components/convelio-components.yml
- group: agent
  href: https://artifacts.apis.io/convelio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/convelio/llms/convelio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convelio-llms.txt
- group: other
  href: https://artifacts.apis.io/convelio/privacy/convelio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convelio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convelio/eligibility/convelio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convelio-eligibility.yml
created: '2026-08-09'
description: Convelio is a Paris- and London-based tech-enabled fine art logistics company that moves high-value, fragile and oversized objects — paintings, sculpture, antiques and design — for galleries, auction houses, art fairs, dealers, collectors and online marketplaces. Its differentiator is an instant-pricing engine that returns an all-inclusive door-to-door shipping price (packing, crating, customs, road/air/sea freight, insurance and white-glove delivery) in place of the multi-day manual quoting the art-handling trade traditionally runs on. Convelio exposes that engine to partners as the Convelio Public API — a REST Shipping API (v2.0) documented with OpenAPI 3.1 at developers.convelio.com — plus an embeddable checkout widget, a web dashboard and a tracking surface, so marketplaces and auction platforms can price, book and track fine art shipments inside their own product.
image: https://www.convelio.com/favicon.ico
layout: provider
modified: '2026-08-09'
name: Convelio
nav: Providers
network: true
overview: 'Convelio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Shipping API and Webhook API. Tagged areas include Company, Logistics, Shipping, Fine Art, and Freight.


  The Convelio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Convelio''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 22 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Convelio API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: convelio-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.39
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 68.0
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/convelio/convelio-2026-08-17T080832.png
security:
- kind: authentication
  name: Convelio Authentication
  slug: convelio-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Convelio Domain Security
  slug: convelio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Quote and book a fine art shipment with Convelio
  slug: convelio-quote-and-book-shipment
  url: https://artifacts.apis.io/convelio/skills/convelio-quote-and-book-shipment.md
- name: Subscribe to Convelio shipment events
  slug: convelio-subscribe-to-shipment-events
  url: https://artifacts.apis.io/convelio/skills/convelio-subscribe-to-shipment-events.md
slug: convelio
tags:
- Company
- Logistics
- Shipping
- Fine Art
- Freight
- E-Commerce
- Quotes
- Webhook
- Customs
- Insurance
website: https://www.convelio.com/
---
