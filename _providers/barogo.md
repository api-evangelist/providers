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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Barogo Agentic Access
  operation_count: 21
  slug: barogo-agentic-access
  summary_line: 21 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api-interlocker.gorelas.com
  baseurl_source: declared
  description: 상점 배달 권역 / 불가 구역 / 할증 구역 조회
  name: Barogo Areas API
  slug: barogo-areas-api
- baseURL: https://api-interlocker.gorelas.com
  baseurl_source: declared
  description: 배달대행사 배달 수행 상태 조회
  name: Barogo Delivery API
  slug: barogo-delivery-api
- baseURL: https://api-interlocker.gorelas.com
  baseurl_source: declared
  description: 상점 예치금(Cash, Money) 잔액 조회
  name: Barogo Deposits API
  slug: barogo-deposits-api
- baseURL: https://api-interlocker.gorelas.com
  baseurl_source: declared
  description: 주문 접수 / 조회 / 수정 / 취소 및 배달 가능 여부·요금 조회
  name: Barogo Orders API
  slug: barogo-orders-api
- baseURL: https://api-interlocker.gorelas.com
  baseurl_source: declared
  description: 상점 조회 및 주문 제휴사 ↔ 고릴라 상점 매핑
  name: Barogo Stores API
  slug: barogo-stores-api
artifact_total: 21
asyncapis:
- description: ''
  name: Barogo Gorela Webhooks
  slug: barogo-gorela-webhooks
collections:
- collection_type: open
  name: Barogo Gorela Order Agency Areas API
  slug: open-barogo-areas-api
- collection_type: open
  name: Barogo Gorela Order Agency Delivery API
  slug: open-barogo-delivery-api
- collection_type: open
  name: Barogo Gorela Order Agency Deposits API
  slug: open-barogo-deposits-api
- collection_type: open
  name: Barogo Gorela Callback (Webhook) API
  slug: open-barogo-gorela-callbacks
- collection_type: open
  name: Barogo Gorela Order Agency Orders API
  slug: open-barogo-orders-api
- collection_type: open
  name: Barogo Gorela Order Agency Stores API
  slug: open-barogo-stores-api
common:
- group: other
  href: https://artifacts.apis.io/barogo/capabilities/barogo-capability-edges.yml
  title: Barogo Business Capability Map
  type: CapabilityMap
  url: capabilities/barogo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/barogo/overlays/barogo-gorela-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barogo-gorela-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.barogo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gorelas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gorelas.com/api-doc/request
- group: docs
  title: ''
  type: APIReference
  url: https://developer.gorelas.com/api-docs-md/index.md
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.gorelas.com/api-docs-md/index.md#연동-가이드
- group: start
  title: ''
  type: SignUp
  url: https://developer.gorelas.com/linkage
- group: operate
  title: ''
  type: Support
  url: mailto:tech_poc@barogo.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BarogoDevelopers
- group: company
  title: ''
  type: Blog
  url: https://m.blog.naver.com/PostList.nhn?blogId=barogo_info
- group: company
  title: ''
  type: News
  url: https://www.barogo.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.barogo.com/policy/delivery
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.barogo.com/policy/privacy
- group: commercial
  title: ''
  type: LocationBasedServicesTerms
  url: https://www.barogo.com/policy/locationbased
- group: start
  title: ''
  type: Console
  url: https://admin.gorelas.com
- group: auth
  href: https://artifacts.apis.io/barogo/authentication/barogo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/barogo-authentication.yml
- group: design
  href: https://artifacts.apis.io/barogo/conventions/barogo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/barogo-conventions.yml
- group: design
  href: https://artifacts.apis.io/barogo/errors/barogo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/barogo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/barogo/lifecycle/barogo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/barogo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/barogo/conformance/barogo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/barogo-conformance.yml
- group: design
  href: https://artifacts.apis.io/barogo/data-model/barogo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/barogo-data-model.yml
