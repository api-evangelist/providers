---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Flowspace API, used by integration partners (for example Extensiv, which connects Flowspace as a warehouse for order download, inventory sync and shipment confirmation using an API key issued by F
  name: Flowspace API
  slug: flowspace-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/flowspace/changelog/flowspace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flowspace-changelog.yml
- group: start
  href: https://artifacts.apis.io/flowspace/sandbox/flowspace-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flowspace-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/flowspace/authentication/flowspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowspace-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowspace/lifecycle/flowspace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flowspace-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/flowspace/llms/flowspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowspace-llms.txt
- group: agent
  href: https://artifacts.apis.io/flowspace/well-known/flowspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowspace-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowspace/hosts/flowspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowspace-hosts.yml
- group: build
  href: https://artifacts.apis.io/flowspace/integrations/flowspace-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flowspace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flowspace/vendors/flowspace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowspace-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flowspace/security/flowspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flow.space
- group: company
  title: ''
  type: Blog
  url: https://flow.space/blog
- group: docs
  title: ''
  type: Documentation
  url: https://flow.space/resources?category_equal=Guides
- group: start
  title: ''
  type: Login
  url: https://app.flow.space
- group: company
  title: ''
  type: Newsroom
  url: https://flow.space/news
- group: operate
  title: ''
  type: Support
  url: https://help.flow.space/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://flow.space/help-center
- group: operate
  title: ''
  type: StatusPage
  url: https://www.flowspacestatus.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://flow.space/product-releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flow.space/legals/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flow.space/legals/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flowspace/
coverage:
  checked: '2026-12-16'
  detail: Flowspace runs an API (an API-key-authenticated integration surface used by partners such as Extensiv, and a "Flowspace API" component on its status page), but developers.flow.space 302-redirects every path, including /openapi.json and /docs, to /users/sign_in, and no public OpenAPI, AsyncAPI, GraphQL or other contract was found on flow.space, its llms.txt or GitHub.
  evidence:
  - status: 302
    url: https://developers.flow.space/
  - status: 302
    url: https://developers.flow.space/openapi.json
  - status: 301
    url: https://api.flow.space/
  - status: 200
    url: https://flow.space/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Flowspace is a Y Combinator-backed ecommerce fulfillment platform. It pairs a nationwide network of warehouses with its own fulfillment software. Brands and retailers use it for inventory management, order management, a warehouse management system, network optimization, real-time visibility, RetailOps and EDI, with integrations to ecommerce, ERP and shipping tools. Its public status page lists a Flowspace API component. A developer portal exists at developers.flow.space, but it sits behind a sign-in.
image: https://cdn.prod.website-files.com/693ffee7043d92d4c010839e/69d6d7c71c216b316a240788_909516d0219cd27d4e800e45a60a9e7f_Open%20Graph-flowspace-logo.webp
layout: provider
modified: '2026-12-16'
name: Flowspace
nav: Providers
network: true
overview: 'Flowspace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fulfillment, E-Commerce, Logistics, and Warehousing.


  Flowspace''s developer surface includes changelog, sandbox, authentication, engineering blog, documentation, support, and 16 more developer resources.'
plans:
- name: Flowspace Plans Pricing
  plan_count: 0
  slug: flowspace-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Flowspace Rate Limits
  slug: flowspace-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 22.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.8
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flowspace Authentication
  slug: flowspace-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flowspace Domain Security
  slug: flowspace-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flowspace
tags:
- Company
- Fulfillment
- E-Commerce
- Logistics
- Warehousing
- Inventory
- Order Management
- Supply Chain
website: https://flow.space
---
