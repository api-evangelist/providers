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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Recur Agentic Access
  operation_count: 10
  slug: recur-tw-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.recur.tw/v1
  baseurl_source: declared
  description: Hosted Checkout Sessions API - create and read hosted checkout sessions. Redirects the customer to a Recur-hosted checkout page.
  name: Recur Checkout Sessions API
  slug: recur-tw-checkout-sessions-api
- baseURL: https://api.recur.tw/v1
  baseurl_source: declared
  description: Products - list the available products (subscription plans, one-time purchases and so on)
  name: Recur Products API
  slug: recur-tw-products-api
- baseURL: https://api.recur.tw/v1
  baseurl_source: declared
  description: Scheduled switches API - manage pending subscription changes. Downgrades and some period changes are scheduled for the end of the billing period. A subscription can have only one pending schedule at a
  name: Recur Subscription Schedules API
  slug: recur-tw-subscription-schedules-api
- baseURL: https://api.recur.tw/v1
  baseurl_source: declared
  description: 'Plan switching API - upgrades, downgrades, period changes and crossgrades. ## Switch types | Type | Meaning | How it runs | |------|---------|-------------| | `UPGRADE` | to a higher-priced plan | imm'
  name: Recur Subscription Switching API
  slug: recur-tw-subscription-switching-api
- baseURL: https://api.recur.tw/v1
  baseurl_source: declared
  description: Subscription lifecycle - create, read and manage subscriptions
  name: Recur Subscriptions API
  slug: recur-tw-subscriptions-api
artifact_total: 22
asyncapis:
- description: ''
  name: Recur Tw Webhooks
  slug: recur-tw-webhooks
common:
- group: other
  href: https://artifacts.apis.io/recur-tw/capabilities/recur-tw-capability-edges.yml
  title: Recur Business Capability Map
  type: CapabilityMap
  url: capabilities/recur-tw-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recur-tw/agentic-access/recur-tw-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recur-tw-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/recur-tw/plans/recur-tw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recur-tw-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/rules/recur-tw-rules.yml
  title: ''
  type: Spectral
  url: rules/recur-tw-rules.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/json-ld/recur-tw-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recur-tw-context.jsonld
- group: design
  href: https://artifacts.apis.io/recur-tw/vocabulary/recur-tw-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recur-tw-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recur-tw/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/asyncapi/recur-tw-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recur-tw-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/data-model/recur-tw-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recur-tw-data-model.yml
- group: build
  href: https://artifacts.apis.io/recur-tw/cli/recur-tw-cli.yml
  title: ''
  type: CLI
  url: cli/recur-tw-cli.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/conventions/recur-tw-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recur-tw-conventions.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/conventions/recur-tw-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recur-tw-conventions.yml
- group: auth
  href: https://artifacts.apis.io/recur-tw/authentication/recur-tw-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recur-tw-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.recur.tw/api-reference/versioning
- group: design
  href: https://artifacts.apis.io/recur-tw/lifecycle/recur-tw-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recur-tw-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/recur-tw/errors/recur-tw-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/recur-tw-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/errors/recur-tw-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recur-tw-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recur-tw/conformance/recur-tw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recur-tw-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recur-tw/llms/recur-tw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recur-tw-llms.txt
- group: agent
  href: https://artifacts.apis.io/recur-tw/mcp/recur-tw-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recur-tw-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recur-tw/well-known/recur-tw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recur-tw-well-known.yml
- group: other
  href: https://artifacts.apis.io/recur-tw/hosts/recur-tw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recur-tw-hosts.yml
- group: other
  href: https://artifacts.apis.io/recur-tw/vendors/recur-tw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recur-tw-vendors.yml
- group: build
  href: https://artifacts.apis.io/recur-tw/packages/recur-tw-packages.yml
  title: ''
  type: SDKs
  url: packages/recur-tw-packages.yml
- group: build
  href: https://artifacts.apis.io/recur-tw/packages/recur-tw-packages.yml
  title: ''
  type: Packages
  url: packages/recur-tw-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://recur.tw/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recur.tw/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recur.tw/privacy
- group: start
  title: ''
  type: Login
  url: https://app.recur.tw/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.recur.tw/getting-started
