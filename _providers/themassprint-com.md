---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: themassprint-com Agentic Access
  operation_count: 12
  slug: themassprint-com-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://themassprint.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog API from themassprint-com — 1 operation(s) for catalog.
  name: themassprint-com Catalog API
  phrasing_intents:
  - id: getV1Catalog
    intent: List print-on-demand SKUs and prices
    question: What book formats and prices does the print-on-demand service offer?
  phrasing_ops: 1
  slug: themassprint-com-catalog-api
- baseURL: https://themassprint.com
  baseurl_source: declared
  description: The Enterprise API from themassprint-com — 1 operation(s) for enterprise.
  name: themassprint-com Enterprise API
  phrasing_intents:
  - id: postV1EnterpriseApply
    intent: Apply for an invoiced enterprise account
    question: How do I apply for an enterprise account billed by invoice?
  phrasing_ops: 1
  slug: themassprint-com-enterprise-api
- baseURL: https://themassprint.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from themassprint-com — 1 operation(s) for health.
  name: themassprint-com Health API
  phrasing_intents:
  - id: getV1Health
    intent: Check the service liveness
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: themassprint-com-health-api
- baseURL: https://themassprint.com
  baseurl_source: declared
  description: The Orders API from themassprint-com — 3 operation(s) for orders.
  name: themassprint-com Orders API
  phrasing_intents:
  - id: postV1Orders
    intent: Create a print order
    question: How do I order a printed storybook from a PDF?
  - id: getV1OrdersById
    intent: Check an order's status and tracking
    question: Has my order been shipped yet?
  - id: postV1OrdersByIdCancel
    intent: Cancel an order
    question: Can I cancel an order before it ships?
  phrasing_ops: 3
  slug: themassprint-com-orders-api
- baseURL: https://themassprint.com
  baseurl_source: declared
  description: The Uploads API from themassprint-com — 3 operation(s) for uploads.
  name: themassprint-com Uploads API
  phrasing_intents:
  - id: postV1Uploads
    intent: Start a PDF upload
    question: How do I begin uploading a PDF for a printed storybook?
  - id: putV1UploadsByIdContent
    intent: Upload PDF bytes to an upload
    question: How do I upload the actual PDF bytes to an upload?
  - id: getV1UploadsByIdValidation
    intent: Get the validation report for an upload
    question: Did my uploaded PDF pass validation?
  phrasing_ops: 3
  slug: themassprint-com-uploads-api
- baseURL: https://themassprint.com
  baseurl_source: declared
  description: The Webhook Endpoints API from themassprint-com — 2 operation(s) for webhook endpoints.
  name: themassprint-com Webhook Endpoints API
  phrasing_intents:
  - id: postV1WebhookEndpoints
    intent: Register a status callback URL
    question: How do I get status updates sent to my own server when a print job completes?
  - id: getV1WebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are registered for my account?
  - id: deleteV1WebhookEndpointsById
    intent: Deactivate a webhook endpoint
    question: How do I stop sending status updates to a webhook I no longer use?
  phrasing_ops: 3
  slug: themassprint-com-webhook-endpoints-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/themassprint-com/capabilities/themassprint-com-capability-edges.yml
  title: themassprint-com Business Capability Map
  type: CapabilityMap
  url: capabilities/themassprint-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/themassprint-com/agentic-access/themassprint-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/themassprint-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/themassprint-com/rate-limits/themassprint-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/themassprint-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/themassprint-com/plans/themassprint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/themassprint-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/themassprint-com/rules/themassprint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/themassprint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/themassprint-com/json-ld/themassprint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/themassprint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/themassprint-com/vocabulary/themassprint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/themassprint-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/themassprint-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/themassprint-com/data-model/themassprint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/themassprint-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/themassprint-com/authentication/themassprint-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/themassprint-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/themassprint-com/errors/themassprint-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/themassprint-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/themassprint-com/conformance/themassprint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/themassprint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/themassprint-com/llms/themassprint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/themassprint-com-llms.txt
- group: build
  href: https://artifacts.apis.io/themassprint-com/mcp/themassprint-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/themassprint-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/themassprint-com/mcp/themassprint-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/themassprint-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/themassprint-com/hosts/themassprint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/themassprint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/themassprint-com/vendors/themassprint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/themassprint-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/themassprint-com/security/themassprint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themassprint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://themassprint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://themassprint.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://themassprint.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://themassprint.com/docs
- group: operate
  title: ''
  type: Support
  url: https://themassprint.com/login
- group: start
  title: ''
  type: SignUp
  url: https://themassprint.com/order
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://themassprint.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: massprint provides a print‑on‑demand API that lets developers upload a PDF and receive a printed storybook delivered to a door in India. Built for AI agents, the service offers an MCP endpoint and a REST API, with optional Razorpay payment links. It supports multiple SKUs such as paperback, hardcover, stickers and greeting cards, and includes tracking, order status, and enterprise options.
finops:
- has_sources: true
  method: derived
  name: themassprint-com Finops
  primary_unit: ''
  service_category: ''
  slug: themassprint-com-finops
  template: true
image: https://themassprint.com/favicon.svg
json_schemas:
- name: Address
  property_count: 7
  slug: themassprint-com-address
- name: Order
  property_count: 16
  slug: themassprint-com-order
- name: UploadValidation
  property_count: 2
  slug: themassprint-com-upload-validation
jsonld:
- class_count: 6
  name: Themassprint Com Context
  property_count: 35
  slug: themassprint-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at themassprint.com.
  name: themassprint-com MCP Server
  slug: themassprint-com-mcp-yml
modified: '2026-10-31'
name: themassprint-com
nav: Providers
network: true
overview: 'themassprint-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalog API, Enterprise API, Health API, and 3 more. Tagged areas include Print on Demand, AI Agents, E-Commerce, and India.


  The themassprint-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  themassprint-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, and 19 more developer resources.'
plans:
- name: themassprint-com Plans Pricing
  plan_count: 3
  slug: themassprint-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: themassprint-com Rate Limits
  slug: themassprint-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: themassprint-com API Rules
  rule_count: 9
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 0
  slug: themassprint-com-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.59
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.0
    catalog_earned_first_party: 20.0
    catalog_gap: 38.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 19.7
    contract_quality: 68.1
    developer_ergonomics: 50.5
    discoverability: 66.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/themassprint-com/themassprint-com-2026-11-03T144622.png
security:
- kind: authentication
  name: themassprint-com Authentication
  slug: themassprint-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: themassprint-com Domain Security
  slug: themassprint-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: print-book
  slug: themassprint-com-print-book
  url: https://artifacts.apis.io/themassprint-com/skills/themassprint-com-print-book.md
slug: themassprint-com
tags:
- Print on Demand
- AI Agents
- E-Commerce
- India
website: https://themassprint.com/
---
