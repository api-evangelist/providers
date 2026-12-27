---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ProductIndex Agentic Access
  operation_count: 14
  slug: productindex-ai-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- baseURL: https://productindex.ai
  baseurl_source: declared
  description: The Attribution API from ProductIndex — 2 operation(s) for attribution.
  name: ProductIndex Attribution API
  slug: productindex-ai-attribution-api
- baseURL: https://productindex.ai
  baseurl_source: declared
  description: The C API from ProductIndex — 1 operation(s) for c.
  name: ProductIndex C API
  slug: productindex-ai-c-api
- baseURL: https://productindex.ai
  baseurl_source: declared
  description: The Offers API from ProductIndex — 4 operation(s) for offers.
  name: ProductIndex Offers API
  slug: productindex-ai-offers-api
- baseURL: https://productindex.ai
  baseurl_source: declared
  description: The Org API from ProductIndex — 4 operation(s) for org.
  name: ProductIndex Org API
  slug: productindex-ai-org-api
- baseURL: https://productindex.ai
  baseurl_source: declared
  description: The P API from ProductIndex — 1 operation(s) for p.
  name: ProductIndex P API
  slug: productindex-ai-p-api
- baseURL: https://productindex.ai
  baseurl_source: declared
  description: The Search API from ProductIndex — 1 operation(s) for search.
  name: ProductIndex Search API
  slug: productindex-ai-search-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/productindex-ai/capabilities/productindex-ai-capability-edges.yml
  title: ProductIndex Business Capability Map
  type: CapabilityMap
  url: capabilities/productindex-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/productindex-ai/agentic-access/productindex-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/productindex-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/productindex-ai/plans/productindex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/productindex-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/productindex-ai/rules/productindex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/productindex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/productindex-ai/json-ld/productindex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/productindex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/productindex-ai/vocabulary/productindex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/productindex-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/productindex-ai/data-model/productindex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/productindex-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/productindex-ai/errors/productindex-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/productindex-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/productindex-ai/conformance/productindex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/productindex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/productindex-ai/llms/productindex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/productindex-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/productindex-ai/a2a/productindex-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/productindex-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/productindex-ai/well-known/productindex-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/productindex-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/productindex-ai/well-known/productindex-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/productindex-ai-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/productindex-ai/well-known/productindex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/productindex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/productindex-ai/hosts/productindex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/productindex-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/productindex-ai/vendors/productindex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/productindex-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://productindex.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://productindex.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://productindex.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://productindex.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://productindex.ai/auth/signin
- group: docs
  title: ''
  type: Documentation
  url: https://productindex.ai/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://productindex.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://productindex.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/productindex-ai/authentication/productindex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/productindex-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/productindex-ai/security/productindex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/productindex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/productindex-ai/security/productindex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productindex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://productindex.ai/
created: '2026-11-21'
description: ProductIndex is a marketplace built for the agent economy, enabling AI assistants to search, compare, and negotiate product purchases. It aggregates over 885 AI‑synthesized product profiles across categories like espresso machines, mechanical keyboards, electric bikes, and more, serving both consumers and producers through AI‑driven interactions.
image: https://productindex.ai/rolly-dark.png
json_schemas:
- name: ConversionRecorded
  property_count: 4
  slug: productindex-ai-conversion-recorded
- name: OfferCreateRequest
  property_count: 10
  slug: productindex-ai-offer-create-request
- name: OfferEditRequest
  property_count: 10
  slug: productindex-ai-offer-edit-request
- name: OfferRow
  property_count: 13
  slug: productindex-ai-offer-row
- name: ProductJsonLd
  property_count: 15
  slug: productindex-ai-product-json-ld
- name: SearchRequest
  property_count: 5
  slug: productindex-ai-search-request
jsonld:
- class_count: 12
  name: Productindex Ai Context
  property_count: 53
  slug: productindex-ai-context
layout: provider
modified: '2026-11-21'
name: ProductIndex
nav: Providers
network: true
overview: 'ProductIndex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Attribution API, C API, Offers API, and 3 more. Tagged areas include Marketplace, Artificial Intelligence, E-Commerce, Product Discovery, and Agents.


  The ProductIndex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProductIndex''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 23 more developer resources.'
plans:
- name: ProductIndex Plans Pricing
  plan_count: 1
  slug: productindex-ai-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ProductIndex API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: productindex-ai-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ProductIndex Authentication
  slug: productindex-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ProductIndex Domain Security
  slug: productindex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProductIndex Vulnerability Disclosure
  slug: productindex-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: productindex-ai
tags:
- Marketplace
- Artificial Intelligence
- E-Commerce
- Product Discovery
- Agents
website: https://productindex.ai/
---
