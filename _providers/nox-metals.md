---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Nox Metals Agentic Access
  operation_count: 17
  slug: nox-metals-agentic-access
  summary_line: 17 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The Health API from Nox Metals, for health.
  name: Nox Metals Health API
  slug: nox-metals-health-api
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The Materials API from Nox Metals, for materials.
  name: Nox Metals Materials API
  slug: nox-metals-materials-api
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The NoxDrops API from Nox Metals, for noxdrops.
  name: Nox Metals Nox Drops API
  slug: nox-metals-noxdrops-api
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The Orders API from Nox Metals, for orders.
  name: Nox Metals Orders API
  slug: nox-metals-orders-api
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The Prices API from Nox Metals, for prices.
  name: Nox Metals Prices API
  slug: nox-metals-prices-api
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The RFQs API from Nox Metals, for rfqs.
  name: Nox Metals RFQs API
  slug: nox-metals-rfqs-api
- baseURL: https://developer-api.noxmetals.com
  baseurl_source: declared
  description: The Webhooks API from Nox Metals, for webhooks.
  name: Nox Metals Webhooks API
  slug: nox-metals-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Nox Metals Webhooks
  slug: nox-metals-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/nox-metals/agentic-access/nox-metals-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nox-metals-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nox-metals/rate-limits/nox-metals-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nox-metals-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/rules/nox-metals-rules.yml
  title: ''
  type: Spectral
  url: rules/nox-metals-rules.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/json-ld/nox-metals-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nox-metals-context.jsonld
- group: design
  href: https://artifacts.apis.io/nox-metals/vocabulary/nox-metals-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nox-metals-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nox-metals/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/asyncapi/nox-metals-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nox-metals-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/data-model/nox-metals-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nox-metals-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nox-metals/changelog/nox-metals-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nox-metals-changelog.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/conventions/nox-metals-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nox-metals-conventions.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/conventions/nox-metals-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nox-metals-conventions.yml
- group: start
  href: https://artifacts.apis.io/nox-metals/sandbox/nox-metals-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nox-metals-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nox-metals/scopes/nox-metals-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nox-metals-scopes.yml
- group: operate
  href: https://artifacts.apis.io/nox-metals/lifecycle/nox-metals-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nox-metals-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/lifecycle/nox-metals-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nox-metals-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/errors/nox-metals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nox-metals-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nox-metals/conformance/nox-metals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nox-metals-conformance.yml
- group: other
  href: https://artifacts.apis.io/nox-metals/overlays/nox-metals-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nox-metals-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nox-metals/llms/nox-metals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nox-metals-llms.txt
- group: other
  href: https://artifacts.apis.io/nox-metals/hosts/nox-metals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nox-metals-hosts.yml
- group: other
  href: https://artifacts.apis.io/nox-metals/vendors/nox-metals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nox-metals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nox-metals/authentication/nox-metals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nox-metals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nox-metals/security/nox-metals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nox-metals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noxmetals.com
- group: company
  title: ''
  type: Blog
  url: https://noxmetals.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://noxmetals.com/news
- group: docs
  title: ''
  type: APIReference
  url: https://noxmetals.com/api-docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NoxMetals
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noxmetals.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noxmetals.com/terms
- group: other
  title: ''
  type: QualityPolicy
  url: https://noxmetals.com/quality-policy
- group: other
  title: ''
  type: ReturnsPolicy
  url: https://noxmetals.com/returns
- group: company
  title: ''
  type: Careers
  url: https://noxmetals.com/careers
- group: other
  title: ''
  type: Leadership
  url: https://noxmetals.com/team/danny-goldberg
- group: other
  title: ''
  type: Resources
  url: https://noxmetals.com/resources
created: '2026-12-23'
description: Nox Metals is a Ferndale, Michigan metals supplier that sells cut-to-size aluminum plate (5000-series mold, 6061, 7050, 7075), aluminum flat and round bar, stainless steel and Inconel round bar, with DFARS mill certification and nationwide shipping from a single ISO 9001:2015 facility. Customers upload parts, receive instant pricing with saw-cut lead times, and order on terms or by card; the plant is orchestrated by Factos, the company's own AI-powered factory operating system that nests plates, schedules saws and robots, and tracks remnants through NoxDrops. A public JSON/HTTPS Partner API exposes RFQs, orders, materials, prices, webhooks and NoxDrops so buyers and ERP systems can quote and order metal programmatically.
image: https://noxmetals.com/opengraph-image.jpg?opengraph-image.0nhbifw4f8cie.jpg
json_schemas:
- name: CreateRfqDto
  property_count: 9
  slug: nox-metals-create-rfq-dto
- name: CreateRfqItemDto
  property_count: 25
  slug: nox-metals-create-rfq-item-dto
- name: DropDto
  property_count: 14
  slug: nox-metals-drop-dto
- name: DropQuoteDto
  property_count: 23
  slug: nox-metals-drop-quote-dto
- name: OrderDto
  property_count: 12
  slug: nox-metals-order-dto
- name: RfqDetailDto
  property_count: 22
  slug: nox-metals-rfq-detail-dto
jsonld:
- class_count: 58
  name: Nox Metals Context
  property_count: 172
  slug: nox-metals-context
layout: provider
modified: '2026-12-25'
name: Nox Metals
nav: Providers
network: true
overview: 'Nox Metals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health API, Materials API, Nox Drops API, and 4 more. Tagged areas include Company, Aluminum, Metals Supplier, Cut-to-Size Metal, and Industrial Materials.


  The Nox Metals catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Nox Metals'' developer surface includes changelog, sandbox, authentication, engineering blog, API reference, and 30 more developer resources.'
plans:
- name: Nox Metals Plans Pricing
  plan_count: 0
  slug: nox-metals-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Nox Metals Rate Limits
  slug: nox-metals-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Nox Metals API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 4
  slug: nox-metals-rules
scopes:
- name: Nox Metals Scopes
  scope_count: 2
  slug: nox-metals-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.4
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 70.0
    developer_ergonomics: 29.7
    discoverability: 76.8
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nox Metals Authentication
  slug: nox-metals-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nox Metals Domain Security
  slug: nox-metals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: quick-price-lookup
  slug: nox-metals-quick-price-lookup
  url: https://artifacts.apis.io/nox-metals/skills/nox-metals-quick-price-lookup.md
- name: quote-and-order-noxdrops
  slug: nox-metals-quote-and-order-noxdrops
  url: https://artifacts.apis.io/nox-metals/skills/nox-metals-quote-and-order-noxdrops.md
- name: register-webhook-listener
  slug: nox-metals-register-webhook-listener
  url: https://artifacts.apis.io/nox-metals/skills/nox-metals-register-webhook-listener.md
- name: submit-rfq-cut-plate-and-order
  slug: nox-metals-submit-rfq-cut-plate-and-order
  url: https://artifacts.apis.io/nox-metals/skills/nox-metals-submit-rfq-cut-plate-and-order.md
slug: nox-metals
tags:
- Company
- Aluminum
- Metals Supplier
- Cut-to-Size Metal
- Industrial Materials
- Manufacturing
- Fabrication
- Supply Chain
website: https://noxmetals.com
---