- group: auth
  href: https://artifacts.apis.io/recur-tw/scopes/recur-tw-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recur-tw-scopes.yml
- group: auth
  href: https://artifacts.apis.io/recur-tw/security/recur-tw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recur-tw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recur.tw/
- group: docs
  title: ''
  type: Documentation
  url: https://recur.tw/docs/guides
- group: docs
  title: ''
  type: APIReference
  url: https://recur.tw/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://recur.tw/pricing
- group: company
  title: ''
  type: Blog
  url: https://recur.tw/blog
- group: operate
  title: ''
  type: Support
  url: https://recur.tw/resources
created: '2026-11-22'
description: Recur is a Taiwan‑based subscription and payment platform designed for creators, educators, and developers. It offers multiple monetisation models including monthly subscriptions, one‑time purchases, sponsorships, point‑based systems, and API‑driven usage billing. The service provides integrated tools for payments, analytics, automation, e‑invoices, and community engagement, targeting creators who want an all‑in‑one solution to manage digital products and revenue.
image: https://recur.tw/api/og?title=%E5%B0%88%E7%82%BA%E5%8F%B0%E7%81%A3%E5%89%B5%E4%BD%9C%E8%80%85%E6%89%93%E9%80%A0%E7%9A%84%E8%A8%82%E9%96%B1%E6%94%B6%E8%B2%BB%E5%B9%B3%E5%8F%B0&description=%E8%A8%82%E9%96%B1%E5%88%B6%E3%80%81%E4%B8%80%E6%AC%A1%E6%80%A7%E8%B3%BC%E8%B2%B7%E3%80%81%E8%B4%8A%E5%8A%A9%E6%89%93%E8%B3%9E%EF%BC%8C%E4%B8%80%E5%80%8B%E5%B9%B3%E5%8F%B0%E6%90%9E%E5%AE%9A%E6%89%80%E6%9C%89%E6%95%B8%E4%BD%8D%E5%95%86%E6%A5%AD%E6%A8%A1%E5%BC%8F&token=89e918bc1005a92149571ae49fec94efd17f3d5debc2c8d895c5f43151b2f9d0
json_schemas:
- name: CheckoutSession
  property_count: 14
  slug: recur-tw-checkout-session
- name: CreateCheckoutSessionRequest
  property_count: 10
  slug: recur-tw-create-checkout-session-request
- name: CreateCheckoutSessionResponse
  property_count: 7
  slug: recur-tw-create-checkout-session-response
- name: Product
  property_count: 12
  slug: recur-tw-product
- name: Subscription
  property_count: 22
  slug: recur-tw-subscription
- name: SwitchPreviewResponse
  property_count: 15
  slug: recur-tw-switch-preview-response
jsonld:
- class_count: 25
  name: Recur Tw Context
  property_count: 91
  slug: recur-tw-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.recur.tw.
  name: Recur MCP Server
  slug: recur-tw-mcp-yml
modified: '2026-11-22'
name: Recur
nav: Providers
network: true
overview: 'Recur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Checkout Sessions API, Products API, Subscription Schedules API, and 2 more. Tagged areas include Subscription, Payments, Creator Economy, Taiwan, and Software-as-a-Service.


  The Recur catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recur''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: Recur Plans Pricing
  plan_count: 2
  slug: recur-tw-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Recur API Rules
  rule_count: 73
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 3
  slug: recur-tw-rules
scopes:
- name: Recur Scopes
  scope_count: 13
  slug: recur-tw-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Recur Authentication
  slug: recur-tw-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Recur Domain Security
  slug: recur-tw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: recur-tw-checkout-session-lifecycle
  slug: recur-tw-checkout-session-lifecycle
  url: https://artifacts.apis.io/recur-tw/skills/recur-tw-checkout-session-lifecycle.md
- name: recur-tw-subscription-switching
  slug: recur-tw-subscription-switching
  url: https://artifacts.apis.io/recur-tw/skills/recur-tw-subscription-switching.md
slug: recur-tw
tags:
- Subscription
- Payments
- Creator Economy
- Taiwan
- Software-as-a-Service
website: https://recur.tw/
---
