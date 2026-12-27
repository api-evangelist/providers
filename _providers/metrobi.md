---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Metrobi Agentic Access
  operation_count: 5
  slug: metrobi-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://delivery-api.metrobi.com/api/
  baseurl_source: declared
  description: Create, read, list, estimate and cancel local courier deliveries.
  name: Metrobi Deliveries API
  phrasing_intents:
  - id: create-a-delivery
    intent: Create a delivery
    question: How do I request a same-day courier to pick up and deliver a package?
  - id: list-deliveries
    intent: List my deliveries
    question: Which deliveries have I created this week?
  - id: get-a-delivery-status
    intent: Get a delivery's status
    question: Has my delivery been picked up yet?
  - id: cancel-a-delivery
    intent: Cancel a delivery
    question: How do I cancel a delivery I no longer need?
  - id: delivery-estimation
    intent: Estimate price and ETA for a delivery
    question: How much will a same-day courier charge and how fast can it get to the drop-off?
  phrasing_ops: 5
  slug: metrobi-deliveries-api
artifact_total: 11
asyncapis:
- description: ''
  name: Metrobi Delivery Webhooks
  slug: metrobi-delivery-webhooks
collections:
- collection_type: open
  name: Metrobi Delivery Deliveries API
  slug: open-metrobi-deliveries-api
common:
- group: commercial
  href: https://artifacts.apis.io/metrobi/plans/metrobi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metrobi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/metrobi/capabilities/metrobi-capability-edges.yml
  title: Metrobi Business Capability Map
  type: CapabilityMap
  url: capabilities/metrobi-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://metrobi.com/integrations/delivery-api/
- group: docs
  title: ''
  type: Documentation
  url: https://metrobi.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://metrobi.readme.io/reference/what-is-metrobi
- group: start
  title: ''
  type: GettingStarted
  url: https://metrobi.readme.io/reference/authentication
- group: start
  title: ''
  type: SignUp
  url: https://metrobi.com/register/
- group: start
  title: ''
  type: Login
  url: https://deliver.metrobi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://metrobi.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://metrobi.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://metrobi.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metrobi.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metrobi.com/privacy-policy/
- group: docs
  href: https://artifacts.apis.io/metrobi/openapi/_original/metrobi-delivery-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/metrobi-delivery-api-openapi.json
- group: other
  href: https://artifacts.apis.io/metrobi/overlays/metrobi-delivery-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/metrobi-delivery-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/metrobi/authentication/metrobi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metrobi-authentication.yml
- group: design
  href: https://artifacts.apis.io/metrobi/conventions/metrobi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metrobi-conventions.yml
- group: design
  href: https://artifacts.apis.io/metrobi/errors/metrobi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metrobi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metrobi/lifecycle/metrobi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metrobi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/metrobi/conformance/metrobi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metrobi-conformance.yml
- group: design
  href: https://artifacts.apis.io/metrobi/data-model/metrobi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metrobi-data-model.yml
- group: design
  href: https://artifacts.apis.io/metrobi/asyncapi/metrobi-delivery-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/metrobi-delivery-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/metrobi/mcp/metrobi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/metrobi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metrobi/llms/metrobi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metrobi-llms.txt
- group: agent
  href: https://artifacts.apis.io/metrobi/skills/metrobi-book-local-delivery.md
  title: ''
  type: AgentSkill
  url: skills/metrobi-book-local-delivery.md
- group: agent
  href: https://artifacts.apis.io/metrobi/skills/metrobi-manage-deliveries.md
  title: ''
  type: AgentSkill
  url: skills/metrobi-manage-deliveries.md
- group: agent
  href: https://artifacts.apis.io/metrobi/agentic-access/metrobi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metrobi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metrobi/security/metrobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metrobi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metrobi.com/
created: '2026-07-17'
description: Metrobi is a Boston-based local same-day delivery and courier platform for businesses — bakeries, caterers, florists, coffee roasters, meal-prep and wholesale food & beverage makers — covering the top 18 US metropolitan areas. Its fulfillment platform handles delivery management, route optimization, receiver notifications, live tracking and driver dispatch across a network of contractor drivers, plus tools for teams running their own in-house drivers. The Metrobi Delivery API lets platforms programmatically estimate, create, read, list and cancel local deliveries and receive real-time status updates via per-delivery webhooks.
finops:
- has_sources: true
  method: derived
  name: Metrobi Finops
  primary_unit: ''
  service_category: ''
  slug: metrobi-finops
  template: true
image: https://metrobi.com/wp-content/uploads/2023/06/website-thumbnail.jpg
layout: provider
modified: '2026-07-20'
name: Metrobi
nav: Providers
network: true
overview: 'Metrobi publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Deliveries API. Tagged areas include Company, Delivery, Logistics, Couriers, and Last Mile Delivery.


  The Metrobi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Metrobi''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, engineering blog, and 22 more developer resources.'
plans:
- name: Metrobi Plans Pricing
  plan_count: 1
  slug: metrobi-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Metrobi API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: metrobi-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.04
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metrobi/metrobi-2026-08-07T172751.png
security:
- kind: authentication
  name: Metrobi Authentication
  slug: metrobi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Metrobi Domain Security
  slug: metrobi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Book a local courier delivery with Metrobi
  slug: metrobi-book-local-delivery
  url: https://artifacts.apis.io/metrobi/skills/metrobi-book-local-delivery.md
- name: List, read, and cancel Metrobi deliveries
  slug: metrobi-manage-deliveries
  url: https://artifacts.apis.io/metrobi/skills/metrobi-manage-deliveries.md
slug: metrobi
tags:
- Company
- Delivery
- Logistics
- Couriers
- Last Mile Delivery
- Route Optimization
- Fulfillment
- Local Delivery
- Webhook
website: https://metrobi.com/
---
