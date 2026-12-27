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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.tindie.com/api/v1
  baseurl_source: declared
  description: A seller's orders (authenticated).
  name: Tindie Order API
  slug: tindie-order-api
- baseURL: https://www.tindie.com/api/v1
  baseurl_source: declared
  description: Line items within a seller's orders (authenticated).
  name: Tindie Orderitem API
  slug: tindie-orderitem-api
- baseURL: https://www.tindie.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Store product listings (public read).
  name: Tindie Product API
  slug: tindie-product-api
artifact_total: 12
collections:
- collection_type: open
  name: Tindie order API
  slug: open-tindie-order-api
- collection_type: open
  name: Tindie order orderitem API
  slug: open-tindie-orderitem-api
- collection_type: open
  name: Tindie order product API
  slug: open-tindie-product-api
- collection_type: open
  name: API Collection
  slug: open-tindie-product-schema
common:
- group: auth
  href: https://artifacts.apis.io/tindie/security/tindie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tindie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tindie.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.tindie.com/api/v1/
- group: operate
  title: ''
  type: Support
  url: https://www.tindie.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.tindie.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tindie.com/about/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tindie
- group: auth
  href: https://artifacts.apis.io/tindie/authentication/tindie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tindie-authentication.yml
- group: design
  href: https://artifacts.apis.io/tindie/conventions/tindie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tindie-conventions.yml
- group: design
  href: https://artifacts.apis.io/tindie/errors/tindie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tindie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tindie/data-model/tindie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tindie-data-model.yml
- group: design
  href: https://artifacts.apis.io/tindie/lifecycle/tindie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tindie-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tindie/well-known/tindie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tindie-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tindie/mcp/tindie-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tindie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tindie/llms/tindie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tindie-llms.txt
- group: design
  href: https://artifacts.apis.io/tindie/conformance/tindie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tindie-conformance.yml
- group: other
  href: https://artifacts.apis.io/tindie/overlays/tindie-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tindie-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tindie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tindie/terms/tindie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tindie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tindie/eligibility/tindie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tindie-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tindie/data-license/tindie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tindie-data-license.yml
created: '2026-07-17'
description: Tindie is an online marketplace for indie electronics and maker hardware — DIY kits, robotics, 3D-printing gear, IoT boards, and open-source hardware sold directly by independent creators worldwide. Tindie publishes a small public REST API built on Django Tastypie that exposes product listings and, for authenticated sellers, their orders and order line items, using API-key authentication (ApiKey) and standard Tastypie limit/offset pagination with a self-describing per-resource schema surface.
image: https://avatars.githubusercontent.com/u/2267159
layout: provider
modified: '2026-07-21'
name: Tindie
nav: Providers
network: true
overview: 'Tindie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Order API, Orderitem API, and Product API. Tagged areas include Company, Marketplace, Hardware, Electronics, and Maker.


  The Tindie catalog on APIs.io includes 1 Spectral governance ruleset.


  Tindie''s developer surface includes API reference, support, engineering blog, authentication, and 17 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Tindie API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 1
  slug: tindie-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 30.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 19.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 30.8
  provenance:
    conformance: derived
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tindie Authentication
  slug: tindie-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Tindie Domain Security
  slug: tindie-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Browse Tindie products
  slug: tindie-browse-products
  url: https://artifacts.apis.io/tindie/skills/tindie-browse-products.md
- name: Fetch Tindie seller orders
  slug: tindie-fetch-orders
  url: https://artifacts.apis.io/tindie/skills/tindie-fetch-orders.md
slug: tindie
tags:
- Company
- Marketplace
- Hardware
- Electronics
- Maker
- E-Commerce
- Open Source Hardware
- Order
website: https://www.tindie.com
---
