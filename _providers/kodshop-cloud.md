---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KodShop Agentic Access
  operation_count: 6
  slug: kodshop-cloud-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://kodshop.cloud
  baseurl_source: declared
  description: The Public API from KodShop — 6 operation(s) for public.
  name: KodShop Public API
  slug: kodshop-cloud-public-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/kodshop-cloud/agentic-access/kodshop-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kodshop-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kodshop-cloud/rules/kodshop-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/kodshop-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/kodshop-cloud/json-ld/kodshop-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kodshop-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/kodshop-cloud/vocabulary/kodshop-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kodshop-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kodshop-cloud/data-model/kodshop-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kodshop-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/kodshop-cloud/errors/kodshop-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kodshop-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kodshop-cloud/conformance/kodshop-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kodshop-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kodshop-cloud/llms/kodshop-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodshop-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/kodshop-cloud/mcp/kodshop-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kodshop-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kodshop-cloud/well-known/kodshop-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodshop-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/kodshop-cloud/hosts/kodshop-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodshop-cloud-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kodshop.cloud/ru/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kodshop.cloud/ru/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://kodshop.cloud/llms.txt
- group: auth
  href: https://artifacts.apis.io/kodshop-cloud/security/kodshop-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodshop-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kodshop.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://kodshop.cloud/ru/
- group: company
  title: ''
  type: Blog
  url: https://kodshop.cloud/ru/blog/
created: '2026-11-13'
description: KodShop is an online marketplace offering digital gift cards, eSIM mobile data plans, and top‑up services for gaming platforms, streaming services, and cryptocurrency payments. Based in Russia, the site provides a catalog of over 1,300 products including Apple, Steam, PlayStation, Google Play, Netflix, and VPN subscriptions, with instant email delivery and support for card, SBP, and crypto payments.
image: https://kodshop.cloud/og-image.webp
json_schemas:
- name: ProductDetail
  property_count: 18
  slug: kodshop-cloud-product-detail
- name: ProductSummary
  property_count: 15
  slug: kodshop-cloud-product-summary
jsonld:
- class_count: 2
  name: Kodshop Cloud Context
  property_count: 18
  slug: kodshop-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at kodshop.cloud.
  name: KodShop MCP Server
  slug: kodshop-cloud-mcp-yml
modified: '2026-11-13'
name: KodShop
nav: Providers
network: true
overview: 'KodShop publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Marketplace, Digital Goods, Gaming, Payments, and Russia.


  The KodShop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KodShop''s developer surface includes API reference, documentation, engineering blog, and 15 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: KodShop API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: kodshop-cloud-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 19.5
      score: 12.0
      weight: 0.15
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.57
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 18.6
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kodshop-cloud/kodshop-cloud-2026-12-08T223224.png
security:
- kind: authentication
  name: KodShop Authentication
  slug: kodshop-cloud-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: KodShop Domain Security
  slug: kodshop-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kodshop-cloud
tags:
- Marketplace
- Digital Goods
- Gaming
- Payments
- Russia
website: https://kodshop.cloud/
---
