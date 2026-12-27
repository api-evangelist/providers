---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lowcart Agentic Access
  operation_count: 2
  slug: getlowcart-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://getlowcart.com
  baseurl_source: declared
  description: The Import Fees API from Lowcart — 1 operation(s) for import fees.
  name: Lowcart Import Fees API
  slug: getlowcart-com-import-fees-api
- baseURL: https://getlowcart.com
  baseurl_source: declared
  description: The Price API from Lowcart — 1 operation(s) for price.
  name: Lowcart Price API
  slug: getlowcart-com-price-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/getlowcart-com/agentic-access/getlowcart-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getlowcart-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getlowcart-com/rules/getlowcart-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getlowcart-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getlowcart-com/json-ld/getlowcart-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getlowcart-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getlowcart-com/vocabulary/getlowcart-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlowcart-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getlowcart-com/data-model/getlowcart-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getlowcart-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getlowcart-com/errors/getlowcart-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getlowcart-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getlowcart-com/conformance/getlowcart-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlowcart-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlowcart-com/llms/getlowcart-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlowcart-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getlowcart-com/mcp/getlowcart-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getlowcart-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/getlowcart-com/hosts/getlowcart-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlowcart-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getlowcart-com/vendors/getlowcart-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getlowcart-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlowcart.com/terms
- group: operate
  title: ''
  type: Support
  url: https://getlowcart.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlowcart.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getlowcart.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://getlowcart.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getlowcart-com/security/getlowcart-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlowcart-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlowcart.com/
created: '2026-11-09'
description: Lowcart provides a service that checks each Shopify store’s checkout to calculate the final price a customer would pay, including shipping, taxes, and import fees, across 68 countries. It aggregates delivered totals from multiple stores, offering a quick price comparison before purchase, and aims to simplify international e‑commerce cost transparency for shoppers worldwide.
image: https://getlowcart.com/og.png?v=3
json_schemas:
- name: FeeRules
  property_count: 2
  slug: getlowcart-com-fee-rules
- name: PriceResult
  property_count: 3
  slug: getlowcart-com-price-result
jsonld:
- class_count: 4
  name: Getlowcart Com Context
  property_count: 24
  slug: getlowcart-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at getlowcart.com.
  name: Lowcart MCP Server
  slug: getlowcart-com-mcp-yml
modified: '2026-11-09'
name: Lowcart
nav: Providers
network: true
overview: 'Lowcart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Import Fees API and Price API. Tagged areas include E-Commerce, Price Comparison, Shopify, International Shipping, and Consumer Tools.


  The Lowcart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lowcart''s developer surface includes support, documentation, API reference, and 15 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Lowcart API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: getlowcart-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 36.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/getlowcart-com/getlowcart-com-2026-12-08T212120.png
security:
- kind: domain-security
  name: Lowcart Domain Security
  slug: getlowcart-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getlowcart-com
tags:
- E-Commerce
- Price Comparison
- Shopify
- International Shipping
- Consumer Tools
- Company
website: https://getlowcart.com/
---
