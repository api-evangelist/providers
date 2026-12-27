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
    error_semantics: verified
    event_surface_described: false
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.instock.com/v1
  baseurl_source: declared
  description: 'Instock is using the term `article` to describe unique product or SKU managed by Instock ASRS. Articles resource is mostly managed by you as a client of Instock API. Article data is shared across all '
  name: Instock Articles API
  slug: instock-articles-api
- baseURL: https://api.instock.com/v1
  baseurl_source: declared
  description: Inventory resource returns data on the current quantity of article(s) that your organization has uploaded, use it to track articles that are low in stock or out-of-stock and require replenishment in s
  name: Instock Inventory API
  slug: instock-inventory-api
- baseURL: https://api.instock.com/v1
  baseurl_source: declared
  description: 'Moves allow to retrieve data on article(s) flow in and out of of a particular site owned by your organization. List moves of all articles or retrieve them for a single article. **Note**: Refine your s'
  name: Instock Moves API
  slug: instock-moves-api
- baseURL: https://api.instock.com/v1
  baseurl_source: declared
  description: 'Intentions of users of Instock ASRS are represented by `orders` structure. Orders resource allows: * create/update/retrieve records for picking of goods from the ASRS (`customer` orders) * retrieve-on'
  name: Instock Orders API
  slug: instock-orders-api
- baseURL: https://api.instock.com/v1
  baseurl_source: declared
  description: Fulfillment of orders by associates and ASRS is split into chunks called `ordertasks`. An `ordertask` can represent a picking of several lines of customer order, for example. Each ordertask correspond
  name: Instock Ordertasks API
  slug: instock-ordertasks-api
- baseURL: https://api.instock.com/v1
  baseurl_source: declared
  description: Each Instock site (or just site) represents a single instance of Instock ASRS. Such instance can represent either physical installation of ASRS or a simulation in sandbox environment. Organization may
  name: Instock Sites API
  slug: instock-sites-api
artifact_total: 18
collections:
- collection_type: open
  name: Instock API reference Articles API
  slug: open-instock-articles-api
- collection_type: open
  name: Instock API reference Articles Inventory API
  slug: open-instock-inventory-api
- collection_type: open
  name: Instock API reference Articles Moves API
  slug: open-instock-moves-api
- collection_type: open
  name: Instock API reference Articles Orders API
  slug: open-instock-orders-api
- collection_type: open
  name: Instock API reference Articles Ordertasks API
  slug: open-instock-ordertasks-api
- collection_type: open
  name: Instock API reference Articles Sites API
  slug: open-instock-sites-api
common:
- group: other
  href: https://artifacts.apis.io/instock/capabilities/instock-capability-edges.yml
  title: Instock Business Capability Map
  type: CapabilityMap
  url: capabilities/instock-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/instock/security/instock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instock/authentication/instock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instock-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://instock.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://instock.com/en/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://instock.com/en/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://instock.com/en/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://instock.com/en/docs/getting-started/
- group: start
  title: ''
  type: Login
  url: https://cloud.instock.com/sign-in/
- group: operate
  title: ''
  type: Support
  url: https://instock.com/en/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instock.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://instock.com/en/news/
- group: company
  title: ''
  type: Careers
  url: https://instock.com/en/careers/
- group: design
  href: https://artifacts.apis.io/instock/conventions/instock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instock-conventions.yml
- group: design
  href: https://artifacts.apis.io/instock/errors/instock-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/instock-error-codes.yml
- group: design
  href: https://artifacts.apis.io/instock/lifecycle/instock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/instock/conformance/instock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instock-conformance.yml
- group: design
  href: https://artifacts.apis.io/instock/data-model/instock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instock-data-model.yml
- group: start
  href: https://artifacts.apis.io/instock/sandbox/instock-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/instock-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/instock/mcp/instock-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/instock-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instock/llms/instock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instock-llms.txt
- group: agent
  href: https://artifacts.apis.io/instock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/instock/overlays/instock-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instock-openapi-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/instock/openapi/_original/instock-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/instock-openapi.json
- group: other
  href: https://artifacts.apis.io/instock/privacy/instock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instock-privacy-policy.yml
created: '2026-07-17'
description: 'Instock is a robotics company delivering a goods-to-person automated storage and retrieval system (ASRS) as a fulfillment robotics-as-a-service (RaaS) offering. The system pairs a static "Grid" racking framework, stackable "Bins", and autonomous three-dimensional "Robots" with "Incloud", a cloud software platform that orchestrates warehouse fulfillment operations. Instock publishes a REST-based HTTP API (Incloud) that lets a customer''s host systems (PIM/IMS/OMS) integrate with the ASRS: managing sites, uploading articles (SKUs), creating and advancing customer orders, tracking order tasks, and reading inventory and article moves. The API accepts and returns JSON, uses Bearer-token (JWT) authentication issued during onboarding, cursor-based pagination, snake_case properties, and RFC 3339 timestamps. Instock was surfaced as a portfolio company of Lux Capital. Sector: robotics / warehouse automation.'
image: https://instock.com/en/images/logo.svg
layout: provider
modified: '2026-07-19'
name: Instock
nav: Providers
network: true
overview: 'Instock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Articles API, Inventory API, Moves API, and 3 more. Tagged areas include Company, Robotics, Warehouse Automation, Fulfillment, and Logistics.


  The Instock catalog on APIs.io includes 1 Spectral governance ruleset.


  Instock''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, sandbox, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Instock API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 2
  slug: instock-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.94
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 41.9
  provenance:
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instock/instock-2026-07-25T222617.png
security:
- kind: authentication
  name: Instock Authentication
  slug: instock-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Instock Domain Security
  slug: instock-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: Create and fulfill a customer order
  slug: instock-create-and-fulfill-order
  url: https://artifacts.apis.io/instock/skills/instock-create-and-fulfill-order.md
- name: Onboard articles (SKUs) into Instock
  slug: instock-onboard-articles
  url: https://artifacts.apis.io/instock/skills/instock-onboard-articles.md
- name: Track inventory and article moves
  slug: instock-track-inventory-and-moves
  url: https://artifacts.apis.io/instock/skills/instock-track-inventory-and-moves.md
slug: instock
tags:
- Company
- Robotics
- Warehouse Automation
- Fulfillment
- Logistics
- ASRS
- Supply Chain
- Inventory
website: https://instock.com
---
