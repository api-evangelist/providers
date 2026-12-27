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
    pagination_ratio: partial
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Eden Farm Agentic Access
  operation_count: 11
  slug: eden-farm-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 2
apis:
- baseURL: https://oapi.edenfarm.id
  baseurl_source: declared
  description: The Address API from Eden Farm, for address.
  name: Eden Farm Address API
  slug: eden-farm-address-api
- baseURL: https://oapi.edenfarm.id
  baseurl_source: declared
  description: The Area API from Eden Farm, for area.
  name: Eden Farm Area API
  slug: eden-farm-area-api
- baseURL: https://oapi.edenfarm.id
  baseurl_source: declared
  description: The Delivery API from Eden Farm, for delivery.
  name: Eden Farm Delivery API
  slug: eden-farm-delivery-api
- baseURL: https://oapi.edenfarm.id
  baseurl_source: declared
  description: The Product API from Eden Farm, for product.
  name: Eden Farm Product API
  slug: eden-farm-product-api
- baseURL: https://oapi.edenfarm.id
  baseurl_source: declared
  description: The Sales API from Eden Farm, for sales.
  name: Eden Farm Sales API
  slug: eden-farm-sales-api
- baseURL: https://oapi.edenfarm.id
  baseurl_source: declared
  description: The Transaction History API from Eden Farm, for transaction history.
  name: Eden Farm Transaction History API
  slug: eden-farm-transaction-history-api
artifact_total: 16
asyncapis:
- description: ''
  name: Eden Farm Webhooks
  slug: eden-farm-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/eden-farm/agentic-access/eden-farm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eden-farm-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eden-farm/rules/eden-farm-rules.yml
  title: ''
  type: Spectral
  url: rules/eden-farm-rules.yml
- group: agent
  href: https://artifacts.apis.io/eden-farm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eden-farm/asyncapi/eden-farm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eden-farm-webhooks.yml
- group: design
  href: https://artifacts.apis.io/eden-farm/conventions/eden-farm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eden-farm-conventions.yml
- group: start
  href: https://artifacts.apis.io/eden-farm/sandbox/eden-farm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eden-farm-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/eden-farm/lifecycle/eden-farm-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/eden-farm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eden-farm/lifecycle/eden-farm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eden-farm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eden-farm/errors/eden-farm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eden-farm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eden-farm/conformance/eden-farm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eden-farm-conformance.yml
- group: other
  href: https://artifacts.apis.io/eden-farm/overlays/eden-farm-open-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eden-farm-open-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eden-farm/hosts/eden-farm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eden-farm-hosts.yml
- group: other
  href: https://artifacts.apis.io/eden-farm/vendors/eden-farm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eden-farm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eden-farm/authentication/eden-farm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eden-farm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eden-farm/security/eden-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eden-farm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edenfarm.id/
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.edenfarm.id/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/14422413
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/EdenFarmId/
created: '2026-12-15'
description: Eden Farm (EdenFarm) is a Jakarta, Indonesia based B2B agriculture supply chain company, founded in 2017 and part of Y Combinator's Summer 2019 batch, that delivers fruits, vegetables and dry goods from farmers directly to restaurants, cafes and other food businesses, cutting out layers of middlemen to stabilise food prices. It publishes an Open API, documented on a Postman-hosted portal at apidoc.edenfarm.id, that lets partner platforms browse products, manage carts and addresses, check out orders and receive order status webhooks, authenticated with an api-key, secret-key and platform identifier issued by its team.
image: https://bookface-images.s3.amazonaws.com/small_logos/d9210fa29ca11f819a8ea21fa11ff29934807fd3.png
layout: provider
modified: '2026-12-15'
name: Eden Farm
nav: Providers
network: true
overview: 'Eden Farm publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Address API, Area API, Delivery API, and 3 more. Tagged areas include Company, Agriculture, AgTech, Supply Chain, and Food.


  The Eden Farm catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Eden Farm''s developer surface includes sandbox, authentication, documentation, and 16 more developer resources.'
plans:
- name: Eden Farm Plans Pricing
  plan_count: 0
  slug: eden-farm-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Eden Farm Rate Limits
  slug: eden-farm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Eden Farm API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: eden-farm-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.83
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.7
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 60.8
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eden Farm Authentication
  slug: eden-farm-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Eden Farm Domain Security
  slug: eden-farm-domain-security
  summary_line: DMARC
skill_count: 3
skills:
- name: eden-farm-browse-catalog-and-sync-products
  slug: eden-farm-browse-catalog-and-sync-products
  url: https://artifacts.apis.io/eden-farm/skills/eden-farm-browse-catalog-and-sync-products.md
- name: eden-farm-manage-delivery-addresses
  slug: eden-farm-manage-delivery-addresses
  url: https://artifacts.apis.io/eden-farm/skills/eden-farm-manage-delivery-addresses.md
- name: eden-farm-place-an-order
  slug: eden-farm-place-an-order
  url: https://artifacts.apis.io/eden-farm/skills/eden-farm-place-an-order.md
slug: eden-farm
tags:
- Company
- Agriculture
- AgTech
- Supply Chain
- Food
- Grocery
- B2B
- Restaurant
- Indonesia
website: https://edenfarm.id/
---
