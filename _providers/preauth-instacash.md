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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.preauth.io/v1
  baseurl_source: declared
  description: Create and manage pre-authorization orders.
  name: PreAuth (Instacash) Orders API
  slug: preauth-instacash-orders-api
artifact_total: 9
asyncapis:
- description: Preauth delivers order lifecycle notifications as HTTP POST requests to a URL the merchant configures in the developer panel (https://dashboard.preauth.io/panel/devs). Faithfully modeled from https://
  name: Preauth Webhooks
  slug: preauth-instacash-webhooks-asyncapi
collections:
- collection_type: open
  name: Preauth Orders API
  slug: open-preauth-instacash-orders-api
common:
- group: other
  href: https://artifacts.apis.io/preauth-instacash/overlays/preauth-instacash-orders-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/preauth-instacash-orders-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/preauth-instacash/security/preauth-instacash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preauth-instacash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preauth.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.preauth.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.preauth.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.preauth.io/api-rest
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.preauth.io/primeros-pasos
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/preauth-soporte/shared_invite/zt-18pzujyy8-F6cZBsHmZ_5OZFd16fnnWw
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.preauth.io/register
- group: auth
  href: https://artifacts.apis.io/preauth-instacash/authentication/preauth-instacash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preauth-instacash-authentication.yml
- group: build
  href: https://artifacts.apis.io/preauth-instacash/packages/preauth-instacash-packages.yml
  title: ''
  type: Packages
  url: packages/preauth-instacash-packages.yml
- group: build
  href: https://artifacts.apis.io/preauth-instacash/packages/preauth-instacash-packages.yml
  title: ''
  type: SDKs
  url: packages/preauth-instacash-packages.yml
- group: design
  href: https://artifacts.apis.io/preauth-instacash/components/preauth-instacash-components.yml
  title: ''
  type: Components
  url: components/preauth-instacash-components.yml
- group: start
  href: https://artifacts.apis.io/preauth-instacash/sandbox/preauth-instacash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/preauth-instacash-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/preauth-instacash/mcp/preauth-instacash-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/preauth-instacash-mcp.yml
- group: agent
  href: https://artifacts.apis.io/preauth-instacash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/preauth-instacash/llms/preauth-instacash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preauth-instacash-llms.txt
- group: design
  href: https://artifacts.apis.io/preauth-instacash/asyncapi/preauth-instacash-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/preauth-instacash-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/preauth-instacash/conventions/preauth-instacash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/preauth-instacash-conventions.yml
- group: design
  href: https://artifacts.apis.io/preauth-instacash/errors/preauth-instacash-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/preauth-instacash-error-codes.yml
- group: design
  href: https://artifacts.apis.io/preauth-instacash/lifecycle/preauth-instacash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/preauth-instacash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/preauth-instacash/data-model/preauth-instacash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preauth-instacash-data-model.yml
- group: design
  href: https://artifacts.apis.io/preauth-instacash/conformance/preauth-instacash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preauth-instacash-conformance.yml
- group: auth
  href: https://artifacts.apis.io/preauth-instacash/security/preauth-instacash-trust-center.yml
  title: ''
  type: Compliance
  url: security/preauth-instacash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/preauth-instacash/security/preauth-instacash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/preauth-instacash-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/preauth-instacash/well-known/preauth-instacash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preauth-instacash-well-known.yml
- group: other
  href: https://artifacts.apis.io/preauth-instacash/compliance/preauth-instacash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/preauth-instacash-compliance.yml
created: '2026-07-17'
description: Preauth is a Latin American fintech (the payment-guarantee product associated with the Instacash / Reevalúa lineage, surfaced via 500 Global) that lets businesses take and manage payment guarantees through card pre-authorization. A merchant creates an order via the REST API, the buyer's card is pre-authorized (funds reserved) through the hosted Preauth widget, and the merchant can later capture all or part of the reserved amount, update it, cancel it to release the hold, or run a card liveness check. It operates across Chile, Colombia, Mexico, Peru, and Argentina and integrates with Izipay, Kushki, dLocal, Stripe, Mercadopago, and Conekta as payment processors. Authentication is a per-request x-auth-token API key, and order lifecycle events are delivered by webhooks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/preauth-instacash.png
layout: provider
modified: '2026-07-20'
name: PreAuth (Instacash)
nav: Providers
network: true
overview: 'PreAuth (Instacash) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Orders API. Tagged areas include Company, Payments, Payment Pre-Authorization, Payment Guarantees, and Fintech.


  The PreAuth (Instacash) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PreAuth (Instacash)''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, sandbox, and 20 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PreAuth (Instacash) API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: preauth-instacash-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 26.3
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 37.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/preauth-instacash/preauth-instacash-2026-08-17T124847.png
security:
- kind: authentication
  name: PreAuth (Instacash) Authentication
  slug: preauth-instacash-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PreAuth (Instacash) Domain Security
  slug: preauth-instacash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PreAuth (Instacash) Trust Center
  slug: preauth-instacash-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type II
skill_count: 2
skills:
- name: preauth-capture-order
  slug: preauth-instacash-capture-order
  url: https://artifacts.apis.io/preauth-instacash/skills/preauth-instacash-capture-order.md
- name: preauth-create-preauthorization
  slug: preauth-instacash-create-preauthorization
  url: https://artifacts.apis.io/preauth-instacash/skills/preauth-instacash-create-preauthorization.md
slug: preauth-instacash
tags:
- Company
- Payments
- Payment Pre-Authorization
- Payment Guarantees
- Fintech
- Latin America
- Cards
website: https://preauth.io
---
