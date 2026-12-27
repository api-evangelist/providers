---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Vaayu Agentic Access
  operation_count: 12
  slug: vaayu-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 4
apis:
- baseURL: https://api.vaayu.tech/pcf/v1
  baseurl_source: declared
  description: The Beta API from Vaayu, for beta.
  name: Vaayu Beta API
  slug: vaayu-beta-api
- baseURL: https://api.vaayu.tech/pcf/v1
  baseurl_source: declared
  description: The Product Carbon Footprint API from Vaayu, for product carbon footprint.
  name: Vaayu Product Carbon Footprint API
  slug: vaayu-product-carbon-footprint-api
- baseURL: https://api.vaayu.tech/shipment/v1
  baseurl_source: declared
  description: The Shipment API from Vaayu, for shipment.
  name: Vaayu Shipment API
  slug: vaayu-shipment-api
artifact_total: 30
asyncapis:
- description: ''
  name: Vaayu Webhooks
  slug: vaayu-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/vaayu/agentic-access/vaayu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaayu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vaayu/rules/vaayu-rules.yml
  title: ''
  type: Spectral
  url: rules/vaayu-rules.yml
- group: design
  href: https://artifacts.apis.io/vaayu/json-ld/vaayu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vaayu-context.jsonld
- group: design
  href: https://artifacts.apis.io/vaayu/vocabulary/vaayu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaayu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vaayu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vaayu/asyncapi/vaayu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vaayu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vaayu/data-model/vaayu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaayu-data-model.yml
- group: design
  href: https://artifacts.apis.io/vaayu/conventions/vaayu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vaayu-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaayu/conventions/vaayu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaayu-conventions.yml
- group: operate
  href: https://artifacts.apis.io/vaayu/lifecycle/vaayu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vaayu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vaayu/lifecycle/vaayu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vaayu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vaayu/errors/vaayu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaayu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaayu/conformance/vaayu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaayu-conformance.yml
- group: other
  href: https://artifacts.apis.io/vaayu/overlays/vaayu-product-carbon-footprint-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaayu-product-carbon-footprint-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaayu/hosts/vaayu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vaayu-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaayu/vendors/vaayu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vaayu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vaayu/authentication/vaayu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaayu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vaayu/security/vaayu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaayu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vaayu.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vaayu.tech/
- group: start
  title: ''
  type: GettingStarted
  url: https://vaayu.stoplight.io/docs/integration-guide/2w223hcdvw90c-introduction
- group: company
  title: ''
  type: Blog
  url: https://www.vaayu.tech/insights
- group: company
  title: ''
  type: Newsroom
  url: https://www.vaayu.tech/press-resources
- group: company
  title: ''
  type: About
  url: https://www.vaayu.tech/about
- group: operate
  title: ''
  type: Support
  url: https://www.vaayu.tech/contact
- group: company
  title: ''
  type: Careers
  url: https://www.vaayu.tech/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vaayu.tech/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vaayu.tech/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vaayu/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vaayutech
- group: other
  title: ''
  type: Acquisition
  url: https://www.carbonfact.com/blog/carbonfact-acquires-vaayu
created: '2026-12-24'
description: Vaayu is a London-founded carbon and impact management software company for retail and fashion brands, automating product carbon footprint, life-cycle assessment (LCA), supply-chain emissions, eco-score and CSRD compliance calculations. It publishes public REST APIs, including a Shipment API and a Product Carbon Footprint API, that let companies stream shipment and product data to the Vaayu platform for real-time emissions calculation. Vaayu is now part of Carbonfact, according to an announcement on its own homepage. Backed by Atomico (source vc-portfolio harvest).
image: https://cdn.prod.website-files.com/61a12ca74718866d04f93010/61cb2306f08b9f18850fd4c1_webclip.png
json_schemas:
- name: Emission
  property_count: 2
  slug: vaayu-emission
- name: Facility
  property_count: 13
  slug: vaayu-facility
- name: Health
  property_count: 1
  slug: vaayu-health
- name: LineItem
  property_count: 11
  slug: vaayu-line-item
- name: Product
  property_count: 26
  slug: vaayu-product
- name: ProductSummaryEstimate
  property_count: 10
  slug: vaayu-product-summary-estimate
- name: ProductSyncEstimate
  property_count: 3
  slug: vaayu-product-sync-estimate
- name: Update Product
  property_count: 15
  slug: vaayu-product-update
- name: PublicProductStatus
  property_count: 0
  slug: vaayu-public-product-status
- name: RequestAddress
  property_count: 6
  slug: vaayu-request-address
- name: RequestCarrier
  property_count: 3
  slug: vaayu-request-carrier
- name: RequestPackage
  property_count: 3
  slug: vaayu-request-package
- name: Returned
  property_count: 4
  slug: vaayu-return
- name: Shipment
  property_count: 18
  slug: vaayu-shipment-foreign-idnot-required
- name: Shipment
  property_count: 19
  slug: vaayu-shipment
- name: Waypoint
  property_count: 3
  slug: vaayu-waypoint
jsonld:
- class_count: 53
  name: Vaayu Context
  property_count: 123
  slug: vaayu-context
layout: provider
modified: '2026-12-24'
name: Vaayu
nav: Providers
network: true
overview: 'Vaayu publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Beta API, Product Carbon Footprint API, and Shipment API. Tagged areas include Company, Carbon Accounting, Sustainability, Retail, and Fashion.


  The Vaayu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vaayu''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 26 more developer resources.'
plans:
- name: Vaayu Plans Pricing
  plan_count: 0
  slug: vaayu-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Vaayu Rate Limits
  slug: vaayu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Vaayu API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 5
  slug: vaayu-rules
scopes:
- name: Vaayu Scopes
  scope_count: 0
  slug: vaayu-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 43.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.97
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    score: 22.2
security:
- kind: authentication
  name: Vaayu Authentication
  slug: vaayu-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Vaayu Domain Security
  slug: vaayu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: estimate-product-footprint
  slug: vaayu-estimate-product-footprint
  url: https://artifacts.apis.io/vaayu/skills/vaayu-estimate-product-footprint.md
- name: report-shipment
  slug: vaayu-report-shipment
  url: https://artifacts.apis.io/vaayu/skills/vaayu-report-shipment.md
slug: vaayu
tags:
- Company
- Carbon Accounting
- Sustainability
- Retail
- Fashion
- Life Cycle Assessment
- Emissions
- Climate
website: https://www.vaayu.tech/
---
