---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Leafly Agentic Access
  operation_count: 5
  slug: leafly-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- description: Order (Reservations) API that lets any cannabis POS provider integrate Leafly online orders into its own system, taking ownership of the order integration rather than relying on a bespoke Leafly-built
  name: Leafly Order API
  slug: leafly-order-api
- baseURL: https://api.leafly.com/v2/menu_integration
  baseurl_source: declared
  description: The Menu API from Leafly — 2 operation(s) for menu.
  name: Leafly Menu API
  slug: leafly-menu-api
- baseURL: https://api.leafly.com/v2/menu_integration
  baseurl_source: declared
  description: The Status API from Leafly — 1 operation(s) for status.
  name: Leafly Status API
  slug: leafly-status-api
artifact_total: 13
collections:
- collection_type: open
  name: Leafly Integration Menu API
  slug: open-leafly-menu-api
- collection_type: open
  name: Leafly Integration Menu Status API
  slug: open-leafly-status-api
common:
- group: other
  href: https://artifacts.apis.io/leafly/capabilities/leafly-capability-edges.yml
  title: Leafly Business Capability Map
  type: CapabilityMap
  url: capabilities/leafly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leafly/agentic-access/leafly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leafly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leafly/security/leafly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leafly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/leafly/authentication/leafly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leafly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leafly/scopes/leafly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leafly-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.leafly.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leafly.io/menu-integration-docs/v2.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leafly
- group: start
  title: ''
  type: Signup
  url: https://success.leafly.com/retail
- group: operate
  title: ''
  type: Support
  url: https://help.leafly.com/hc/en-us/categories/20959505132051-Developer-FAQs
- group: commercial
  href: https://artifacts.apis.io/leafly/plans/leafly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leafly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leafly/rate-limits/leafly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leafly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leafly/finops/leafly-finops.yml
  title: ''
  type: FinOps
  url: finops/leafly-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.leafly.com/feed
created: '2026-07-03'
description: Leafly is a cannabis discovery marketplace where consumers research strains, read reviews, and browse and order from licensed dispensaries and brands. For retailers and point-of-sale (POS) providers, Leafly exposes a documented Menu Integration API that keeps a dispensary's Leafly menu in near-real-time sync with its system of record - pushing product/item data, variants, inventory, pricing, strain, and cannabinoid information - and a partner-gated Order (Reservations) API that lets a POS system receive and manage online orders placed on Leafly. The Menu Integration API is publicly documented (OpenAPI via ReDoc) across V1, V1.1, and V2; the Order API's full specification sits behind Cloudflare Access and is available to onboarded partners. Actual use requires a paid Leafly for Retailers subscription and a Leafly-issued menu integration key - there is no self-serve public signup or consumer-facing data API.
finops:
- has_sources: true
  method: generated
  name: Leafly Finops
  primary_unit: ''
  service_category: Marketing and Marketplace
  slug: leafly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leafly.png
layout: provider
modified: '2026-07-03'
name: Leafly
nav: Providers
network: true
overview: 'Leafly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Menu API, Status API, and 1 more. Tagged areas include Cannabis, Dispensary, Menu Sync, POS Integration, and Retail.


  The Leafly catalog on APIs.io includes 1 Spectral governance ruleset.


  Leafly''s developer surface includes authentication, documentation, signup flow, support, engineering blog, and 9 more developer resources.'
plans:
- name: Leafly Plans Pricing
  plan_count: 2
  slug: leafly-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Leafly Rate Limits
  slug: leafly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Leafly API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: leafly-rules
scopes:
- name: Leafly Scopes
  scope_count: 0
  slug: leafly-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/leafly/leafly-2026-07-25T224732.png
security:
- kind: authentication
  name: Leafly Authentication
  slug: leafly-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Leafly Domain Security
  slug: leafly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: leafly
tags:
- Cannabis
- Dispensary
- Menu Sync
- POS Integration
- Retail
- Marketplace
- Strain
- E-Commerce
website: https://www.leafly.com
---
