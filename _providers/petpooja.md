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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Petpooja Agentic Access
  operation_count: 4
  slug: petpooja-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://qle1yy2ydc.execute-api.ap-southeast-1.amazonaws.com/V1
  baseurl_source: declared
  description: Fetch a mapped restaurant's menu / catalog from Petpooja.
  name: Petpooja Menu API
  slug: petpooja-menu-api
- baseURL: https://qle1yy2ydc.execute-api.ap-southeast-1.amazonaws.com/V1
  baseurl_source: declared
  description: Push online orders into the Petpooja POS.
  name: Petpooja Orders API
  slug: petpooja-orders-api
- baseURL: https://qle1yy2ydc.execute-api.ap-southeast-1.amazonaws.com/V1
  baseurl_source: declared
  description: Item stock and availability.
  name: Petpooja Stock API
  slug: petpooja-stock-api
- baseURL: https://qle1yy2ydc.execute-api.ap-southeast-1.amazonaws.com/V1
  baseurl_source: declared
  description: Store / restaurant online-ordering availability.
  name: Petpooja Stores API
  slug: petpooja-stores-api
artifact_total: 25
collections:
- collection_type: open
  name: Petpooja Online Ordering Menu API
  slug: open-petpooja-menu-api
- collection_type: open
  name: Petpooja Online Ordering Menu Orders API
  slug: open-petpooja-orders-api
- collection_type: open
  name: Petpooja Online Ordering Menu Stock API
  slug: open-petpooja-stock-api
- collection_type: open
  name: Petpooja Online Ordering Menu Stores API
  slug: open-petpooja-stores-api
- collection_type: open
  name: Petpooja Online Ordering API
  slug: open-petpooja
common:
- group: agent
  href: https://artifacts.apis.io/petpooja/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/petpooja/rules/petpooja-rules.yml
  title: ''
  type: Spectral
  url: rules/petpooja-rules.yml
- group: design
  href: https://artifacts.apis.io/petpooja/json-ld/petpooja-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/petpooja-context.jsonld
- group: design
  href: https://artifacts.apis.io/petpooja/vocabulary/petpooja-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/petpooja-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/petpooja/data-model/petpooja-data-model.yml
  title: ''
  type: DataModel
  url: data-model/petpooja-data-model.yml
- group: design
  href: https://artifacts.apis.io/petpooja/conformance/petpooja-conformance.yml
  title: ''
  type: Conformance
  url: conformance/petpooja-conformance.yml
- group: agent
  href: https://artifacts.apis.io/petpooja/llms/petpooja-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petpooja-llms.txt
- group: auth
  href: https://artifacts.apis.io/petpooja/well-known/petpooja-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/petpooja-security.txt
- group: agent
  href: https://artifacts.apis.io/petpooja/well-known/petpooja-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petpooja-well-known.yml
- group: other
  href: https://artifacts.apis.io/petpooja/hosts/petpooja-hosts.yml
  title: ''
  type: Hosts
  url: hosts/petpooja-hosts.yml
- group: other
  href: https://artifacts.apis.io/petpooja/vendors/petpooja-vendors.yml
  title: ''
  type: Vendors
  url: vendors/petpooja-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.petpooja.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.petpooja.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.petpooja.com/poss/support
- group: auth
  title: ''
  type: Security
  url: https://www.petpooja.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petpooja.com/privacy-and-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.petpooja.com/poss/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.petpooja.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.petpooja.com/feed/
- group: agent
  href: https://artifacts.apis.io/petpooja/agentic-access/petpooja-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/petpooja-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/petpooja/security/petpooja-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/petpooja-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/petpooja/security/petpooja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petpooja-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/petpooja/authentication/petpooja-authentication.yml
  title: ''
  type: Authentication
  url: authentication/petpooja-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.petpooja.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.petpooja.com/poss
- group: operate
  title: ''
  type: Support
  url: https://www.petpooja.com/poss/support
- group: docs
  title: ''
  type: Documentation
  url: https://onlineorderingapisv210.docs.apiary.io/
- group: commercial
  href: https://artifacts.apis.io/petpooja/plans/petpooja-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/petpooja-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/petpooja/rate-limits/petpooja-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/petpooja-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/petpooja/finops/petpooja-finops.yml
  title: ''
  type: FinOps
  url: finops/petpooja-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Docs host https://onlineorderingapisv210.docs.apiary.io/ returns 403, blocking access to OpenAPI spec.
  evidence:
  - status: 403
    url: https://onlineorderingapisv210.docs.apiary.io/
  reason: auth-required
  state: gated
created: '2026-06-21'
description: Petpooja is a restaurant point-of-sale (POS) and management platform serving 75,000+ restaurants across India, the Middle East, Canada, and South Africa. Its Online Ordering API lets aggregators and partner ordering platforms sync a restaurant's menu/catalog, push orders into the Petpooja POS, receive order-status callbacks, and toggle item stock and store availability.
finops:
- has_sources: true
  method: generated
  name: Petpooja Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: petpooja-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petpooja.png
json_schemas:
- name: FetchMenuRequest
  property_count: 1
  slug: petpooja-fetch-menu-request
- name: GenericResponse
  property_count: 2
  slug: petpooja-generic-response
- name: ItemStockRequest
  property_count: 5
  slug: petpooja-item-stock-request
- name: MenuResponse
  property_count: 12
  slug: petpooja-menu-response
- name: SaveOrderRequest
  property_count: 6
  slug: petpooja-save-order-request
- name: SaveOrderResponse
  property_count: 5
  slug: petpooja-save-order-response
- name: StoreStatusRequest
  property_count: 4
  slug: petpooja-store-status-request
jsonld:
- class_count: 14
  name: Petpooja Context
  property_count: 60
  slug: petpooja-context
layout: provider
modified: '2026-10-06'
name: Petpooja
nav: Providers
network: true
overview: 'Petpooja publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Menu API, Orders API, Stock API, and 1 more. Tagged areas include Restaurant, Point-of-Sale, Online Ordering, Menus, and Food Delivery.


  The Petpooja catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Petpooja''s developer surface includes support, pricing, engineering blog, authentication, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Petpooja Plans Pricing
  plan_count: 3
  slug: petpooja-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Petpooja Rate Limits
  slug: petpooja-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Petpooja API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: petpooja-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 16.7
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/petpooja/petpooja-2026-09-02T151119.png
security:
- kind: authentication
  name: Petpooja Authentication
  slug: petpooja-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Petpooja Domain Security
  slug: petpooja-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Petpooja Vulnerability Disclosure
  slug: petpooja-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: petpooja
tags:
- Restaurant
- Point-of-Sale
- Online Ordering
- Menus
- Food Delivery
website: https://www.petpooja.com
---
