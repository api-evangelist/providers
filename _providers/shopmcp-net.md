---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ShopMCP API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShopMCP API
  slug: shopmcp-net-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/shopmcp-net/capabilities/shopmcp-net-capability-edges.yml
  title: ShopMCP Business Capability Map
  type: CapabilityMap
  url: capabilities/shopmcp-net-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/shopmcp-net/plans/shopmcp-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopmcp-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shopmcp-net/rules/shopmcp-net-rules.yml
  title: ''
  type: Spectral
  url: rules/shopmcp-net-rules.yml
- group: design
  href: https://artifacts.apis.io/shopmcp-net/json-ld/shopmcp-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopmcp-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopmcp-net/vocabulary/shopmcp-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopmcp-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shopmcp-net/data-model/shopmcp-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopmcp-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/shopmcp-net/authentication/shopmcp-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopmcp-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/shopmcp-net/conformance/shopmcp-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopmcp-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopmcp-net/llms/shopmcp-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopmcp-net-llms.txt
- group: other
  href: https://artifacts.apis.io/shopmcp-net/hosts/shopmcp-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopmcp-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/shopmcp-net/vendors/shopmcp-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shopmcp-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shopmcp.net/terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shopmcp.net/privacy.aspx
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shopmcp.net/getting-started.aspx
- group: auth
  href: https://artifacts.apis.io/shopmcp-net/security/shopmcp-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopmcp-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopmcp.net/
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation site serves only HTML pages with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files discovered.
  evidence:
  - status: 200
    url: https://shopmcp.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShopMCP provides an AI‑powered interface that lets Shopify store owners manage their stores through natural language commands. Users can edit themes, update product information, run bulk price changes, create blog posts, and launch marketing campaigns without writing code. The platform integrates with Claude AI, Google Search Console, and other tools to automate store operations, offering a free trial and paid plans starting at $4.90 per month. Founded by Shopify expert Max Anderseen, ShopMCP aims to eliminate developer bottlenecks and accelerate e‑commerce workflows.
json_schemas:
- name: PostMcpShopifyAshxRequest
  property_count: 3
  slug: shopmcp-net-post-mcp-shopify-ashx-request
jsonld:
- class_count: 1
  name: Shopmcp Net Context
  property_count: 3
  slug: shopmcp-net-context
layout: provider
modified: '2026-11-24'
name: ShopMCP
nav: Providers
network: true
overview: 'ShopMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, Theme Editing, Content Management, Inventory, and Email Campaigns.


  The ShopMCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShopMCP''s developer surface includes authentication, getting-started guide, and 14 more developer resources.'
plans:
- name: ShopMCP Plans Pricing
  plan_count: 2
  slug: shopmcp-net-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: ShopMCP API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: shopmcp-net-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 25.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.2
    catalog_earned_first_party: 8.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ShopMCP Authentication
  slug: shopmcp-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ShopMCP Domain Security
  slug: shopmcp-net-domain-security
  summary_line: TLSv1.3
slug: shopmcp-net
tags:
- Shopify
- Theme Editing
- Content Management
- Inventory
- Email Campaigns
- Agency Tools
website: https://shopmcp.net/
---
