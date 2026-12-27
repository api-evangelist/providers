---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: documented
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
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Directed Edge recommendations web services REST API models a database of items and the links, tags and properties between them, and returns related items and personalized recommendations. Resource
  name: Directed Edge REST API
  slug: directed-edge-rest-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/directed-edge/plans/directed-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/directed-edge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/directed-edge/conventions/directed-edge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/directed-edge-conventions.yml
- group: auth
  href: https://artifacts.apis.io/directed-edge/authentication/directed-edge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/directed-edge-authentication.yml
- group: design
  href: https://artifacts.apis.io/directed-edge/lifecycle/directed-edge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/directed-edge-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/directed-edge/hosts/directed-edge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/directed-edge-hosts.yml
- group: build
  href: https://artifacts.apis.io/directed-edge/integrations/directed-edge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/directed-edge-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/directed-edge/packages/directed-edge-packages.yml
  title: ''
  type: SDKs
  url: packages/directed-edge-packages.yml
- group: build
  href: https://artifacts.apis.io/directed-edge/packages/directed-edge-packages.yml
  title: ''
  type: Packages
  url: packages/directed-edge-packages.yml
- group: start
  title: ''
  type: Login
  url: https://app.directededge.com/login
- group: auth
  href: https://artifacts.apis.io/directed-edge/security/directed-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/directed-edge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.directededge.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.directededge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.directededge.com/article/Main_Page
- group: docs
  title: ''
  type: APIReference
  url: https://developer.directededge.com/article/REST_API
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.directededge.com/article/Introduction_to_Recommendations
- group: operate
  title: ''
  type: Support
  url: https://www.directededge.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://blog.directededge.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/directededge
- group: other
  title: ''
  type: Shopify
  url: https://apps.shopify.com/directed-edge-product-recommender
- group: company
  title: ''
  type: Twitter
  url: https://x.com/directededge
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.directededge.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.directededge.com/privacy.html
coverage:
  checked: '2026-12-15'
  detail: Directed Edge documents its webservices.directededge.com/api/v1 XML REST API only as MediaWiki prose and curl examples on developer.directededge.com; no OpenAPI, XSD or other contract is published on the docs, API or GitHub hosts.
  evidence:
  - status: 200
    url: https://developer.directededge.com/article/REST_API
  - status: 404
    url: https://webservices.directededge.com/openapi.json
  - status: 404
    url: https://webservices.directededge.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Directed Edge is a Y Combinator-backed recommendations engine company that provides e-commerce product recommendations, best known today through its Shopify app, which offers related products, shopping cart recommendations, product bundles, personalized and top-product recommendations, recently viewed items and recommendations in transactional emails, with hand-picking, Liquid-based business rules and CSV import/export. Developers can also use its recommendations web services through a REST API documented on the Directed Edge Developer Base, with getting-started guides for Ruby, Python, PHP and Java.
image: https://www.directededge.com/images/directededge-logo.png
layout: provider
modified: '2026-12-15'
name: Directed Edge
nav: Providers
network: true
overview: 'Directed Edge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recommendations, E-Commerce, Personalization, and Shopify.


  Directed Edge''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 16 more developer resources.'
plans:
- name: Directed Edge Plans Pricing
  plan_count: 2
  slug: directed-edge-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Directed Edge Rate Limits
  slug: directed-edge-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.1
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 62.8
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Directed Edge Authentication
  slug: directed-edge-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Directed Edge Domain Security
  slug: directed-edge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: directed-edge
tags:
- Company
- Recommendations
- E-Commerce
- Personalization
- Shopify
- Machine Learning
- REST
website: https://www.directededge.com/
---