- group: start
  href: https://artifacts.apis.io/barogo/sandbox/barogo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/barogo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/barogo/asyncapi/barogo-gorela-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/barogo-gorela-webhooks.yml
- group: build
  href: https://artifacts.apis.io/barogo/packages/barogo-packages.yml
  title: ''
  type: Packages
  url: packages/barogo-packages.yml
- group: agent
  href: https://artifacts.apis.io/barogo/mcp/barogo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/barogo-mcp.yml
- group: build
  href: https://artifacts.apis.io/barogo/mcp/barogo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/barogo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/barogo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/barogo/llms/barogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/barogo-llms.txt
- group: agent
  href: https://artifacts.apis.io/barogo/well-known/barogo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/barogo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/barogo/agentic-access/barogo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/barogo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/barogo/security/barogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barogo-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/barogo-stock
- group: commercial
  href: https://artifacts.apis.io/barogo/terms/barogo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barogo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barogo/privacy/barogo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barogo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barogo/eligibility/barogo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barogo-eligibility.yml
created: '2026-08-06'
description: Barogo (바로고) is a South Korean last-mile delivery platform founded in 2014 and headquartered in Gangnam-gu, Seoul. It operates a nationwide two-wheeler dispatch network for food and goods, with rider, merchant and hub-manager apps and a store POS program, and counts McDonald's, Burger King, KFC, Krispy Kreme, Baskin Robbins and Dunkin among its clients. Its developer-facing product is Gorela (고릴라), a delivery-brokerage platform that sits between an "order agency" — a POS, marketplace or commerce platform that takes the customer's order — and the delivery agencies that assign riders. The Gorela API covers fare quoting and serviceability, order intake in fixed-fare and flexible-fare modes, order read/amend/cancel, store mapping, prepaid store balances, delivery-agency status and delivery zones, plus twenty callbacks pushed back to the partner as an order fans out into its child deliveries.
image: https://www.barogo.com/images/common/logo.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 1 tool listed.
  name: Barogo MCP Server
  slug: gorela-developer-mcp-server
modified: '2026-08-06'
name: Barogo
nav: Providers
network: true
overview: 'Barogo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Areas API, Delivery API, Deposits API, and 2 more. Tagged areas include Company, Delivery, Logistics, Last Mile Delivery, and Food Delivery.


  The Barogo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Barogo''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, product news, and 29 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Barogo API Rules
  rule_count: 73
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 1
  slug: barogo-rules
score:
  band: developing
  composite: 40.6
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
    base: 40.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.59
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 66.9
    developer_ergonomics: 39.0
    discoverability: 67.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
screenshot: https://apis.io/screenshots/barogo/barogo-2026-08-07T162156.png
security:
- kind: authentication
  name: Barogo Authentication
  slug: barogo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Barogo Domain Security
  slug: barogo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: Amend or cancel a Barogo Gorela order in flight
  slug: barogo-amend-or-cancel-an-order
  url: https://artifacts.apis.io/barogo/skills/barogo-amend-or-cancel-an-order.md
- name: Map a merchant store into Barogo Gorela
  slug: barogo-map-a-store
  url: https://artifacts.apis.io/barogo/skills/barogo-map-a-store.md
- name: Quote and place a Barogo Gorela delivery order
  slug: barogo-quote-and-place-order
  url: https://artifacts.apis.io/barogo/skills/barogo-quote-and-place-order.md
- name: Receive and reconcile Barogo Gorela delivery callbacks
  slug: barogo-receive-delivery-callbacks
  url: https://artifacts.apis.io/barogo/skills/barogo-receive-delivery-callbacks.md
slug: barogo
tags:
- Company
- Delivery
- Logistics
- Last Mile Delivery
- Food Delivery
- Couriers
- Fulfillment
- Order
- Webhook
- South Korea
- Transportation
- Marketplace
website: https://www.barogo.com/
---
