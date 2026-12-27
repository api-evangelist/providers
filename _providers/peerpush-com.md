---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PeerPush Agentic Access
  operation_count: 14
  slug: peerpush-com-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://peerpush.com
  baseurl_source: declared
  description: The Alternatives API from PeerPush — 1 operation(s) for alternatives.
  name: PeerPush Alternatives API
  slug: peerpush-com-alternatives-api
- baseURL: https://peerpush.com
  baseurl_source: declared
  description: The Compare API from PeerPush — 1 operation(s) for compare.
  name: PeerPush Compare API
  slug: peerpush-com-compare-api
- baseURL: https://peerpush.com
  baseurl_source: declared
  description: The Discovery API from PeerPush — 5 operation(s) for discovery.
  name: PeerPush Discovery API
  slug: peerpush-com-discovery-api
- baseURL: https://peerpush.com
  baseurl_source: declared
  description: The Products API from PeerPush — 3 operation(s) for products.
  name: PeerPush Products API
  slug: peerpush-com-products-api
- baseURL: https://peerpush.com
  baseurl_source: declared
  description: The Taxonomy API from PeerPush — 3 operation(s) for taxonomy.
  name: PeerPush Taxonomy API
  slug: peerpush-com-taxonomy-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/peerpush-com/agentic-access/peerpush-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peerpush-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/peerpush-com/plans/peerpush-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peerpush-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/rules/peerpush-com-rules.yml
  title: ''
  type: Spectral
  url: rules/peerpush-com-rules.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/json-ld/peerpush-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peerpush-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/peerpush-com/vocabulary/peerpush-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peerpush-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peerpush-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/data-model/peerpush-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peerpush-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/conventions/peerpush-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/peerpush-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/conventions/peerpush-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peerpush-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/errors/peerpush-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peerpush-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peerpush-com/conformance/peerpush-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peerpush-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peerpush-com/llms/peerpush-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peerpush-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/peerpush-com/well-known/peerpush-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peerpush-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/peerpush-com/hosts/peerpush-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peerpush-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/peerpush-com/vendors/peerpush-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peerpush-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://peerpush.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://peerpush.com/for/developers
- group: auth
  href: https://artifacts.apis.io/peerpush-com/authentication/peerpush-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peerpush-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peerpush-com/security/peerpush-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peerpush-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peerpush.com/
- group: docs
  title: ''
  type: Documentation
  url: https://peerpush.com/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://peerpush.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://peerpush.com/about
- group: operate
  title: ''
  type: Support
  url: https://peerpush.com/contact
- group: company
  title: ''
  type: Blog
  url: https://peerpush.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://peerpush.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peerpush.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peerpush.com/privacy
created: '2026-11-20'
description: PeerPush is a product discovery platform that connects builders and AI assistants with tools and services. It offers a structured directory where products are listed with use cases, audiences, platforms, and pricing, enabling both humans and AI systems to find and recommend relevant solutions. The platform provides an MCP server and public API for integration, supports community-driven promotion, and includes features like signals, deals, and a blog to keep users informed about new offerings and trends.
image: https://peerpush.com/static/og.png?v=4
json_schemas:
- name: AlternativesResult
  property_count: 3
  slug: peerpush-com-alternatives-result
- name: ComparisonResult
  property_count: 4
  slug: peerpush-com-comparison-result
- name: CreateProduct
  property_count: 24
  slug: peerpush-com-create-product
- name: CreatedProduct
  property_count: 5
  slug: peerpush-com-created-product
- name: DealProduct
  property_count: 29
  slug: peerpush-com-deal-product
- name: Product
  property_count: 28
  slug: peerpush-com-product
jsonld:
- class_count: 8
  name: Peerpush Com Context
  property_count: 50
  slug: peerpush-com-context
layout: provider
modified: '2026-11-20'
name: PeerPush
nav: Providers
network: true
overview: 'PeerPush publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alternatives API, Compare API, Discovery API, and 2 more. Tagged areas include Discovery, Artificial Intelligence, Directory, Platform, and Community.


  The PeerPush catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeerPush''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: PeerPush Plans Pricing
  plan_count: 4
  slug: peerpush-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PeerPush API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 4
  slug: peerpush-com-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PeerPush Authentication
  slug: peerpush-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: PeerPush Domain Security
  slug: peerpush-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: peerpush-com-create-product-and-check-status
  slug: peerpush-com-create-product-and-check-status
  url: https://artifacts.apis.io/peerpush-com/skills/peerpush-com-create-product-and-check-status.md
slug: peerpush-com
tags:
- Discovery
- Artificial Intelligence
- Directory
- Platform
- Community
website: https://peerpush.com/
---
